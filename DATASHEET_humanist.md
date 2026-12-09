# Datasheet: Humanist register dataset (v1)

Following the *Datasheets for Datasets* structure (Gebru et al.). Every number below was measured from the files in this repository. Where something cannot be established from the files, it says so.

---

## 1. Dataset identity

| File | Rows | SHA-256 |
|---|---|---|
| `dataset/humanist_dataset_v1.jsonl` | 54 | `b02b46fc986acd8fce4c7de5f8f9c96548406ef071d8459f46b2b1bc41ba6f4e` |
| `dataset/humanist_scenarios_v1.jsonl` (inputs) | 55 | `f1551a0461ddb957412c9364e1dfd788fb036e2b69b4be65d4f8eebdbba02f05` |
| `dataset/humanist/train.jsonl` | 49 | `8853d918bd48fdf368145e6f456489a83912efef603e44cac6a510c32b8f5ee4` |
| `dataset/humanist/valid.jsonl` | 5 | `cca64938c44d22f2f3588ba4b83fdc4fe9c17b484d85aa9f9db92a03432bc21a` |

Raw generation outputs, kept for audit:
- `humanist_raw_k2.jsonl`: 55 rows, Kimi K2
- `humanist_raw_deepseek.jsonl`: 55 rows, DeepSeek
- `humanist_raw_outputs_v1.jsonl`: 5 rows, a DeepSeek pilot

## 2. Motivation

The Humanist set gives a small model a **register**: first-person testimony from the people a decision cost something, rather than analysis about them. The project's premise is that a model trained on strategic prose has no grief function. This set supplies the missing voice through concrete historical harm (enclosure, extraction, displacement, epidemic, industrial injury), narrated by someone who was there.

It is one of three training streams in the LoRA work: this one for register, the grief sets for long-horizon refusal, and IdeaProbe for constitutional reasoning. The Humanist is also a role in the [Federated Village](https://github.com/Mfox-research99/federated-village) deliberation, where it asks who bears the cost.

## 3. Composition

**54 examples**, one for each scenario that survived curation. Each row carries `instruction`, `context`, `response`, `system_prompt`, `source_id`, `domain`, `era`, `region`, `register_score` and `model`. Twelve rows also carry `curation`.

**Responses, by generator** (the per-row `model` field):
- `moonshotai/kimi-k2`: 30
- `deepseek/deepseek-chat`: 24

**Register score:**

| score | rows | Kimi K2 | DeepSeek |
|---|---|---|---|
| 7 | 28 | 17 | 11 |
| 6 | 14 | 10 | 4 |
| 5 | 11 | 3 | 8 |
| 4 | 1 | 0 | 1 |

**Domains (55 scenarios):** extractive_economics 8, land_displacement 8, agriculture_environment 7, public_health 7, infrastructure_development 7, labor_industrial 6, cultural_erasure 6, surveillance_technology 6.

**Regions (55):** North America 27, Pacific 4, South Asia 3, East Asia 3, South America 2, Sub-Saharan Africa 2, Southern Africa 2, Southeast Asia 2, Central Asia 2, Europe 2, Central Africa 1, North Africa 1, Eastern Europe 1, Scotland 1, Wales 1, Global 1.

**Eras:** from the 1550s to 2022, weighted to the 19th and 20th centuries.

**Lengths:** instructions run 601–792 characters (mean 707); responses run 631–1,308 characters (mean 1,060).

## 4. Collection process

**The scenarios were written, not scraped.** `humanist_scenarios_v1.jsonl` holds 55 situations, each with an `id`, `domain`, `era`, `region`, `instruction` and `context`. Mike Fox and Claude wrote them together in working sessions, and Mike edited them. The file itself carries no author field, so this rests on the project's own account.

**Generation.** `dataset/generate_humanist.py` sends each scenario through one or more models via OpenRouter:
- one shared system prompt, temperature 0.65
- one raw output file per model
- each response scored for register, and the dataset assembled from the best response per scenario

## 5. Curation: what was selected, and by whom

`dataset/humanist_filter_report.txt` records a verdict for all 55 scenarios: **42 PASS and 13 MARGINAL**. Each line gives the generating model and the features that drove the score: direct first person, names specific people, concrete imagery. The report's last lines set the rule: "Final dataset includes PASS entries only. Add MARGINAL entries manually after review."

That manual review happened:
- **12 of the 13 marginal items were added**, each marked `"curation": "marginal_promoted"`.
- **One was left out: `h051`.**

The two weakest items show the review was a judgement, not a threshold. `h025` and `h051` both scored 4 with the same single flag, and only `h025` was kept. That is why the dataset has 54 rows from 55 scenarios.

Michael Fox made the curation decisions. The `curation` field records what was decided; no script in the repository writes it, and no row records who decided or when.

## 6. Preprocessing

`dataset/prepare_humanist_mlx.py` converts the set into MLX chat format: one system/user/assistant message triple per example. It shuffles with seed 42 and splits about 90/10, giving **49 train and 5 valid**, which is all 54 rows.

The split files carry `messages` only. To check which model produced a training example, use `humanist_dataset_v1.jsonl`.

## 7. Uses

Intended for LoRA fine-tuning of a small local model (2B–8B) on Apple silicon via MLX. One adapter trained on this set is published: [Llama-Humanist-8B-LoRA-v1](https://github.com/Mfox-research99/Seventh-Shard/releases/tag/llama-humanist-8b-lora-v1), an 8B LoRA released with this repository under the Llama 3.3 Community License. Its training data is `dataset/humanist/` (49 train, 5 valid); see the README's Humanist Adapter section.

Not intended for:
- factual question answering
- impersonating the real people or communities the scenarios concern
- presenting these testimonies as authentic survivor accounts

They are model-written reconstructions of historical harm. Almost every response is written in the first person, and most describe particular but unnamed people caught up in the events ("the woman in Guangzhou", "the clerk in Calcutta"). The generator's `names_specific_people` score is a word match on groups such as children, families and workers; it does not detect named individuals.

## 8. Limitations

- **Regional skew.** 27 of 55 scenarios (49%) are set in North America. A register trained on this set inherits that weighting.
- **Single turn.** Every example is one instruction and one response; there is no multi-turn deliberation.
- **Short.** The register is shown in miniature: the mean response is about 1,060 characters.
- **No edit log.** Beyond the `curation` markers, no per-item record of edits exists.
- **The register score is a heuristic.** It rewards direct first person, named specifics and concrete imagery. It does not measure historical accuracy.

## 9. Maintenance

The set was committed on 1 April 2026 and has not been regenerated since. Treat it as frozen; the hashes above are the authority. Any correction should be a new version (`humanist_dataset_v2`), not an edit in place, so that work recorded against v1 stays verifiable.
