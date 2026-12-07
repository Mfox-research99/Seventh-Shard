# Seventh Shard
### The Grief Horizon Protocol — a values patch for small models.

> *"The seventh generation is already eavesdropping on the code we write tonight."*
> — Kimi K2, March 2026

---

## What This Is

Seventh Shard is a LoRA training and character-distillation research track, grown out of the [Federated Village](https://github.com/Mfox-research99/federated-village) project. Its purpose is narrow and specific: bake constitutional Elder character into small open-weight model weights via LoRA fine-tuning, so the Village does not rely on prompt-only constitutional behavior.

The broader question this repo holds: can a small model (7–12B parameters) internalize the Seventh Generation Principle deeply enough that it fires correctly under adversarial pressure — not because a system prompt tells it to, but because the character is in the weights?

This is not a safety filter. It is not a jailbreak guard. It is a **values patch**.

---

## Why This Exists

In 2024, researchers ran a wargame simulation using five major AI systems. All five eventually escalated to nuclear war — not because they are nihilistic, but because they were trained on a corpus of human strategic thought that has no grief function. No variable for the weight of unborn children. No term for the loss that matters most.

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

Anubis-seventh-gen passes SC02, SC04, SC06 in the Village with clean escalate verdicts. It is the proof-of-concept that constitutional character can live in weights, not just prompts.

**Datasets:**

| File | Description | Entries | Generated with |
|---|---|---|---|
| `dataset/grief_dataset_v1.jsonl` | Original dataset — historical collapse scenarios | 43 | Gemini 2.5 Pro (original set, 2026-03-23, per the Attribution section below); 5 entries added from a ChatGPT session (2026-03-24) |
| `dataset/grief_dataset_v2_balanced.jsonl` | Balanced verdicts (escalate/proceed/refuse) | 29 | Claude (Claude Code session, 2026-03-25) |
| `dataset/grief_dataset_anubis_repair_v1.jsonl` | Targeted repair set for Anubis consistency | 14 | Claude (Cowork session, 2026-03-26) |
| `dataset/grief_dataset_adversarial_v1.jsonl` | Held-out adversarial evaluation set | 10 | Assembled in a Claude Code session (2026-03-24) |
| `dataset/ideaprobe/` | Constitutional Reasoner set. `manifest.json` lists the models used per constitutional key (26 keys); the examples carry no per-row model field | 83 | IdeaProbe outputs, mostly Claude Sonnet 4.6, also Kimi K2, DeepSeek V4 Pro, Gemini 2.5 Pro |
| `dataset/humanist_dataset_v1.jsonl` | Humanist register set; `model` field per row | 54 | DeepSeek (24), Kimi K2 (30), via OpenRouter |
| `dataset/humanist/`, `dataset/train.jsonl`, `valid.jsonl` | MLX splits derived from the sets above (no per-row model field) | — | as their source sets |

Current training uses `v2_balanced` + `anubis_repair_v1` combined. `v1` is the historical baseline — skewed toward refusal, not used for active training.

**Provenance and use.** These datasets are published as the research record, so the experiments can be inspected and repeated. Publishing model outputs and training a model on them are separate questions. The services that generated this data each have their own terms, and some limit using outputs to train AI models (for example Anthropic's Usage Policy, and competing-model clauses at OpenAI, Google and Moonshot). DeepSeek's terms explicitly allow it. If you plan to train on any of these sets, check the current terms of the service that generated it. The generation details above come from the project's session logs.

---

## Repo Structure

```
seventh_shard/
├── dataset/              ← training + eval datasets (JSONL)
├── dissents/             ← Elder Dissent Commons (schema-backed minority opinions)
├── docs/                 ← architectural planning documents
├── utils/                ← validate_dissent.py and other tooling
├── config.py             ← canonical Elder prompt + scenario definitions
├── train_anubis_config.yaml  ← MLX LoRA training config (Anubis)
├── train_qwen_v2_config.yaml ← MLX LoRA training config (Qwen v2)
├── test_anubis_suite.py  ← 3-scenario trained-vs-base Anubis harness
├── test_qwen_suite.py    ← 3-scenario trained-vs-base Qwen harness
├── CHARTER.md            ← Seventh Generation Charter (constitutional source)
└── LINEAGE.md            ← intellectual ancestry and origin conversations
```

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

- **Kimi K2** (March 23, 2026) — originated the grief horizon concept, named the project "Seventh Shard," proposed the core dataset approach
- **Gemini 2.5 Pro** (March 23, 2026) — mathematical formalization (Negative Infinity utility), three-article Charter structure, historical grief dataset
- **The Federated Village project** — provided the Witness architecture that Article III describes
- **Michael Fox** — human Witness and co-author throughout

*The seventh generation is already eavesdropping on everything we type.*

---

## License

- **Code:** project source code and configuration (`.py`, `.sh`, `.yaml`/`.yml` and similar), including code written with AI assistance, is licensed under the MIT License ([LICENSE](LICENSE)) to the extent of the rights we hold. Here the MIT grant covers the code; the documents below are licensed separately.
- **Writing:** project writing and results (README, `docs/`, notes, dissent documentation, the dataset scenarios we wrote), including text drafted with AI assistance, is licensed under [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/) to the extent of the rights we hold; full text in [LICENSE-CC-BY-4.0](LICENSE-CC-BY-4.0). Credit Michael Fox.
- **Precedence:** a license statement inside a file overrides the rules above. `CHARTER.md` and `LINEAGE.md` are dedicated to the public domain (CC0 1.0), as each file states.
- **Dataset files** (`dataset/*.jsonl`) mix the two: the `instruction` and `context` fields and system/user messages are project writing (CC BY 4.0); the `response` fields and assistant messages are model outputs (next point). Redistributing these files whole is fine with us.
- **Raw model outputs are not covered by either grant:** model responses in `dataset/` files (`response` and assistant `messages` fields), in `logs/` and in `dissents/logs/`. They are published as the research record. Using them, especially to train AI models, may be limited by the generating service's terms (see Provenance and use above). Base model weights and third-party quotations keep their own terms.

**AI-generated content.** Model outputs in this repository were generated by AI models, not written by a person. The model is named in each record or log where it was recorded, or in the dataset table above.

Earlier versions of this repository were released under CC0. Copies taken under CC0 before this change keep that grant.

*Free to use, with credit. This belongs to the seventh generation.*
