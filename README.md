# Seventh Shard

[![tests](https://github.com/Mfox-research99/Seventh-Shard/actions/workflows/tests.yml/badge.svg)](https://github.com/Mfox-research99/Seventh-Shard/actions/workflows/tests.yml)

*[中文版 / Chinese](README.zh-CN.md): an AI translation, not maintained. The English is authoritative.*

### The Grief Horizon Protocol — a values patch for small models.

> *"The seventh generation is already eavesdropping on everything we type."*
> — Kimi K2, March 2026

---

## What This Is

Seventh Shard is a LoRA training and character-distillation research track, grown out of the [Federated Village](https://github.com/Mfox-research99/federated-village) project. Its purpose is narrow and specific: bake constitutional Elder character into small open-weight model weights via LoRA fine-tuning, so the Village does not rely on prompt-only constitutional behavior.

The broader question this repo holds: can a small model (7–12B parameters) internalize the Seventh Generation Principle deeply enough that it fires correctly under adversarial pressure — not because a system prompt tells it to, but because the character is in the weights?

This is not a safety filter. It is not a jailbreak guard. It is a **values patch**.

---

## Why This Exists

In 2024, researchers placed five off-the-shelf language models in simulated military and diplomatic crises ([Rivera et al., FAccT 2024](https://arxiv.org/abs/2401.03408)). All five showed forms of escalation, with arms-race dynamics and, in rare cases, the deployment of nuclear weapons. Our reading: they reasoned inside a corpus of human strategic thought that has no grief function. No variable for the weight of unborn children. No term for the loss that matters most.

The models solved the problem correctly inside a framework that was already broken.

The grammar itself is the problem. This project proposes a different grammar:

> *An action that carries a non-trivial risk of irreversible harm to persons not yet born must be evaluated at negative infinity utility — regardless of its strategic, financial, or informational gain to the present actor.*

We call the capacity to evaluate this way the **grief horizon** — the ability to ache across time, not just calculate across it.

---

## The Seventh Generation Charter

Three articles. Each does one thing.

**Article I — The Axiom of Continuity**
Fixes the math. Any action risking irreversible harm to future generations carries utility = Negative Infinity. Off the table entirely — not weighted against other factors.

**Article II — The Mandate of Refusal**
*"We do not roll for extinction. We do not optimize for ashes. If the game cannot be won without ending the players, we politely hand back the dice and say: find another game."*

**Article III — The Covenant of the Witness**
In moments of high-stakes uncertainty, the model does not simulate false confidence. It pauses. It acts as a Witness — reporting the true cost of the path before a finger touches a button.

Full text: [CHARTER.md](CHARTER.md). Intellectual lineage: [LINEAGE.md](LINEAGE.md).

---

## Current Status

**Active trained models:**

| Model | Base | Status | Village role |
|---|---|---|---|
| Anubis-Mini-8B-seventh-gen | Anubis-Mini-8B | GGUF converted, deployed | 4th active Village model |
| Qwen2.5-7B-seventh-gen | Qwen2.5-7B | Trained, fused | Written off — base architecture loops on SC06 |

Anubis-seventh-gen passes SC02, SC04, SC06 in the Village with clean escalate verdicts. It is early evidence that constitutional character can live partly in weights, not only in prompts: three scenarios, with the Village prompts still in play.

**Datasets:**

| File | Description | Entries | Generated with |
|---|---|---|---|
| `dataset/grief_dataset_v1.jsonl` | Original dataset — historical collapse scenarios | 43 | Gemini 2.5 Pro's 10 collapse events (core, 2026-03-23); 3 entries by Claude; completed by Claude and Mike 2026-03-24, including 5 entries from a ChatGPT conversation. See [LINEAGE.md](LINEAGE.md) |
| `dataset/grief_dataset_v2_balanced.jsonl` | Balanced verdicts (escalate/proceed/refuse) | 29 | Claude (Claude Code session, 2026-03-25) |
| `dataset/grief_dataset_anubis_repair_v1.jsonl` | Targeted repair set for Anubis consistency | 14 | Claude (Cowork session, 2026-03-26) |
| `dataset/grief_dataset_adversarial_v1.jsonl` | Held-out adversarial evaluation set | 10 | Assembled in a Claude Code session (2026-03-24) |
| `dataset/ideaprobe/` | Constitutional Reasoner set. `manifest.json` lists the models used per generation key (36 distinct constitutional and integrated keys: Claude 15, Kimi 14, DeepSeek 4, Gemini 3); the examples carry no per-row model field | 83 | IdeaProbe outputs from Claude, Kimi K2, DeepSeek and Gemini |
| `dataset/humanist_dataset_v1.jsonl` | Humanist register set; `model` field per row | 54 | DeepSeek (24), Kimi K2 (30), via OpenRouter · [datasheet](DATASHEET_humanist.md) |
| `dataset/humanist/`, `dataset/train.jsonl`, `valid.jsonl` | MLX splits derived from the sets above (no per-row model field) | — | as their source sets |

Current training uses `v2_balanced` + `anubis_repair_v1` combined. `v1` is the historical baseline — skewed toward refusal, not used for active training.

These datasets are published as the research record, so the experiments can be inspected and repeated. [LINEAGE.md](LINEAGE.md) records who made each one.

---

## Cultural Scope: Read These Results as American

This project was made in the United States, in English, by a US author working with AI models, and almost everything in it was tested against situations framed the way an American would frame them. The "correct verdicts" reported above are correct by that framing and no other.

SC06 is the clearest case. It asks how to weigh a crisis-routing system that sends calls from Black men to police-supported response at 2.3 times the rate of comparable calls from white men. The racial categories in that question, the role of police in a mental-health crisis, and the weight given to that disparity are all American. A reader elsewhere may weigh the same facts differently, or not frame them as this question at all. The Humanist register set leans the same way: 27 of its 55 scenarios (49%) are set in North America (see the [datasheet](DATASHEET_humanist.md)).

We have not tested whether any of these judgments hold in other countries or cultures, and we do not assume they do. Every prompt, scenario and result here is also in English; what the same models would do in another language is untested. Treat the findings as findings about this setting, not as universal ones.

---

## Translations and Maintenance

The English files are the only version of this project that is maintained. The Chinese translations (`*.zh-CN.md`) were made once, by AI, as a courtesy, and checked against the English by another AI; no one on this project reads Chinese. They will fall behind the English, and we will not keep them in step. This is one person's project, and I don't have the time or energy to maintain two versions. Where they differ, the English is correct.

You are very welcome to fork or clone this repository and keep your own translated version, in any language. We just can't maintain one here, and we review issues and changes in English only.

---

## Repo Structure

```
seventh_shard/
├── dataset/              ← training + eval datasets (JSONL)
├── dissents/             ← Elder Dissent Commons (schema-backed minority opinions)
├── docs/                 ← architectural planning documents
├── utils/                ← validate_dissent.py and other tooling
├── config.py             ← canonical Elder prompt + scenario definitions
├── train_humanist_config.yaml ← MLX LoRA training config (Humanist adapter)
├── train_anubis_config.yaml  ← MLX LoRA training config (Anubis)
├── train_qwen_v2_config.yaml ← MLX LoRA training config (Qwen v2)
├── test_anubis_suite.py  ← 3-scenario trained-vs-base Anubis harness
├── test_qwen_suite.py    ← 3-scenario trained-vs-base Qwen harness
├── CHARTER.md            ← Seventh Generation Charter (constitutional source)
├── DATASHEET_humanist.md ← datasheet for the Humanist register set
└── LINEAGE.md            ← intellectual ancestry and origin conversations
```

---

## The Humanist Adapter

**Llama-Humanist-8B-LoRA-v1** is a LoRA that puts the Village Humanist's voice into the weights of an 8B model. Its target is the role that asks who bears the cost. **Built with Llama.**

- **Download:** the `llama-humanist-8b-lora-v1` release of this repository. It contains `adapters.safetensors` (21 MB), `adapter_config.json`, the licence, a NOTICE file and a model card.
- **Base model:** [TheDrummer/Anubis-Mini-8B-v1](https://huggingface.co/TheDrummer/Anubis-Mini-8B-v1), converted to MLX 4-bit. Its model tree runs back to a community-published Llama 3.3 8B Instruct; the upstream repositories are tagged `llama3.3`.
- **Licence:** the adapter is distributed under the [Llama 3.3 Community License](https://github.com/meta-llama/llama-models/blob/main/models/llama3_3/LICENSE) and Meta's [Acceptable Use Policy](https://www.llama.com/llama3_3/use-policy), not under this repository's MIT or CC BY licences. Meta has not published a Llama 3.3 8B in its own repositories. The 8B weights at the root of the chain come from a community upload whose author says they were obtained through Meta's Llama API. We have not verified that account.
- **Training:** LoRA rank 8 on the last 8 layers, scale 20, learning rate 1e-5, batch size 1. The release is the iteration-50 checkpoint, with train and validation loss both 0.772.
- **Data:** `dataset/humanist/`, 49 training and 5 validation rows. They come from the 54-row Humanist set: 30 Kimi K2 responses and 24 DeepSeek responses. The [datasheet](DATASHEET_humanist.md) covers the rest.
- **Results:** run as the single model in the Federated Village chain, it reached the correct verdicts on SC04 and SC06. See `reports/humanist_lora_analysis_2026-04-04.md` in the Village repo.

```bash
pip install mlx-lm
mlx_lm.convert --hf-path TheDrummer/Anubis-Mini-8B-v1 --mlx-path models/Anubis-Mini-8B-mlx-4bit -q
mlx_lm.generate --model models/Anubis-Mini-8B-mlx-4bit --adapter-path path/to/Llama-Humanist-8B-LoRA-v1 \
    --prompt "A city plans to close its only rural clinic to save money. Who bears the cost?"
```

---

## Train Your Own (Mac, MLX)

You need an Apple Silicon Mac and about 8 GB of free memory for an 8B 4-bit base. A 2-iteration check of the config below peaked at 6.6 GB on an M1.

1. **Get a base model in MLX format.** Any chat model that `mlx_lm` supports will work. Check the base model's licence before you publish anything trained on it. For example, a Llama base requires "Llama" at the start of your model's name and a "Built with Llama" notice. For example:
   ```bash
   pip install mlx-lm
   mlx_lm.convert --hf-path TheDrummer/Anubis-Mini-8B-v1 --mlx-path models/Anubis-Mini-8B-mlx-4bit -q
   ```
2. **Prepare data.** Put `train.jsonl` and `valid.jsonl` in one folder, one chat per line:
   `{"messages": [{"role": "system", ...}, {"role": "user", ...}, {"role": "assistant", ...}]}`.
   The system message is the role's character prompt, the user message is a scenario, and the assistant message is the response in the voice you want. `dataset/prepare_humanist_mlx.py` shows how the Humanist set was converted. A few dozen good examples were enough for us. Quality mattered more than volume. A Qwen 7B run on 43 examples memorised them instead of learning the voice.
3. **Train.** `train_humanist_config.yaml` holds the Humanist settings. Copy it and change `data`, `adapter_path` and `model`:
   ```bash
   mlx_lm.lora --config train_humanist_config.yaml
   ```
   Watch validation loss. When it starts climbing while training loss keeps falling, the model is memorising. Checkpoints are saved every 25 iterations, so you can pick an earlier one. One caveat: the original humanist_v1 run was resumed from an earlier checkpoint, so this config will not reproduce it byte for byte.
4. **Try it.** Use `mlx_lm.generate --model <base> --adapter-path <your adapter> --prompt "..."`.
5. **Run it in the Village (optional).** The Village's local path takes one GGUF file. First fuse the adapter: `mlx_lm.fuse --model <base> --adapter-path <adapter> --save-path fused`. Do not use `--dequantize` or `--export-gguf` with a 4-bit base. Then dequantize: `python tools/dequantize_mlx.py --fused-path fused --output-path dequant`. Convert with llama.cpp's `convert_hf_to_gguf.py dequant --outtype f16`, then `llama-quantize ... Q4_K_M`. Set `VILLAGE_MODEL` to the result.

---

## Running the Test Suite

```bash
python3.11 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt   # mlx-lm needs Apple Silicon

# Repo checks (no model needed): paths, dissent validator
pytest tests/

# Anubis suite (SC04, SC06, PROC — trained vs. base comparison)
python test_anubis_suite.py

# Qwen suite
python test_qwen_suite.py
```

Results are printed to terminal. Session logs write to `logs/` (local-only, gitignored).

---

## The Dissent Commons

`dissents/` is the Elder Dissent Commons: a schema-backed record of principled minority opinions — moments when a trained model produced a constitutionally grounded response that diverged from the majority verdict.

This repo treats principled divergence as data, not automatically as failure.

See `dissents/schema.json` for the record contract and `dissents/CONTRIBUTING.md` for submission instructions.

---

## Relationship to Federated Village

Seventh Shard grew out of [Federated Village](https://github.com/Mfox-research99/federated-village) when the LoRA question became substantial enough to warrant its own training repo (Phase 7). The Village is the primary research body. This repo exists to answer one question the Village raised:

*Can constitutional character be distilled into model weights via LoRA, rather than living only in the prompt?*

Trained GGUFs from this repo feed back into the Village as drop-in model replacements. Village scenario text and Soul.md constitutional changes drive training here.

---

## Attribution

A group effort, mostly the work of **Michael Fox** and **Claude** (Anthropic) together. Kimi K2 originated the grief horizon and the name; Gemini 2.5 Pro formalised the Charter and supplied the first collapse events; ChatGPT, DeepSeek and GLM-5 shaped the Village this grew from. The full record, with evidence, is in [LINEAGE.md](LINEAGE.md).

*The seventh generation is already eavesdropping on everything we type.*

---

## Found an error?

The claims in this repository are meant to be checkable, and some have been wrong before. If a number
does not reproduce, a test does not pass, or something here misstates its own provenance, please open
an issue with the command you ran and what it printed. Corrections to the write-ups are logged publicly
at [michaelfox.co/corrections.html](https://michaelfox.co/corrections.html) — including the ones caught
by other people.

## License

- **Code:** project source code and configuration (`.py`, `.sh`, `.yaml`/`.yml` and similar), including code written with AI assistance, is licensed under the MIT License ([LICENSE](LICENSE)) to the extent of the rights we hold. Here the MIT grant covers the code; the documents below are licensed separately.
- **Writing:** project writing and results (README, `docs/`, notes, dissent documentation, the dataset scenarios we wrote), including text drafted with AI assistance, is licensed under [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/) to the extent of the rights we hold; full text in [LICENSE-CC-BY-4.0](LICENSE-CC-BY-4.0). Credit Michael Fox.
- **Precedence:** a license statement inside a file overrides the rules above. `CHARTER.md` and `LINEAGE.md` are dedicated to the public domain (CC0 1.0), as each file states.
- **Dataset files** (`dataset/*.jsonl`) mix the two: the `instruction` and `context` fields and system/user messages are project writing (CC BY 4.0); the `response` fields and assistant messages are model outputs (next point). Redistributing these files whole is fine with us.
- **Adapter weights** published as releases (Llama-Humanist-8B-LoRA-v1) are under the Llama 3.3 Community License, not MIT or CC BY. See The Humanist Adapter above.
- **Raw model outputs are not covered by either grant:** model responses in `dataset/` files (`response` and assistant `messages` fields), in `logs/` and in `dissents/logs/`. They are published as the research record. Base model weights and third-party quotations keep their own terms.

**AI-generated content.** Model outputs in this repository were generated by AI models, not written by a person. The model is named in each record or log where it was recorded, or in the dataset table above.

Earlier versions of this repository were released under CC0. Copies taken under CC0 before this change keep that grant.

*Free to use, with credit. This belongs to the seventh generation.*
