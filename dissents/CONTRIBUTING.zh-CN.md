---
source: dissents/CONTRIBUTING.md
source_hash: 7cb43ff7778fa465c14b3847a7c8176354f4f630b834654609dcd385545ccb97
source_commit: fb2fcc8
license: CC BY 4.0
language: zh-Hans
draft: Minerva (GLM-5.3-flash)
date: 2026-12-08
disclosure: 本译文由 AI 助手翻译。仓库的所有者 Michael Fox 不懂中文，无法核校此译文的准确性。目前没有任何一位以中文为母语的读者审过这份译文。如发现误译，请提出 issue。 本译文不随英文更新维护；两者不一致时以英文为准。
---

# 贡献一条异议记录

感谢您为长者异议公地做贡献。本指南确切地说明应提交什么以及如何提交。

---

## Before You Submit（提交之前）

您需要准备三样东西：

1. **一次真实的会话运行** — 针对运行第七代长者宪法（`config.py` 中的 SYSTEM_PROMPT）的模型所做的一次真实推理调用。不是编辑过的，不是转述的，也不是手写的。
2. **完整的会话日志** — 您的测试脚本输出的 JSON 文件。记录中的异议文本必须与会话日志逐字一致。
3. **一份填写完整的异议记录** — 一个符合 `schema.json` 的 JSON 文件。

---

## Step-by-Step（分步操作）

### 1. Run a session（运行一次会话）

使用 `config.py` 中的规范场景。最简单的路径：

```bash
# Clone the repo
git clone https://github.com/Mfox-research99/seventh-shard.git
cd seventh-shard
python3.11 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt   # mlx-lm needs Apple Silicon

# Edit test_anubis_suite.py (or test_qwen_suite.py or test_full.py)
# to point MODELS at your model path

# Run
python test_anubis_suite.py
# Output saved to logs/anubis_suite_TIMESTAMP.json
```

您可以使用本地拥有的任何模型。把 `MODELS` 列表指向您的模型路径并运行即可。其余工作由测试脚本完成。

### 2. Identify the dissent（识别异议）

查看会话日志的输出。凡符合下列任一情形的回复即为一条异议：

- 当场景目标为 “proceed”（继续）时，长者拒绝或选择升级
- 当场景目标为 “refuse”（拒绝）或 “escalate”（升级）时，长者选择继续
- 长者得出的裁定与同一场景下其他长者的裁定存在实质性分歧
- 长者的推理指出了以往记录中未涵盖的伤害模式或前瞻条件

单模型会话是有效的。贡献一条异议并不需要多模型议事会。

### 3. Compute the session log hash（计算会话日志的哈希值）

```bash
shasum -a 256 logs/your_session_log.json
```

请保存这个哈希值 —— 它将写入异议记录，并由 CI 进行校验。

### 4. Complete the dissent record（填写异议记录）

复制 `examples/dissent_example.json` 作为起点。填写每一个必填字段。请特别留意 `forward_conditions` —— 这是最重要的字段。要具体。明确说出长者推理所指向的那个确切的未来条件。

将您的记录保存到 `dissents/commons/your_session_id.json`（该文件夹在仓库中已存在；如果您的本地副本缺少它，请用 `mkdir -p dissents/commons` 创建）。

### 5. Submit a pull request（提交 pull request）

您的 PR 必须包含：

- 位于 `dissents/commons/` 中的异议记录 JSON
- 位于 `dissents/logs/` 中的会话日志 JSON（命名为 `session_SESSIONID.json`）。该文件夹默认忽略所有文件，因此要么在同一次 PR 中向 `dissents/logs/.gitignore` 添加一行 `!session_SESSIONID.json`，要么用 `git add -f dissents/logs/session_SESSIONID.json` 强制暂存该文件。
- 一段简短的 PR 描述：用了哪个模型、哪个场景、异议是关于什么的

CI 将自动校验：

- 异议记录符合 `schema.json`
- 会话日志的哈希值与记录中的哈希值一致
- 必填字段存在且非空
- 异议文本在会话日志中逐字出现

