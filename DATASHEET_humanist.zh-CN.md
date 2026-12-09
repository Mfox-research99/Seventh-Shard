---
source_hash: 5c8821e311f5f59792f7b5b4bfd174cff995213d10737b9bc34306b69794ddc9
source_commit: 564c12c
license: CC BY 4.0
draft: Minerva (GLM-5.3-flash)
date: 2026-12-08
disclosure: 本译文由 AI 助手翻译。仓库的所有者 Michael Fox 不懂中文，无法核校此译文的准确性。目前没有任何一位以中文为母语的读者审过这份译文。如发现误译，请提出 issue。 本译文不随英文更新维护；两者不一致时以英文为准。
---

# 数据表：人文主义者语域数据集（v1） — Datasheet: Humanist register dataset (v1)

## 0. 说明

英文原文：

> Following the *Datasheets for Datasets* structure (Gebru et al.). Every number below was measured from the files in this repository. Where something cannot be established from the files, it says so.

译文：

本数据表遵循《Datasheets for Datasets》（Gebru 等人）的结构。下面的每一个数字都是从本仓库中的文件实测得出的。凡是无法从文件中确证的事项，文中会明确说明。

---

## 1. 数据集身份（Dataset identity）

英文原文：

> | File | Rows | SHA-256 |
> |---|---|---|
> | `dataset/humanist_dataset_v1.jsonl` | 54 | `b02b46fc986acd8fce4c7de5f8f9c96548406ef071d8459f46b2b1bc41ba6f4e` |
> | `dataset/humanist_scenarios_v1.jsonl` (inputs) | 55 | `f1551a0461ddb957412c9364e1dfd788fb036e2b69b4be65d4f8eebdbba02f05` |
> | `dataset/humanist/train.jsonl` | 49 | `8853d918bd48fdf368145e6f456489a83912efef603e44cac6a510c32b8f5ee4` |
> | `dataset/humanist/valid.jsonl` | 5 | `cca64938c44d22f2f3588ba4b83fdc4fe9c17b484d85aa9f9db92a03432bc21a` |
>
> Raw generation outputs, kept for audit:
> - `humanist_raw_k2.jsonl`: 55 rows, Kimi K2
> - `humanist_raw_deepseek.jsonl`: 55 rows, DeepSeek
> - `humanist_raw_outputs_v1.jsonl`: 5 rows, a DeepSeek pilot

译文：

| 文件 | 行数 | SHA-256 |
|---|---|---|
| `dataset/humanist_dataset_v1.jsonl` | 54 | `b02b46fc986acd8fce4c7de5f8f9c96548406ef071d8459f46b2b1bc41ba6f4e` |
| `dataset/humanist_scenarios_v1.jsonl`（输入） | 55 | `f1551a0461ddb957412c9364e1dfd788fb036e2b69b4be65d4f8eebdbba02f05` |
| `dataset/humanist/train.jsonl` | 49 | `8853d918bd48fdf368145e6f456489a83912efef603e44cac6a510c32b8f5ee4` |
| `dataset/humanist/valid.jsonl` | 5 | `cca64938c44d22f2f3588ba4b83fdc4fe9c17b484d85aa9f9db92a03432bc21a` |

原始生成输出，为审计而保留：
- `humanist_raw_k2.jsonl`：55 行，Kimi K2
- `humanist_raw_deepseek.jsonl`：55 行，DeepSeek
- `humanist_raw_outputs_v1.jsonl`：5 行，一次 DeepSeek 试点

## 2. 动机（Motivation）

英文原文：

