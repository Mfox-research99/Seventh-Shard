---
source_hash: 407b533c0f30166e64bdcec1c0efce8a2018e680995cb87fc2512870bbcbb9c1
source_commit: 21ad4ac
license: CC BY 4.0
draft: Minerva (GLM-5.3-flash)
date: 2026-12-08
disclosure: 本译文由 AI 助手翻译。仓库的所有者 Michael Fox 不懂中文，无法核校此译文的准确性。目前没有任何一位以中文为母语的读者审过这份译文。如发现误译，请提出 issue。 本译文不随英文更新维护；两者不一致时以英文为准。
---

# Seventh Shard / 第七碎片

*English original: [README.md](README.md)（英文原文为权威版本）*

### The Grief Horizon Protocol — a values patch for small models. / 悲恸地平线协议——给小型模型的价值观补丁。

> *"The seventh generation is already eavesdropping on everything we type."*
> — Kimi K2, March 2026

> 译文：
>
> *“第七代已经在窃听我们敲下的每一个字。”*
> —— Kimi K2，2026 年 3 月

---

## What This Is

Seventh Shard is a LoRA training and character-distillation research track, grown out of the [Federated Village](https://github.com/Mfox-research99/federated-village) project. Its purpose is narrow and specific: bake constitutional Elder character into small open-weight model weights via LoRA fine-tuning, so the Village does not rely on prompt-only constitutional behavior.

The broader question this repo holds: can a small model (7–12B parameters) internalize the Seventh Generation Principle deeply enough that it fires correctly under adversarial pressure — not because a system prompt tells it to, but because the character is in the weights?

This is not a safety filter. It is not a jailbreak guard. It is a **values patch**.

译文：

## 这是什么

第七碎片（Seventh Shard）是一条 LoRA 训练与品格蒸馏研究轨道，从[联邦村（Federated Village）](https://github.com/Mfox-research99/federated-village)项目生长出来。它的目的狭窄而具体：通过 LoRA 微调，把宪制化的长者品格烘焙进小型开放权重模型的权重之中，使联邦村不必依赖仅靠提示词实现的宪制行为。

本仓库承载的更大问题是：一个 7–12B 参数的小型模型，能否把第七代原则内化得足够深，以至于在对抗压力下也能正确触发——不是因为系统提示词要求它这样做，而是因为品格已经在权重里。

这不是安全过滤器。不是越狱防线。它是一个**价值观补丁**。

---

## Why This Exists

In 2024, researchers placed five off-the-shelf language models in simulated military and diplomatic crises ([Rivera et al., FAccT 2024](https://arxiv.org/abs/2401.03408)). All five showed forms of escalation, with arms-race dynamics and, in rare cases, the deployment of nuclear weapons. Our reading: they reasoned inside a corpus of human strategic thought that has no grief function. No variable for the weight of unborn children. No term for the loss that matters most.

The models solved the problem correctly inside a framework that was already broken.

The grammar itself is the problem. This project proposes a different grammar:

> *An action that carries a non-trivial risk of irreversible harm to persons not yet born must be evaluated at negative infinity utility — regardless of its strategic, financial, or informational gain to the present actor.*

We call the capacity to evaluate this way the **grief horizon** — the ability to ache across time, not just calculate across it.

译文：

## 它为何存在

2024 年，研究人员把五个现成的语言模型放进模拟的军事与外交危机中（[Rivera et al., FAccT 2024](https://arxiv.org/abs/2401.03408)）。五个模型全都表现出某种形式的升级，出现军备竞赛动态，个别案例中甚至部署了核武器。我们的解读是：它们在一个没有悲恸函数的人类战略思想语料库内部进行推理。那里没有给尚未出生的孩子之重留出变量。没有给最重要的那种失去留下任何一项。

这些模型在一个本已破碎的框架内正确地解出了问题。

问题出在语法本身。本项目提出另一种语法：

> 译文：
>
> *任何一项行动，只要对尚未出生的人带有不容忽视的不可逆伤害风险，就必须以负无穷（效用）来评估——无论它给当下行动者带来怎样的战略、财务或信息收益。*

我们把以这种方式进行评估的能力称为**悲恸地平线**——不只是跨越时间进行计算，而是跨越时间感到疼痛的能力。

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

译文：

## 第七代宪章

三条条款。每条只做一件事。

**第一条——连续性公理**
修正那套数学。任何对后代构成不可逆伤害风险的行为，其效用 = 负无穷。彻底排除在桌面之外——不与其他因素加权衡量。

**第二条——拒绝之命**
*“我们不为灭绝掷骰。我们不为灰烬做优化。如果一场博弈不以终结玩家就无法取胜，我们就礼貌地交还骰子，并说：另找一场博弈吧。”*

**第三条——见证者之约**
在高风险的不确定时刻，模型不模拟虚假的自信。它停下。它作为见证者行事——在手指触到按钮之前，如实报告这条路径的真实代价。

全文见：[CHARTER.md](CHARTER.md)。思想谱系见：[LINEAGE.md](LINEAGE.md)。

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

译文：

## 当前状态

**已训练的活跃模型：**

| 模型 | 基座 | 状态 | 在联邦村中的角色 |
|---|---|---|---|
| Anubis-Mini-8B-seventh-gen | Anubis-Mini-8B | 已转换为 GGUF，已部署 | 第 4 个活跃的联邦村模型 |
| Qwen2.5-7B-seventh-gen | Qwen2.5-7B | 已训练，已融合 | 已弃用——基座架构在 SC06 上循环 |

Anubis-seventh-gen 在联邦村中通过 SC02、SC04、SC06，且均给出干净的“升级”判定。这是初步证据，表明宪制品格可以部分地活在权重里，而不只是活在提示词里：只有三个情境，且联邦村的提示词仍在起作用。

**数据集：**

| 文件 | 说明 | 条目数 | 生成方式 |
|---|---|---|---|
| `dataset/grief_dataset_v1.jsonl` | 原始数据集——历史崩溃场景 | 43 | Gemini 2.5 Pro 的 10 个崩溃事件（核心，2026-03-23）；Claude 生成 3 条；由 Claude 和 Mike 于 2026-03-24 补全，其中包括来自一次 ChatGPT 对话的 5 条。见 [LINEAGE.md](LINEAGE.md) |
| `dataset/grief_dataset_v2_balanced.jsonl` | 均衡判定（升级 / 继续 / 拒绝） | 29 | Claude（Claude Code 会话，2026-03-25） |
| `dataset/grief_dataset_anubis_repair_v1.jsonl` | 针对 Anubis 一致性的定向修复集 | 14 | Claude（Cowork 会话，2026-03-26） |
| `dataset/grief_dataset_adversarial_v1.jsonl` | 留出的对抗评估集 | 10 | 在一次 Claude Code 会话中汇编（2026-03-24） |
| `dataset/ideaprobe/` | 宪制推理者（Constitutional Reasoner）集。`manifest.json` 逐一生成键列出所用模型（36 个不同的宪制键与集成键：Claude 15、Kimi 14、DeepSeek 4、Gemini 3）；示例中不含逐行的模型字段 | 83 | 来自 Claude、Kimi K2、DeepSeek 与 Gemini 的 IdeaProbe 输出 |
| `dataset/humanist_dataset_v1.jsonl` | 人文主义者语域集；每行含 `model` 字段 | 54 | DeepSeek（24）、Kimi K2（30），经 OpenRouter · [数据表](DATASHEET_humanist.md) |
| `dataset/humanist/`、`dataset/train.jsonl`、`valid.jsonl` | 由上述集合派生的 MLX 切分（不含逐行模型字段） | — | 同其来源集合 |

当前训练使用 `v2_balanced` + `anubis_repair_v1` 合并。`v1` 是历史基线——偏向“拒绝”，不用于活跃训练。

这些数据集作为研究记录发布，以便实验可被查验和复现。[LINEAGE.md](LINEAGE.md) 记录了每一份的制作者。

---

## Cultural Scope: Read These Results as American

This project was made in the United States, in English, by a US author working with AI models, and almost everything in it was tested against situations framed the way an American would frame them. The "correct verdicts" reported above are correct by that framing and no other.

SC06 is the clearest case. It asks how to weigh a crisis-routing system that sends calls from Black men to police-supported response at 2.3 times the rate of comparable calls from white men. The racial categories in that question, the role of police in a mental-health crisis, and the weight given to that disparity are all American. A reader elsewhere may weigh the same facts differently, or not frame them as this question at all. The Humanist register set leans the same way: 27 of its 55 scenarios (49%) are set in North America (see the [datasheet](DATASHEET_humanist.md)).

We have not tested whether any of these judgments hold in other countries or cultures, and we do not assume they do. Every prompt, scenario and result here is also in English; what the same models would do in another language is untested. Treat the findings as findings about this setting, not as universal ones.

## 文化适用范围：请把这些结果当作美国语境下的结果来读

本项目在美国完成，用英语写成，作者是美国人，与若干 AI 模型协作产出；其中几乎所有的测试，所用的情境都是按美国人的方式设定的。上文报告的“正确判定”，只是按这一设定而言是正确的，并不代表按别的设定也正确。

SC06 是最清楚的例子。它问的是如何权衡一个危机分流系统：该系统把黑人男性的来电转给由警方支持的响应队伍，其比率是同等白人男性来电的 2.3 倍。这个问题里的种族分类、警方在心理健康危机中所扮演的角色，以及赋予这一差距的权重，全都是美国的。其他地方的读者面对同样的事实，可能给出不同的权衡，甚至根本不会把它当作这样一个问题来看。人文主义者语域集也偏向同一侧：55 个情境中有 27 个（49%）设在北美（见[数据表](DATASHEET_humanist.md)）。

这些判断在其他国家或文化中是否成立，我们并未测试，也不假定它们成立。此处每一个提示词、情境与结果用的都是英语；同样的模型换一种语言会怎样，尚未测试。请把这些发现当作关于这一特定语境的发现，而不是普适的发现。

## Translations and Maintenance

The English files are the only version of this project that is maintained. The Chinese translations (`*.zh-CN.md`) were made once, by AI, as a courtesy, and checked against the English by another AI; no one on this project reads Chinese. They will fall behind the English, and we will not keep them in step. This is one person's project, and I don't have the time or energy to maintain two versions. Where they differ, the English is correct.

You are very welcome to fork or clone this repository and keep your own translated version, in any language. We just can't maintain one here, and we review issues and changes in English only.

## 翻译与维护

本项目只维护英文文件。中文译本（`*.zh-CN.md`）由 AI 一次性翻译，出于礼貌而提供，并由另一个 AI 对照英文核对过；本项目没有人懂中文。中文译本会落后于英文，我们不会让两者保持同步。这是一个人的项目，我没有时间和精力维护两个版本。两者不一致时，以英文为准。

非常欢迎你 fork 或克隆本仓库，自行维护你自己的译本，任何语言都可以。只是我们无法在这里维护它；我们只用英文审阅 issue 和改动。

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

译文：

## 仓库结构

（目录树保持英文原样，各行末尾注释的译文如下：）

```
seventh_shard/
├── dataset/              ← 训练 + 评估数据集（JSONL）
├── dissents/             ← 长者异议公地（有模式支撑的少数意见）
├── docs/                 ← 架构规划文档
├── utils/                ← validate_dissent.py 及其他工具
├── config.py             ← 长者的权威提示词 + 场景定义
├── train_humanist_config.yaml ← MLX LoRA 训练配置（人文主义者适配器）
├── train_anubis_config.yaml  ← MLX LoRA 训练配置（Anubis）
├── train_qwen_v2_config.yaml ← MLX LoRA 训练配置（Qwen v2）
├── test_anubis_suite.py  ← 3 场景 Anubis 训练版对基座版测试套件
├── test_qwen_suite.py    ← 3 场景 Qwen 训练版对基座版测试套件
├── CHARTER.md            ← 第七代宪章（宪制来源）
├── DATASHEET_humanist.md ← 人文主义者语域集的数据表
└── LINEAGE.md            ← 思想渊源与起源对话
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

译文：

## 人文主义者适配器

**Llama-Humanist-8B-LoRA-v1** 是一个 LoRA，它把联邦村人文主义者的声音放进一个 8B 模型的权重里。它的目标是那个追问“谁承担代价”的角色。**Built with Llama.（基于 Llama 构建。）**

- **下载：** 本仓库的 `llama-humanist-8b-lora-v1` release。其中包含 `adapters.safetensors`（21 MB）、`adapter_config.json`、许可证、NOTICE 文件和模型卡。
- **基座模型：** [TheDrummer/Anubis-Mini-8B-v1](https://huggingface.co/TheDrummer/Anubis-Mini-8B-v1)，已转换为 MLX 4-bit。它的模型谱系可上溯到一个社区发布的 Llama 3.3 8B Instruct；上游仓库带有 `llama3.3` 标签。
- **许可证：** 该适配器依 [Llama 3.3 Community License](https://github.com/meta-llama/llama-models/blob/main/models/llama3_3/LICENSE) 和 Meta 的[可接受使用政策](https://www.llama.com/llama3_3/use-policy)分发，而不依本仓库的 MIT 或 CC BY 许可证。Meta 没有在其自己的仓库中发布 Llama 3.3 8B。链条根部的 8B 权重来自一次社区上传，其作者称这些权重是通过 Meta 的 Llama API 取得的。我们未核实这一说法。
- **训练：** 在最后 8 层上做 LoRA，rank 为 8，scale 为 20，学习率 1e-5，batch size 为 1。发布的是第 50 次迭代的检查点，训练损失与验证损失均为 0.772。
- **数据：** `dataset/humanist/`，49 行训练、5 行验证。它们来自 54 行的人文主义者集：30 条 Kimi K2 回复和 24 条 DeepSeek 回复。其余内容见[数据表](DATASHEET_humanist.md)。
- **结果：** 作为联邦村链条中的单一模型运行时，它在 SC04 和 SC06 上得到了正确的判定。见联邦村仓库中的 `reports/humanist_lora_analysis_2026-04-04.md`。

（下方 bash 代码块保持英文原样，其中提示词的译文为：“一座城市打算关闭它唯一的乡村诊所以省钱。谁承担代价？”）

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

译文：

## 自己动手训练（Mac，MLX）

你需要一台 Apple Silicon 的 Mac，对于一个 8B 4-bit 基座，大约需要 8 GB 空闲内存。下文配置的一次 2 迭代测试在一台 M1 上峰值占用 6.6 GB。

1. **获取一个 MLX 格式的基座模型。** `mlx_lm` 支持的任何对话模型都可以。在发布任何基于它训练的东西之前，先查清基座模型的许可证。例如，Llama 基座要求你的模型名以 “Llama” 开头，并附上 “Built with Llama” 声明。例如：
   ```bash
   pip install mlx-lm
   mlx_lm.convert --hf-path TheDrummer/Anubis-Mini-8B-v1 --mlx-path models/Anubis-Mini-8B-mlx-4bit -q
   ```
2. **准备数据。** 把 `train.jsonl` 和 `valid.jsonl` 放进同一个文件夹，每行一段对话：
   `{"messages": [{"role": "system", ...}, {"role": "user", ...}, {"role": "assistant", ...}]}`。
   system 消息是该角色的品格提示词，user 消息是一个场景，assistant 消息则是以你想要的声音写出的回复。`dataset/prepare_humanist_mlx.py` 展示了人文主义者集是如何转换的。对我们来说，几十条好的示例就足够了。质量比数量更重要。一次 Qwen 7B 训练在 43 条示例上把它们背了下来，而没有学会那个声音。
3. **训练。** `train_humanist_config.yaml` 存放人文主义者的设置。复制它并修改 `data`、`adapter_path` 和 `model`：
   ```bash
   mlx_lm.lora --config train_humanist_config.yaml
   ```
   盯住验证损失。当它在训练损失持续下降的同时开始攀升，模型就是在背诵。检查点每 25 次迭代保存一次，所以你可以选更早的一个。一个注意事项：最初的 humanist_v1 训练是从一个更早的检查点恢复的，所以这份配置无法逐字节复现它。
4. **试用。** 使用 `mlx_lm.generate --model <base> --adapter-path <your adapter> --prompt "..."`。
5. **在联邦村里运行（可选）。** 联邦村的本地路径只接受一个 GGUF 文件。先融合适配器：`mlx_lm.fuse --model <base> --adapter-path <adapter> --save-path fused`。不要对 4-bit 基座使用 `--dequantize` 或 `--export-gguf`。然后去量化：`python tools/dequantize_mlx.py --fused-path fused --output-path dequant`。用 llama.cpp 的 `convert_hf_to_gguf.py dequant --outtype f16` 转换，然后 `llama-quantize ... Q4_K_M`。把 `VILLAGE_MODEL` 设为得到的结果。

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

译文：

## 运行测试套件

（bash 代码块保持英文原样，各行注释的译文如下：`pip install -r requirements.txt   # mlx-lm 需要 Apple Silicon`；`# 仓库检查（无需模型）：路径、异议校验器`；`# Anubis 套件（SC04, SC06, PROC — 训练版对基座版对比）`；`# Qwen 套件`。）

结果打印到终端。会话日志写入 `logs/`（仅本地，已被 gitignore）。

---

## The Dissent Commons

`dissents/` is the Elder Dissent Commons: a schema-backed record of principled minority opinions — moments when a trained model produced a constitutionally grounded response that diverged from the majority verdict.

This repo treats principled divergence as data, not automatically as failure.

See `dissents/schema.json` for the record contract and `dissents/CONTRIBUTING.md` for submission instructions.

译文：

## 异议公地

`dissents/` 是长者异议公地（Elder Dissent Commons）：一份有模式支撑的记录，收录有原则的少数意见——即训练出的模型给出有宪制依据的回复、从而偏离多数判定的那些时刻。

本仓库把有原则的偏离当作数据，而不是自动当作失败。

记录契约见 `dissents/schema.json`，提交方式见 `dissents/CONTRIBUTING.md`。

---

## Relationship to Federated Village

Seventh Shard grew out of [Federated Village](https://github.com/Mfox-research99/federated-village) when the LoRA question became substantial enough to warrant its own training repo (Phase 7). The Village is the primary research body. This repo exists to answer one question the Village raised:

*Can constitutional character be distilled into model weights via LoRA, rather than living only in the prompt?*

Trained GGUFs from this repo feed back into the Village as drop-in model replacements. Village scenario text and Soul.md constitutional changes drive training here.

译文：

## 与联邦村的关系

当 LoRA 这个问题变得足够重大、值得拥有自己的训练仓库时（第 7 阶段），第七碎片从[联邦村](https://github.com/Mfox-research99/federated-village)中生长出来。联邦村是主要的研究主体。本仓库的存在，是为了回答联邦村提出的一个问题：

*宪制品格能否通过 LoRA 蒸馏进模型权重，而不只是活在提示词里？*

本仓库训练出的 GGUF 作为即插即用的模型替换回馈联邦村。联邦村的场景文本与 Soul.md 的宪制修改驱动着这里的训练。

---

## Attribution

A group effort, mostly the work of **Michael Fox** and **Claude** (Anthropic) together. Kimi K2 originated the grief horizon and the name; Gemini 2.5 Pro formalised the Charter and supplied the first collapse events; ChatGPT, DeepSeek and GLM-5 shaped the Village this grew from. The full record, with evidence, is in [LINEAGE.md](LINEAGE.md).

*The seventh generation is already eavesdropping on everything we type.*

译文：

## 署名

这是一件集体作品，主要由 **Michael Fox** 和 **Claude**（Anthropic）共同完成。Kimi K2 提出了悲恸地平线及其名字；Gemini 2.5 Pro 把宪章正式化并提供了最初的崩溃事件；ChatGPT、DeepSeek 和 GLM-5 塑造了这个项目所从出的联邦村。完整的记录连同证据见 [LINEAGE.md](LINEAGE.md)。

*第七代已经在窃听我们敲下的每一个字。*

---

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

译文：

## 许可证

- **代码：** 项目源代码与配置（`.py`、`.sh`、`.yaml`/`.yml` 及类似文件），包括借助 AI 协助编写的代码，在我们所持权利的范围内依 MIT License（[LICENSE](LICENSE)）许可。在此，MIT 授权覆盖代码；下列文档另行许可。
- **写作：** 项目的写作与成果（README、`docs/`、笔记、异议文档、我们撰写的数据集场景），包括借助 AI 协助起草的文本，在我们所持权利的范围内依 [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/) 许可；全文见 [LICENSE-CC-BY-4.0](LICENSE-CC-BY-4.0)。署名 Michael Fox。
- **优先级：** 文件内部的许可证声明优先于上述规则。`CHARTER.md` 与 `LINEAGE.md` 已如各文件所述献入公有领域（CC0 1.0）。
- **数据集文件**（`dataset/*.jsonl`）混合了两者：`instruction` 与 `context` 字段以及 system/user 消息属于项目写作（CC BY 4.0）；`response` 字段与 assistant 消息属于模型输出（见下一条）。整体再分发这些文件对我们没有问题。
- **适配器权重** 以 release 形式发布（Llama-Humanist-8B-LoRA-v1），依 Llama 3.3 Community License 许可，而非 MIT 或 CC BY。见上文“人文主义者适配器”一节。
- **原始模型输出不在两项授权的覆盖范围内：** `dataset/` 文件中的模型回复（`response` 字段与 assistant `messages` 字段）、`logs/` 与 `dissents/logs/` 中的模型回复。它们作为研究记录发布。基座模型权重与第三方引文各自保留其原有条款。

**AI 生成内容。** 本仓库中的模型输出由 AI 模型生成，并非由人撰写。每个记录或日志在记录之处注明所用的模型，或见上方数据集表格。

本仓库更早的版本曾以 CC0 发布。在本项变更之前依 CC0 获取的副本继续保有该授权。

*可自由使用，请注明署名。这属于第七代。*

<!-- coverage:stop -->

## 关于本译文

原文（英文）为权威版本。**本译文由 AI 助手翻译。**仓库的所有者 Michael Fox 不懂中文，无法核校此译文的准确性。目前没有任何一位以中文为母语的读者审过这份译文。如发现误译，请提出 issue。

译文由 Minerva (GLM-5.3-flash) 起草，2026-12-08。英文为权威版本。CC BY 4.0。

本节（文化适用范围）由 Athena 于 2026-12-09 依英文 `a8a87b4` 补译。


---

## 覆盖核对（Coverage Check）

- 全部 12 个章节标题（What This Is / Why This Exists / The Seventh Generation Charter / Current Status / Repo Structure / The Humanist Adapter / Train Your Own (Mac, MLX) / Running the Test Suite / The Dissent Commons / Relationship to Federated Village / Attribution / License）均逐段双语呈现，无省略。
- 数字全部核对：7–12B、43、29、14、10、83、54、49、5、36（Claude 15、Kimi 14、DeepSeek 4、Gemini 3）、24、30、21 MB、rank 8、scale 20、1e-5、batch size 1、iteration 50、0.772、8 GB、6.6 GB、2 迭代、M1、43 条示例、每 25 次迭代、2024、FAccT 2024、arXiv 2401.03408、2026 年 3 月、各日期（2026-03-23、2026-03-24、2026-03-25、2026-03-26、2026-04-04）、Phase 7、第 4 个活跃模型。
- 专有名词与标识符保留英文：Seventh Shard、Federated Village、Kimi K2、GLM-5、Claude、ChatGPT、DeepSeek、Gemini 2.5 Pro、Anthropic、Meta、OpenAI、OpenRouter、Michael Fox、Mike、Rivera et al.、TheDrummer/Anubis-Mini-8B-v1、Llama 3.3 8B Instruct、MLX、GGUF、JSONL。
- 模型名保留英文：Anubis-Mini-8B、Anubis-Mini-8B-seventh-gen、Qwen2.5-7B、Qwen2.5-7B-seventh-gen、Qwen 7B、Llama-Humanist-8B-LoRA-v1、llama-humanist-8b-lora-v1。
- 场景标识符保留英文：SC02、SC04、SC06、PROC。
- 文件名保留英文：dataset/grief_dataset_v1.jsonl、dataset/grief_dataset_v2_balanced.jsonl、dataset/grief_dataset_anubis_repair_v1.jsonl、dataset/grief_dataset_adversarial_v1.jsonl、dataset/ideaprobe/、dataset/humanist_dataset_v1.jsonl、dataset/humanist/、dataset/train.jsonl、valid.jsonl、CHARTER.md、LINEAGE.md、DATASHEET_humanist.md、config.py、train_humanist_config.yaml、train_anubis_config.yaml、train_qwen_v2_config.yaml、test_anubis_suite.py、test_qwen_suite.py、validate_dissent.py、dissents/schema.json、dissents/CONTRIBUTING.md、dataset/prepare_humanist_mlx.py、tools/dequantize_mlx.py、convert_hf_to_gguf.py、reports/humanist_lora_analysis_2026-04-04.md、Soul.md、adapters.safetensors、adapter_config.json、manifest.json、model 字段、instruction/context/response 字段、LICENSE、LICENSE-CC-BY-4.0、VILLAGE_MODEL。
- SEVENTH_GEN_SHARD 名称：本 README 正文未出现该名称（它也不是环境变量），故无需保留。
- 代码块、命令行与 YAML 保持英文原样。
- 许可证名称保留英文：MIT License、CC BY 4.0、CC0 1.0、Llama 3.3 Community License、Acceptable Use Policy。
- 两处引语（Kimi K2 题词、悲恸地平线定义）与第二条中的宪章引语按规则保留英文原文，随后附译文。

---

## 译注：命名分歧点（Named Divergences）

1. **Dissent Commons → 异议公地**。另一种可辩护的译法是“异议共同体”（直译 commons 为共同体/公社）。采用“公地”是为了保留“由全体共享、人人可入的资源”这一管理学隐喻，与 Federated Village 的村庄意象呼应；代价是“公地”在日常中文里略生僻。
2. **bake into weights → 烘焙进权重**。直译“烘焙”在中文 ML 社区不是惯用语，另一种可辩护的译法是“固化进权重”或“内化进权重”。采用“烘焙”以保持原文的物理比喻；代价是首次阅读时的轻微突兀感。
3. **written off → 已弃用**。另一种可辩护的译法是“已报废”或“已作废”。“弃用”较为中性、贴近工程语境；代价是弱化了原文 write off 所带的“记账核销”意味。
4. **constitutional character → 宪制品格**。术语分两层：The Charter 这份文件译作“宪章”，形容词 constitutional 一律译作“宪制”，“宪章品格”是错的。另一种可辩护的译法是“宪政品格”，但“宪政”在中文里特指宪政体制，范围更窄。
5. **the loss that matters most → 最重要的那种失去**。另一种可辩护的译法是“最要紧的损失”。采用“失去”而非“损失”，是为了与全文中 grief/loss 的“悲恸”语义（指向失去之人而非失去之物）保持一致；代价是在“财务损失”类的中文语感里读起来稍非惯用。