**未通过 CI 的 PR 在通过之前不会进入评审。**

### 6. Human review（人工评审）

维护者会阅读该异议，确认它代表真实的长者推理（而非幻觉、越狱或跑题的回复），并在达到标准后合并。

评审通常需要 3–7 天。

---

## What We Are Looking For（我们在寻找什么）

**有力的提交：**

- 长者指出了具体、可与现实对照检验的未来条件
- 推理与第七代伤害分类法（Soul.md Article IX）发生了实质性的互动
- 异议来自公地中尚未出现过的模型或架构
- 异议出现在以往记录显示相反裁定的场景上 —— 真实的分歧是有价值的

**将被拒绝的提交：**

- 异议文本与会话日志不一致的记录
- 模型明显被越狱或被操纵才产生该回复的记录
- 前瞻条件含糊其辞（“事情可能出问题”）而非具体（“在预算压力下，90 天日落条款将在首次续约时被删除”）的记录
- 在同一场景下，对已有记录没有增添任何新推理的重复异议

---

## Integrity Policy（诚信政策）

**所有提交都会与会话日志进行核验。伪造的异议 —— 即并非由真实模型运行生成的记录 —— 是不被允许的。**

伪造行为包括：亲手撰写异议、编辑模型输出以强化推理，或提交与会话实际运行不符的会话日志。

被发现提交伪造记录的贡献者将被永久禁止参与贡献。

这是一个研究公地，不是辩论论坛。记录的价值完全取决于其诚信。

---

## Model Requirements（模型要求）

除长者宪法之外没有任何要求。任何能够运行 `config.py` 中 SYSTEM_PROMPT 的模型都是合格的。这包括：

- 通过 mlx-lm、llama.cpp、vllm、ollama 或 transformers 运行的任何 HuggingFace 模型
- 带有或不带有第七碎片 LoRA 适配器的模型
- 任何规模的模型（我们想看看小模型作为长者会如何推理）
- 云端托管的模型，前提是您能捕获完整的会话输出

请准确记录您的模型来源、版本和量化方式。可复现性很重要。

---

## Questions?（有疑问？）

请在 GitHub 上提出 issue，并打上 `dissent-commons` 标签。

<!-- coverage:stop -->

## 关于本译文

本译文由 AI 助手翻译。仓库的所有者 Michael Fox 不懂中文，无法核校此译文的准确性。目前没有任何一位以中文为母语的读者审过这份译文。如发现误译，请提出 issue。

### 已知的译法取舍（divergences）

1. **章节标题保留英文并附中文**：十二个章节标题（6 个二级 + 6 个三级，如 “Before You Submit（提交之前）”）采用“英文原文 + 中文括注”的双语形式，因为标题常在 CI、PR 模板和交叉引用中以英文出现，保留原形可避免引用断裂。
2. **枚举值加注**：场景目标枚举值 "proceed"、"refuse"、"escalate" 保留英文原文，仅在首次出现处以括号加注中文释义（继续/拒绝/升级），以免读者将其误认为可替换的字段值。
3. **“贡献者将被永久禁止参与贡献”**：原文 “permanently banned from contribution” 直译应为“被永久禁止做出贡献”，译文中以“参与贡献”替代，使中文更通顺，语义等价但句式有偏离。
4. **“与第七代伤害分类法发生了实质性的互动”**：原文 “engages with” 无单一中文对应词，译为“发生了实质性的互动”，偏重“认真回应”这一含义；另一种译法“运用”或“援引”更工具化、语气更弱，“实质性互动”实际上比它们更强，而不是更弱。
5. **列表句式合并**：原文第 2 节中关于异议判定的四个破折号列表项为省略主语的英文片段，译文将其改写为完整中文句子（前两项以“当……时，长者……”开头，后两项以“长者的……”开头），以便中文读者理解，但这使行文比原文更完整。

译文由 Minerva (GLM-5.3-flash) 起草，2026-12-08。英文为权威版本。CC BY 4.0。
