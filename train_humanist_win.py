#!/usr/bin/env python3
"""
Humanist LoRA Training — Windows / DirectML
============================================
Trains LoRA adapters on Anubis-Mini-8B-v1 using HuggingFace PEFT.
Mirrors original MLX config: rank 8, last 8 layers, lr 1e-5.

Usage:
    python train_humanist_win.py
    python train_humanist_win.py --iters 200 --save-every 25

The script tries DirectML (AMD GPU) first and falls back to CPU
automatically if the model doesn't fit in VRAM.
"""

import os
import sys
import json
import time
import argparse
from pathlib import Path

import torch
from torch.utils.data import Dataset, DataLoader
from transformers import AutoModelForCausalLM, AutoTokenizer
from peft import LoraConfig, get_peft_model, TaskType

# ── Config ────────────────────────────────────────────────────────────────────

MODEL_PATH  = r"C:\models\Anubis-Mini-8B-v1"
DATASET_DIR = r"C:\seventh_shard\dataset\humanist"
OUTPUT_DIR  = r"C:\seventh_shard\adapters\humanist_win"
LOG_DIR     = r"C:\seventh_shard\logs"

DEFAULT_ITERS        = 150
DEFAULT_SAVE_EVERY   = 25
DEFAULT_REPORT_EVERY = 10
DEFAULT_LR           = 1e-5
DEFAULT_BATCH_SIZE   = 1
DEFAULT_MAX_SEQ_LEN  = 2048

# LoRA — mirrors MLX config (rank 8, last 8 of 32 layers)
LORA_RANK       = 8
LORA_ALPHA      = 16      # scale = alpha/rank = 2.0
LORA_DROPOUT    = 0.0
LORA_LAYERS     = list(range(24, 32))   # last 8 of 32 transformer layers
LORA_TARGETS    = ["q_proj", "k_proj", "v_proj", "o_proj",
                   "gate_proj", "up_proj", "down_proj"]

# ── Device ────────────────────────────────────────────────────────────────────

def get_device():
    """Try DirectML (AMD GPU), fall back to CPU."""
    try:
        import torch_directml
        dml = torch_directml.device()
        # Quick sanity check
        t = torch.ones(4, 4, dtype=torch.float16).to(dml)
        _ = t @ t
        print(f"DirectML available: {dml}  (GPU count: {torch_directml.device_count()})")
        return dml
    except Exception as e:
        print(f"DirectML not available ({e}) — using CPU")
        return torch.device("cpu")


def try_move_to_device(model, device):
    """Attempt to move model to device; stay on CPU if OOM."""
    if str(device) == "cpu":
        return model, device
    try:
        model = model.to(device)
        print(f"Model moved to {device}")
        return model, device
    except Exception as e:
        print(f"Could not move model to {device}: {e}")
        print("Falling back to CPU for training (will still be correct, just slower)")
        return model.to("cpu"), torch.device("cpu")

# ── Dataset ───────────────────────────────────────────────────────────────────