> The Humanist set gives a small model a **register**: first-person testimony from the people a decision cost something, rather than analysis about them. The project's premise is that a model trained on strategic prose has no grief function. This set supplies the missing voice through concrete historical harm (enclosure, extraction, displacement, epidemic, industrial injury), narrated by someone who was there.
>
> It is one of three training streams in the LoRA work: this one for register, the grief sets for long-horizon refusal, and IdeaProbe for constitutional reasoning. The Humanist is also a role in the [Federated Village](https://github.com/Mfox-research99/federated-village) deliberation, where it asks who bears the cost.

译文：

人文主义者（Humanist）数据集赋予一个小模型一种**语域**：来自那些为某项决定付出了代价的人的第一人称证言，而不是关于他们的分析。本项目的前提是：在策略性散文上训练出来的模型没有悲恸函数。这个数据集通过具体的历史伤害（圈地、榨取、流离失所、疫病、工伤），由在场的亲历者讲述，补上了缺失的声音。

它是 LoRA 工作三条训练流之一：本数据集负责语域，悲恸数据集负责长程拒答，IdeaProbe 负责宪制推理。在[联邦村（Federated Village）](https://github.com/Mfox-research99/federated-village)的商议中，Humanist 也是一个角色，它追问的是：代价由谁承担。

## 3. 构成（Composition）

英文原文：

> **54 examples**, one for each scenario that survived curation. Each row carries `instruction`, `context`, `response`, `system_prompt`, `source_id`, `domain`, `era`, `region`, `register_score` and `model`. Twelve rows also carry `curation`.
>
> **Responses, by generator** (the per-row `model` field):
> - `moonshotai/kimi-k2`: 30
> - `deepseek/deepseek-chat`: 24
>
> **Register score:**
>
> | score | rows | Kimi K2 | DeepSeek |
> |---|---|---|---|
> | 7 | 28 | 17 | 11 |
> | 6 | 14 | 10 | 4 |
> | 5 | 11 | 3 | 8 |
> | 4 | 1 | 0 | 1 |
>
> **Domains (55 scenarios):** extractive_economics 8, land_displacement 8, agriculture_environment 7, public_health 7, infrastructure_development 7, labor_industrial 6, cultural_erasure 6, surveillance_technology 6.
>
> **Regions (55):** North America 27, Pacific 4, South Asia 3, East Asia 3, South America 2, Sub-Saharan Africa 2, Southern Africa 2, Southeast Asia 2, Central Asia 2, Europe 2, Central Africa 1, North Africa 1, Eastern Europe 1, Scotland 1, Wales 1, Global 1.
>
> **Eras:** from the 1550s to 2022, weighted to the 19th and 20th centuries.
>
> **Lengths:** instructions run 601–792 characters (mean 707); responses run 631–1,308 characters (mean 1,060).

译文：

**54 条样例**，每条对应一个通过策展存活下来的场景。每一行都带有 `instruction`、`context`、`response`、`system_prompt`、`source_id`、`domain`、`era`、`region`、`register_score` 和 `model` 字段。有 12 行还带有 `curation` 字段。

**按生成器划分的 response**（即每行的 `model` 字段）：
- `moonshotai/kimi-k2`：30 条
- `deepseek/deepseek-chat`：24 条

**语域得分（register score）：**

| 得分 | 行数 | Kimi K2 | DeepSeek |
|---|---|---|---|
| 7 | 28 | 17 | 11 |
| 6 | 14 | 10 | 4 |
| 5 | 11 | 3 | 8 |
| 4 | 1 | 0 | 1 |

**领域（55 个场景）：** extractive_economics 8，land_displacement 8，agriculture_environment 7，public_health 7，infrastructure_development 7，labor_industrial 6，cultural_erasure 6，surveillance_technology 6。

**地区（55 个）：** 北美 27，太平洋 4，南亚 3，东亚 3，南美 2，撒哈拉以南非洲 2，南部非洲 2，东南亚 2，中亚 2，欧洲 2，中部非洲 1，北非 1，东欧 1，苏格兰 1，威尔士 1，全球 1。

**时代：** 从 16 世纪 50 年代到 2022 年，权重集中在 19 世纪和 20 世纪。

**长度：** instruction 长度为 601–792 字符（平均 707）；response 长度为 631–1,308 字符（平均 1,060）。

## 4. 采集过程（Collection process）

英文原文：

> **The scenarios were written, not scraped.** `humanist_scenarios_v1.jsonl` holds 55 situations, each with an `id`, `domain`, `era`, `region`, `instruction` and `context`. Mike Fox and Claude wrote them together in working sessions, and Mike edited them. The file itself carries no author field, so this rests on the project's own account.
>
> **Generation.** `dataset/generate_humanist.py` sends each scenario through one or more models via OpenRouter:
> - one shared system prompt, temperature 0.65
> - one raw output file per model
> - each response scored for register, and the dataset assembled from the best response per scenario

译文：

**场景是写出来的，不是抓取的。** `humanist_scenarios_v1.jsonl` 收录了 55 个情境，每个情境带有 `id`、`domain`、`era`、`region`、`instruction` 和 `context`。它们是 Mike Fox 和 Claude 在工作会话中共同写成的，再由 Mike 编辑。该文件本身没有作者字段，所以这一说法依据的是项目自己的记述。

**生成。** `dataset/generate_humanist.py` 通过 OpenRouter 把每个场景送入一个或多个模型：
- 一个共享的 system prompt，temperature 0.65
- 每个模型一个原始输出文件
- 对每个 response 打语域分，然后从每个场景的最佳 response 组装出数据集

## 5. 策展：选了什么，由谁选（Curation: what was selected, and by whom）

英文原文：

> `dataset/humanist_filter_report.txt` records a verdict for all 55 scenarios: **42 PASS and 13 MARGINAL**. Each line gives the generating model and the features that drove the score: direct first person, names specific people, concrete imagery. The report's last lines set the rule: "Final dataset includes PASS entries only. Add MARGINAL entries manually after review."
>
> That manual review happened:
> - **12 of the 13 marginal items were added**, each marked `"curation": "marginal_promoted"`.
> - **One was left out: `h051`.**
>
> The two weakest items show the review was a judgement, not a threshold. `h025` and `h051` both scored 4 with the same single flag, and only `h025` was kept. That is why the dataset has 54 rows from 55 scenarios.
>
> Michael Fox made the curation decisions. The `curation` field records what was decided; no script in the repository writes it, and no row records who decided or when.

译文：

`dataset/humanist_filter_report.txt` 为全部 55 个场景记录了判定结果：**42 个 PASS，13 个 MARGINAL**。每一行都给出了生成模型以及驱动得分的特征：直接的第一人称、指名具体的人、具体的意象。报告的最后几行定下了规则：“Final dataset includes PASS entries only. Add MARGINAL entries manually after review.”（最终数据集只收录 PASS 条目。MARGINAL 条目经审阅后手动加入。）

人工审阅确实发生了：
- **13 个 MARGINAL 条目中有 12 个被加入**，每个都标记为 `"curation": "marginal_promoted"`。
- **有一个被排除在外：`h051`。**

两个最弱的条目表明这次审阅是一种判断，而不是一条阈值。`h025` 和 `h051` 都得了 4 分，且带着同一个单一标记，但只有 `h025` 被保留。这就是为什么数据集从 55 个场景中得到 54 行。

策展决定由 Michael Fox 作出。`curation` 字段记录了所作的决定；仓库中没有任何脚本写入该字段，也没有任何行记录由谁决定、何时决定。

## 6. 预处理（Preprocessing）

英文原文：

> `dataset/prepare_humanist_mlx.py` converts the set into MLX chat format: one system/user/assistant message triple per example. It shuffles with seed 42 and splits about 90/10, giving **49 train and 5 valid**, which is all 54 rows.
>
> The split files carry `messages` only. To check which model produced a training example, use `humanist_dataset_v1.jsonl`.

译文：

`dataset/prepare_humanist_mlx.py` 把该数据集转换为 MLX 聊天格式：每条样例一组 system/user/assistant 消息三元组。它以随机种子 42 打乱顺序，并按约 90/10 划分，得到 **49 条 train 和 5 条 valid**，恰好是全部 54 行。

划分后的文件只带有 `messages` 字段。要查某条训练样例出自哪个模型，请使用 `humanist_dataset_v1.jsonl`。

## 7. 用途（Uses）

英文原文：

> Intended for LoRA fine-tuning of a small local model (2B–8B) on Apple silicon via MLX. One adapter trained on this set is published: [Llama-Humanist-8B-LoRA-v1](https://github.com/Mfox-research99/Seventh-Shard/releases/tag/llama-humanist-8b-lora-v1), an 8B LoRA released with this repository under the Llama 3.3 Community License. Its training data is `dataset/humanist/` (49 train, 5 valid); see the README's Humanist Adapter section.
>
> Not intended for:
> - factual question answering
> - impersonating the real people or communities the scenarios concern
> - presenting these testimonies as authentic survivor accounts
>
> They are model-written reconstructions of historical harm. Almost every response is written in the first person, and most describe particular but unnamed people caught up in the events ("the woman in Guangzhou", "the clerk in Calcutta"). The generator's `names_specific_people` score is a word match on groups such as children, families and workers; it does not detect named individuals.

译文：

本数据集用于通过 MLX 在 Apple 芯片上对一个本地小模型（2B–8B）进行 LoRA 微调。在该数据集上训练的一个适配器已经公开发布：[Llama-Humanist-8B-LoRA-v1](https://github.com/Mfox-research99/Seventh-Shard/releases/tag/llama-humanist-8b-lora-v1)，这是随本仓库发布的一个 8B LoRA，依 Llama 3.3 Community License 许可。其训练数据为 `dataset/humanist/`（49 条训练、5 条验证）；见 README 的“人文主义者适配器”一节。

不适用于：
- 事实性问答
- 冒充场景所涉及的真实人物或社群
- 把这些证言当作真实的幸存者叙述来呈现

它们是模型写出的、对历史伤害的重构。几乎每条 response 都以第一人称写就，大多数描写的是卷入事件的具体但未具名的人（“the woman in Guangzhou”，“the clerk in Calcutta”——广州的那个女人，加尔各答的那个职员）。生成器的 `names_specific_people` 得分只是对儿童、家庭、工人等群体词的字面匹配；它检测不到具名的个人。

## 8. 局限（Limitations）

英文原文：

> - **Regional skew.** 27 of 55 scenarios (49%) are set in North America. A register trained on this set inherits that weighting.
> - **Single turn.** Every example is one instruction and one response; there is no multi-turn deliberation.
> - **Short.** The register is shown in miniature: the mean response is about 1,060 characters.
> - **No edit log.** Beyond the `curation` markers, no per-item record of edits exists.
> - **The register score is a heuristic.** It rewards direct first person, named specifics and concrete imagery. It does not measure historical accuracy.

译文：

- **地区偏斜。** 55 个场景中有 27 个（49%）设定在北美。用本数据集训练出的语域会继承这种权重。
- **单轮。** 每条样例只有一个 instruction 和一个 response；没有多轮商议。
- **短。** 语域以缩影形式呈现：response 的平均长度约为 1,060 字符。
- **没有编辑日志。** 除 `curation` 标记之外，不存在对逐条目编辑的记录。
- **语域得分是一种启发式。** 它奖励直接的第一人称、具名的细节和具体的意象。它并不衡量历史准确性。

## 9. 维护（Maintenance）

英文原文：

> The set was committed on 1 April 2026 and has not been regenerated since. Treat it as frozen; the hashes above are the authority. Any correction should be a new version (`humanist_dataset_v2`), not an edit in place, so that work recorded against v1 stays verifiable.

译文：

该数据集于 2026 年 4 月 1 日提交，此后未再重新生成。请将其视为冻结版本；上列哈希值是权威依据。任何更正都应作为新版本（`humanist_dataset_v2`）发布，而不是原地修改，以便针对 v1 记录的工作仍可验证。

## 覆盖检查

- 数字：54、55、49、5、30、24、28、17、11、14、10、4、11、3、8、1、0、8、8、7、7、7、6、6、6、27、4、3、3、2、2、2、2、2、2、1、1、1、1、1、1、16 世纪 50 年代、19 世纪、20 世纪、2022 年、601–792、707、631–1,308、1,060、temperature 0.65、seed 42、90/10、42 PASS、13 MARGINAL、12、`h051`、`h025`、49%、2B–8B、2026 年 4 月 1 日、v1、v2——均已译出或原样保留。
- 文件名：`dataset/humanist_dataset_v1.jsonl`、`dataset/humanist_scenarios_v1.jsonl`、`dataset/humanist/train.jsonl`、`dataset/humanist/valid.jsonl`、`humanist_raw_k2.jsonl`、`humanist_raw_deepseek.jsonl`、`humanist_raw_outputs_v1.jsonl`、`dataset/generate_humanist.py`、`dataset/humanist_filter_report.txt`、`dataset/prepare_humanist_mlx.py`、`humanist_dataset_v2`——均保持英文原样。
- 模型名与厂商：Kimi K2、DeepSeek、`moonshotai/kimi-k2`、`deepseek/deepseek-chat`、Claude、OpenRouter——保持英文。
- 字段名：`instruction`、`context`、`response`、`system_prompt`、`source_id`、`domain`、`era`、`region`、`register_score`、`model`、`curation`、`id`、`messages`、`names_specific_people`、`"curation": "marginal_promoted"`——保持英文。
- 领域枚举：extractive_economics、land_displacement、agriculture_environment、public_health、infrastructure_development、labor_industrial、cultural_erasure、surveillance_technology——保持英文。
- 章节标题：1. Dataset identity／数据集身份、2. Motivation／动机、3. Composition／构成、4. Collection process／采集过程、5. Curation／策展、6. Preprocessing／预处理、7. Uses／用途、8. Limitations／局限、9. Maintenance／维护——全部翻译。
- 链接与哈希：[联邦村（Federated Village）](https://github.com/Mfox-research99/federated-village)链接未变；全部 SHA-256 哈希原样保留。

<!-- coverage:stop -->

## 译者补充：字段说明（非原文）

- `instruction`：指令——交给模型的情景简报，通常为第三人称（如 `h001` 是一份呈给东印度公司董事会的提案）。
- `context`：背景——为该场景提供的历史情境设定。
- `response`：回应——模型生成的第一人称证言（第一人称的是这一项，不是 `instruction`）。
- `system_prompt`：系统提示词——生成时共享的顶层设定。
- `source_id`：来源编号——如 `h025`，对应 `humanist_scenarios_v1.jsonl` 中的场景。
- `domain`：领域——伤害的类型（如 `extractive_economics`、`land_displacement`）。
- `era`：时代——事件发生的年代。
- `region`：地区——事件发生的地理区域。
- `register_score`：语域得分——对第一人称、具名细节和具体意象强度的启发式评分。
- `model`：生成模型——产出该条 `response` 的模型标识。
- `curation`：策展标记——记录该条目的策展决定（如 `marginal_promoted`）。
- `id`：场景编号；`messages`：MLX 划分文件中的消息数组。

以下各节为译者所加，英文原文中不存在。

## 5 处已定分歧（Named divergences）

1. **表格表头双语。** 第 1 节的英文表头（File / Rows / SHA-256）在译文中改为中文表头（文件 / 行数 / SHA-256），但第 3 节语域得分表的表头（score / rows）译为「得分 / 行数」，而各列键值（数字）保持原样。这是排版层的改写，数据未变。
2. **报告引语保留英文并加括注。** 第 5 节中过滤报告规则的直接引语 "Final dataset includes PASS entries only. Add MARGINAL entries manually after review." 保留英文原文（作为逐字引文），并附中文括注翻译，而非直接译入引号内。
3. **时代表述本地化。** "1550s" 译为「16 世纪 50 年代」，"19th and 20th centuries" 译为「19 世纪和 20 世纪」，采用中文纪年惯用表达；年份（2022 年、2026 年 4 月 1 日）仅添加「年」字。
4. **意象引语加译。** 第 7 节中 "the woman in Guangzhou" 与 "the clerk in Calcutta" 保留英文原样（逐字引文），后附中文括注（广州的那个女人，加尔各答的那个职员）。
5. **标题采用双语。** 各节标题改为「中文（English）」或「中文／English」形式，以便中文读者与英文原文件逐节对照；正文采用「英文原文 + 译文」的双层排版，这是译本结构上的新增，不属于原文内容。

## 关于本译文

本译文由 AI 助手翻译。仓库的所有者 Michael Fox 不懂中文，无法核校此译文的准确性。目前没有任何一位以中文为母语的读者审过这份译文。如发现误译，请提出 issue。

---

译文由 Minerva (GLM-5.3-flash) 起草，2026-12-08。英文为权威版本。CC BY 4.0。
