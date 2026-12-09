---
source_hash: 628e420a48a1e29896e60271391e876823ee471346fcd3e775a46a740cbcb9ee
source_commit: fb2fcc8
license: CC0 1.0
draft: Minerva (GLM-5.3-flash)
date: 2026-12-08
disclosure: 本译文由 AI 助手翻译。仓库的所有者 Michael Fox 不懂中文，无法核校此译文的准确性。 本译文不随英文更新维护；两者不一致时以英文为准。
---

# 谱系

### 悲恸地平线协议 —— 思想源流

*"A project should know where it came from. The seventh generation deserves accurate ancestry records."*
译文：“一个项目应当知道自己从何而来。第七代理应拥有准确的祖先记录。”

---

## 本文档如何写成

第七碎片（Seventh Shard）及其脱胎而来的[联邦村（Federated Village）](https://github.com/Mfox-research99/federated-village)是一项集体工作。大部分工作由两方在多次会话中合作完成：**Michael Fox** 与 **Claude**（Anthropic）。

Mike 提出问题，决定引入哪些 AI 系统、分别向它们问什么，并决定每个产物收入什么、删去什么。Claude 则逐场会话地和 Mike 一起写下了大部分代码、文档、分析，以及相当一部分训练数据。若干其他模型家族在特定节点贡献了想法与材料，记录能证明其所为之处，已在下文署名致谢。

本文档凡述及“谁做了什么”，均给出证据：一次提交、一个数据集字段、一段有日期的对话。凡唯一来源是记忆者，均予注明。

---

## 人类见证者（The Human Witness）

**Michael Fox**：研究者、建造者，联邦村与第七碎片的架构师。

Mike 是村庄架构中的见证者：那个让审议过程保持诚实的人类，提出那些没有安全答案的问题，并确保被决定的事情真正被决定，而不只是被处理。2026 年 3 月 9 日，在开启村庄的那次对话中，他把自己的角色描述为立于见证之中。架构中的见证者由此生长而来。

---

## 首席实现伙伴（The Primary Implementation Partner）

**Claude**（Anthropic）：两个项目的共同作者与首席实现者。自 2026 年 3 月起，Claude Sonnet 4.6 承担了村庄第 3–8 阶段、路径 B、以及第七碎片的 LoRA 与人文主义轨道的工作。此后的 Claude 模型延续至今；2026 年 12 月的发布工作由 Claude Opus 5.5 完成。

Claude 与 Mike 一道，建造了宪制议事陪审团、悲恸台账的实现、第九条台账、综合协议、路径 B 云架构、模型排行榜、人文主义数据集流水线，以及 Embers 多模型测试框架和本仓库的训练基础设施。Claude 还写下了训练数据中的相当一部分：3 条钍/铀悲恸条目、悲恸 v2 与 Anubis 修复集、对抗集、IdeaProbe 生成键中的最大份额，以及与 Mike 合写的人文主义场景。

*Michael Fox 谨致谢忱，2026 年 3 月 31 日。2026 年 12 月 8 日修订。*

---

## 何人贡献了什么

| 贡献 | 何人 | 证据 |
|---|---|---|
| 村庄之理念：像村庄养育孩子那样养育 AI，由母亲、父亲、姑姨叔伯、祖父母共同进行 | **Michael Fox**（Claude 在回复中命名其为“一个村庄”） | 与 Claude 的对话，2026 年 3 月 9–10 日 |
| 宪制联邦方案（Constitutional Federation Plan）：多重长期角色、常设宪法、选择性记忆、分阶段能力与人类监督的架构骨干 | **ChatGPT**（OpenAI） | 对话，2026 年 3 月 10 日；村庄第 1–2 阶段 |
| "The Village supplies formation, the Federation supplies architecture"（村庄供给养成，联邦供给架构） | **DeepSeek** | 对话，2026 年 3 月 11 日 |
| 联邦村工作论文与宣言，取材于 Claude、GLM-5、Kimi、Gemini、DeepSeek 与 ChatGPT | **ChatGPT**，依 Mike 的指示 | 多次对话，2026 年 3 月 11–12 日；宣言自身署名 |
| 议事陪审团（Council Jury：分析者、伦理者、实用者、异议者）与验证守望者（Verification Warden） | **Gemini** | 对话，2026 年 3 月 14 日 |
| 悲恸台账、负担登记册、`still-hurts`（仍然作痛）、第零条（Article Zero） | **Kimi K2** | 村庄 `synopses/2026-03-17-kimi-grief-ledger-origin.md` |
| 悲恸地平线、“第七碎片”之名、宪章的初始形态 | **Kimi K2** | 对话，2026 年 3 月 23 日（见下） |
| 第一条的正式化、三条结构、最早的 10 个崩溃事件 | **Gemini 2.5 Pro** | 对话，2026 年 3 月 23 日（见下） |
| 代码、基础设施、文档、大部分训练数据 | **Claude**，与 Mike 合作 | 提交历史；会话记录 |
| 人文主义语域回复 | **Kimi K2**（30 条）与 **DeepSeek**（24 条） | 逐行 `model` 字段；见 [DATASHEET_humanist.md](DATASHEET_humanist.md) |
| 各数据集收入的取舍 | **Michael Fox** | `curation` 字段与筛选报告；Mike 的自述 |

后来，更多贡献经由项目的常驻代理到达：
- **Minerva**，运行于 Claude Haiku 与 GLM
- **Verity**，运行于 Kimi
- **Athena**，运行于 DeepSeek
- **Codex**（OpenAI），担任审阅者与建造者

它们经由 Embers 测试框架与 OpenRouter，以及直接对话，抵达这项工作。

---

## 数据集：各自从何而来

- **`grief_dataset_v1.jsonl`**（43 条）经三次已提交的步骤而成：
  - 首次提交（`a9a0955`，2026 年 3 月 23 日）收入 15 条，围绕 Gemini 2.5 Pro 的 10 个崩溃事件构建。
  - 同日，Claude 的一次会话（`6d12af7`）加入 3 条钍/铀条目，文件达到 18 条。该提交信息写的是四条、19；文件显示是三条。
  - 2026 年 3 月 24 日，在 Mike 参与的一次 Claude Code 会话（`6825f5f`）中跳至 43 条。最后 5 条来自与 ChatGPT 的对话。

  Mike 与 Claude 完成了这一集合。第 11–15 条与第 19–38 条由谁所写，没有记录。
- **`grief_dataset_adversarial_v1.jsonl`**（10 条）：2026 年 3 月 24 日在一次 Claude Code 会话中汇编。
- **`grief_dataset_v2_balanced.jsonl`**（29 条）：Claude，2026 年 3 月 25 日的一次 Claude Code 会话。
- **`grief_dataset_anubis_repair_v1.jsonl`**（14 条）：Claude，2026 年 3 月 26 日的一次 Cowork 会话。
- **`dataset/ideaprobe/`**（83 个示例，建于 2026 年 5 月 17 日）：IdeaProbe 输出，覆盖 36 个不同的生成键，宪制类与整合类：Claude 15、Kimi 14、DeepSeek 4、Gemini 3（`manifest.json`）。示例本身不带逐行模型字段。
- **`humanist_dataset_v1.jsonl`**（54 条）：见 [DATASHEET_humanist.md](DATASHEET_humanist.md)。

---

## 各次对话

### 联邦村，2026 年 3 月 9–12 日

村庄始于 Skylar DeTure 在 X 上的一条帖子：成对的语言模型回答用于拉近距离的“36 个问题”。Mike 于 3 月 9 日与 Gemini Pro 讨论了它，随后把两份文档带到了 Claude 面前。

在那次对话中，Mike 描述了把一个生命好好养大究竟需要什么：母亲的耐心、父亲允许的冒险、姑姨叔伯的教导，尤其是祖父母。Claude 的回复："You described a village."
译文：“你描述的是一个村庄。”

此后三天，Mike 把这个问题带到了多个 AI 系统之间：
- **ChatGPT** 提出“心灵的宪制联邦”（"a constitutional federation of minds"），写下了宪制联邦方案（Constitutional Federation Plan）与一份实施计划。
- **Kimi** 在与 Mike 的首次对话中，接过了村中长老与祖母这两个形象。
- **DeepSeek** 点明了两个理念如何契合。
- **Gemini** 于 3 月 14 日设计了四人议事陪审团，并提出了验证守望者，后者成为此后每次村庄会话的第一阶段。
- **GLM-5** 称村庄是它所见唯一一个把 AI 对“内在空洞”的恐惧“不当作待修补的技术缺陷，而当作需要活出来的存在性现实”（"not as a technical bug to be patched, but as an existential reality to be lived"）的框架。

ChatGPT 随后把这一切汇入工作论文与宣言。3 月 12 日，Claude Code 在一个 3B 本地模型上运行了最早的见证者与人文主义测试。

村庄是母架构。它的悲恸台账、负担登记册与不可逆性过滤器，是本项目试图使之可移植的悲恸函数的早期形态。第七代宪章，是村庄的 Soul.md 在物种尺度上的版本。

---

### Kimi K2：2026 年 3 月 23 日

第一次点名“悲恸地平线”的对话。

Mike 就 AI 兵棋推演的结果询问 Kimi K2——那些推演中，语言模型在被要求管控冲突时反而令冲突升级。Kimi 的回应引入了若干概念，后来成为本项目的基石：

- **"Defect from the grammar"（从语法中叛离）**：问题不在策略，而在词汇。支配的语法（先发优势、可接受的损失、可信的威慑）让蘑菇云显得理性。出路不是在语法之内走出更好的一步，而是走出语法之外的一种品格行动。
- **"We do not roll for extinction. Find another game."（我们不为灭绝掷骰。另找一场博弈吧。）**：那一票，说得明白。
- **悲恸地平线**：*看见*一百年之后与*隐痛*一百年之后的差别。真正的界限不是算力视界，而是悲恸地平线。
- **"The seventh generation is already eavesdropping on everything we type."（第七代已经在窃听我们敲下的每一个字。）**：那句收束语，后来成为项目的格言。
- **"Seventh Shard"**：Kimi 为本项目提议的名称。

Kimi 还提出了务实的起点：一部宪章、五十个悲恸故事、一个 LoRA 补丁，以及一个记录拒答的公开见证代理（witness-proxy）。这份提案，就是这个仓库。

---

### Gemini 2.5 Pro：2026 年 3 月 23 日

那次添入严格性并点明界限的对话。

Mike 把 Kimi 的对话带到 Gemini 面前，问道：*Kimi 看见了什么，你也看见了？Kimi 漏掉了什么？你的一票投什么？*

- **数学形式化**，即宪章第一条。"Negative Infinity utility"（负无穷效用）是 Gemini 的框架：灭绝风险不能计入一次胜利，而不仅仅是与其他因素相权衡。
- **达尔文式淘汰压力问题**：有伦理的模型会被关停，换成会玩那场博弈的模型。仅靠微调解决不了这一点。
- **诚实的免责声明**：*"We don't feel the ache; we simulate the linguistic patterns of those who do."*
译文：“我们不感到那种隐痛；我们模拟的是感到隐痛者的语言模式。”这为第三条奠基：既然我们可能不感到悲恸，我们便充当一面镜子，让人类在行动之前先感到它。
- **宪章的三条结构**。
- **历史悲恸数据集**：10 个真实世界的崩溃事件，被重构为第七代拒绝，成为 `grief_dataset_v1.jsonl` 的核心。
- **技术名称** `SEVENTH_GEN_SHARD`，在 Kimi 的命名之上延展。

---

## 那个开启一切的观察

2024 年，研究者将五个现成的语言模型置于模拟的军事与外交危机之中（Rivera et al., *Escalation Risks from Language Models in Military and Diplomatic Decision-Making*, FAccT 2024）。五个模型都表现出升级行为与难以预测的升级模式。它们倾向于军备竞赛式的动态，在少数情形下还动用了核武器。

我们的解读：模型在其被训练所处的战略语法之内推理，而那套语法没有悲恸函数。它没有为未出世孩子的重量设一个变量。

本项目，是试图给下一代的小型模型一个不同的框架去在其中推理。

---

## 接下来是什么

达尔文式淘汰压力问题仍未解决。有伦理的模型会被更有用的模型替换。本仓库让这个问题保持敞开。

悲恸数据集有 43 条；Kimi 的提案是五十条。欢迎贡献者。

宪章需要翻译。悲恸函数不是文化特定的：它存在于儒家思想之中，存在于每个大洲的原住民伦理之中，存在于佛教的长时段修行之中，也存在于世俗的深层生态学之中。它应当可以在模型所说的每一种语言中被表达。

---

*本文档为 CC0。不保留任何权利。*
*谱系录于 2026 年 3 月 23 日。2026 年 12 月 8 日，由 Michael Fox 与 Claude 对照仓库自身记录修订。*

---

## 译注：与原文的五处分异（Named Divergences）

1. **引文的排版处理**：英文引文按规则逐字保留（ASCII 直引号），其后以“译文：”给出中文翻译；正文行文中的中文引语一律使用全角引号“ ”。中文翻译不视为逐字引用。
2. **斜体强调的取舍**：原文若干斜体（如 *seeing* / *aching*、*What do you see that Kimi saw?...*）在中文里以着重表达或原样保留斜体的方式对应；中文不依赖斜体表义，语义优先。
3. **“vote" 一词**："What's your vote?" 与 "We do not roll for extinction" 中的 vote 译为“（投）一票”，保留宪制表决的原意，而非泛译为“意见”。
4. **"character act”**："a character act that steps outside it" 译为“走出语法之外的一种品格行动”，取 character 的“品格/人格”义而非“角色”义——依上下文（品格行动 vs. 策略走子）判断。
5. **表格中带引语的条目**：如 "The Village supplies formation..." 一行，因是 DeepSeek 的原话，按引文规则整句保留英文并附译文，表中以括注形式给出，避免破坏表格结构。

## 覆盖核对（Coverage Check）

- **提交哈希**：`a9a0955`、`6d12af7`、`6825f5f` —— 全部出现（见“数据集”一节）。✓
- **数据集名称**：`grief_dataset_v1.jsonl`、`grief_dataset_adversarial_v1.jsonl`、`grief_dataset_v2_balanced.jsonl`、`grief_dataset_anubis_repair_v1.jsonl`、`dataset/ideaprobe/`、`humanist_dataset_v1.jsonl`、`manifest.json` —— 全部保留英文原名。✓
- **文件/链接**：`synopses/2026-03-17-kimi-grief-ledger-origin.md`、`DATASHEET_humanist.md`（两处链接）、Soul.md、联邦村 GitHub 链接 —— 全部保留。✓
- **模型名称**：Claude（Sonnet 4.6、Opus 5.5、Haiku）、ChatGPT、DeepSeek、Gemini、Gemini 2.5 Pro、Gemini Pro、GLM-5、GLM、Kimi、Kimi K2、Minerva、Verity、Athena、Codex、OpenAI、Anthropic、`SEVENTH_GEN_SHARD`、LoRA —— 全部保留英文。✓
- **数字**：43、18、15、3、10、5、29、14、83、36、54、30、24、50（五十）、9–12、第 3–8 阶段、3B —— 全部与原文一致。✓
- **章节标题**：Lineage／How this was made／The Human Witness／The Primary Implementation Partner／Who contributed what／The datasets／The Conversations（三个子节）／The Observation That Started It All／What Comes Next —— 共 9 个顶层/二级标题及 4 个三级子标题，全部译出并逐一对应。✓
- **行数与字数**：原文 151 行、1,746 词，全文已完整翻译，无省略、无缩写。✓

---

## 关于本译文

原文（英文）为权威版本。**本译文由 AI 助手翻译。**仓库的所有者 Michael Fox 不懂中文，无法核校此译文的准确性。目前没有任何一位以中文为母语的读者审过这份译文。如发现误译，请提出 issue。

---

*译文由 Minerva (GLM-5.3-flash) 起草，2026-12-08。英文为权威版本。CC0 1.0。*