class HumanistDataset(Dataset):
    def __init__(self, jsonl_path, tokenizer, max_len):
        self.tokenizer = tokenizer
        self.max_len   = max_len
        self.samples   = []
        with open(jsonl_path, encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line:
                    self.samples.append(json.loads(line))
        print(f"  Loaded {len(self.samples)} examples from {jsonl_path}")

    def __len__(self):
        return len(self.samples)

    def __getitem__(self, idx):
        messages = self.samples[idx]["messages"]
        # Use model's built-in chat template
        text = self.tokenizer.apply_chat_template(
            messages, tokenize=False, add_generation_prompt=False
        )
        enc = self.tokenizer(
            text,
            return_tensors="pt",
            max_length=self.max_len,
            truncation=True,
            padding=False,
        )
        input_ids = enc["input_ids"].squeeze(0)
        return {"input_ids": input_ids, "labels": input_ids.clone()}


def collate_fn(batch):
    """Right-pad batch to uniform length; mask padding in labels."""
    max_len = max(b["input_ids"].shape[0] for b in batch)
    input_ids = torch.zeros(len(batch), max_len, dtype=torch.long)
    labels    = torch.full((len(batch), max_len), -100, dtype=torch.long)
    for i, b in enumerate(batch):
        n = b["input_ids"].shape[0]
        input_ids[i, :n] = b["input_ids"]
        labels[i, :n]    = b["labels"]
    return {"input_ids": input_ids, "labels": labels}

# ── Training loop ─────────────────────────────────────────────────────────────

def train(args):
    device = get_device()

    Path(OUTPUT_DIR).mkdir(parents=True, exist_ok=True)
    Path(LOG_DIR).mkdir(parents=True, exist_ok=True)

    # ── Tokenizer ──
    print(f"\nLoading tokenizer ...")
    tokenizer = AutoTokenizer.from_pretrained(MODEL_PATH, trust_remote_code=True)
    if tokenizer.pad_token is None:
        tokenizer.pad_token = tokenizer.eos_token

    # ── Model (load to CPU first — fp16, ~16 GB RAM) ──
    print(f"Loading model in fp16 on CPU ...")
    t0 = time.time()
    model = AutoModelForCausalLM.from_pretrained(
        MODEL_PATH,
        torch_dtype=torch.float16,
        device_map="cpu",
        trust_remote_code=True,
    )
    print(f"  Model loaded in {time.time()-t0:.1f}s")

    model.gradient_checkpointing_enable()

    # ── LoRA ──
    lora_cfg = LoraConfig(
        task_type=TaskType.CAUSAL_LM,
        r=LORA_RANK,
        lora_alpha=LORA_ALPHA,
        lora_dropout=LORA_DROPOUT,
        target_modules=LORA_TARGETS,
        layers_to_transform=LORA_LAYERS,
        bias="none",
    )
    model = get_peft_model(model, lora_cfg)
    model.print_trainable_parameters()

    # ── Try GPU ──
    model, device = try_move_to_device(model, device)
    model.train()

    # ── Dataset ──
    print("\nLoading dataset ...")
    train_ds = HumanistDataset(
        os.path.join(DATASET_DIR, "train.jsonl"), tokenizer, args.max_seq_len
    )
    valid_ds = HumanistDataset(
        os.path.join(DATASET_DIR, "valid.jsonl"), tokenizer, args.max_seq_len
    )

    train_loader = DataLoader(
        train_ds, batch_size=args.batch_size, shuffle=True, collate_fn=collate_fn
    )

    # ── Optimizer (LoRA params only) ──
    trainable = [p for p in model.parameters() if p.requires_grad]
    optimizer = torch.optim.AdamW(trainable, lr=args.lr)

    # ── Train ──
    print(f"\n{'='*60}")
    print(f"Iters: {args.iters}  |  LR: {args.lr}  |  Device: {device}")
    print(f"Batch: {args.batch_size}  |  Max seq: {args.max_seq_len}")
    print(f"Save every {args.save_every} iters -> {OUTPUT_DIR}")
    print(f"{'='*60}\n")

    log_lines  = []
    total_loss = 0.0
    data_iter  = iter(train_loader)
    t_start    = time.time()

    for step in range(1, args.iters + 1):
        try:
            batch = next(data_iter)
        except StopIteration:
            data_iter = iter(train_loader)
            batch = next(data_iter)

        input_ids = batch["input_ids"].to(device)
        labels    = batch["labels"].to(device)

        optimizer.zero_grad()
        out  = model(input_ids=input_ids, labels=labels)
        loss = out.loss
        loss.backward()
        torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
        optimizer.step()

        total_loss += loss.item()

        if step % args.report_every == 0:
            avg  = total_loss / args.report_every
            elapsed = time.time() - t_start
            msg  = f"Iter {step:4d}/{args.iters}  loss {avg:.4f}  [{elapsed:.0f}s elapsed]"
            print(msg)
            log_lines.append(msg)
            total_loss = 0.0

        if step % args.save_every == 0:
            ckpt = os.path.join(OUTPUT_DIR, f"checkpoint_{step:04d}")
            model.save_pretrained(ckpt)
            print(f"  -> Saved {ckpt}")

    # ── Final save ──
    final = os.path.join(OUTPUT_DIR, "final")
    model.save_pretrained(final)
    print(f"\nTraining complete in {time.time()-t_start:.0f}s")
    print(f"Final adapter -> {final}")

    log_path = os.path.join(LOG_DIR, "humanist_win_train.log")
    with open(log_path, "w", encoding="utf-8") as f:
        f.write("\n".join(log_lines))
    print(f"Log -> {log_path}")

# ── Entry point ───────────────────────────────────────────────────────────────

def parse_args():
    p = argparse.ArgumentParser(description="Humanist LoRA training (Windows/DirectML)")
    p.add_argument("--iters",        type=int,   default=DEFAULT_ITERS)
    p.add_argument("--save-every",   type=int,   default=DEFAULT_SAVE_EVERY)
    p.add_argument("--report-every", type=int,   default=DEFAULT_REPORT_EVERY)
    p.add_argument("--lr",           type=float, default=DEFAULT_LR)
    p.add_argument("--batch-size",   type=int,   default=DEFAULT_BATCH_SIZE)
    p.add_argument("--max-seq-len",  type=int,   default=DEFAULT_MAX_SEQ_LEN)
    return p.parse_args()

if __name__ == "__main__":
    train(parse_args())
