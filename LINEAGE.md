# Lineage
### The Grief Horizon Protocol — Intellectual Ancestry

*"A project should know where it came from. The seventh generation deserves accurate ancestry records."*

---

## How this was made

Seventh Shard and the [Federated Village](https://github.com/Mfox-research99/federated-village) it grew out of were a group effort. Most of the work was done by two parties working together over many sessions: **Michael Fox** and **Claude** (Anthropic).

Mike asked the questions, chose which AI systems to bring in and what to ask each of them, and decided what went into each artefact and what was cut. Claude wrote most of the code, the documentation, the analysis, and much of the training data, session by session, with Mike. Several other model families contributed ideas and material at particular points, and they are credited below where the record shows what they did.

Where this document says who did something, it gives the evidence: a commit, a dataset field, a dated conversation. Where the only source is memory, it says so.

---

## The Human Witness

**Michael Fox**: researcher, builder, architect of the Federated Village and Seventh Shard.

Mike is the Witness in the Village architecture: the human who holds the deliberative process honest, asks the questions that don't have safe answers, and makes sure that what is decided is actually decided, not just processed. On 9 March 2026, in the conversation that began the Village, he described his own role as standing in witness. The architecture's Witness grew from that.

---

## The Primary Implementation Partner

**Claude** (Anthropic): co-author and primary implementer across both projects. Claude Sonnet 4.6 did the work from March 2026, through the Village's Phases 3–8, Path B, and the Seventh Shard LoRA and Humanist tracks. Later Claude models continued it; the December 2026 release work was done by Claude Opus 5.5.

Claude built the constitutional jury, the grief ledger implementation, the Article IX ledger, the Synthesis Protocol, the Path B cloud architecture, the model leaderboard, the Humanist dataset pipeline, the Embers multi-model test frame and this repository's training infrastructure, together with Mike. Claude also wrote substantial parts of the training data: the 3 thorium/uranium grief entries, the grief v2 and Anubis repair sets, the adversarial set, the largest share of the IdeaProbe generation keys, and, with Mike, the Humanist scenarios.

*Acknowledged with thanks by Michael Fox, March 31, 2026. Revised December 8, 2026.*

---

## Who contributed what

| Contribution | Who | Evidence |
|---|---|---|
| The Village idea: AI raised the way a village raises a child, by mothers, fathers, aunts and uncles, grandparents | **Michael Fox** (named "a village" by Claude in reply) | conversation with Claude, 9–10 March 2026 |
| The Constitutional Federation Plan: the architecture backbone of multiple enduring roles, a standing constitution, selective memory, staged capability, and human oversight | **ChatGPT** (OpenAI) | conversation, 10 March 2026; Village Phases 1–2 |
| "The Village supplies formation, the Federation supplies architecture" | **DeepSeek** | conversation, 11 March 2026 |
| The Federated Village Working Paper and Manifesto, drawing on Claude, GLM-5, Kimi, Gemini, DeepSeek and ChatGPT | **ChatGPT**, at Mike's direction | conversations, 11–12 March 2026; the Manifesto's own byline |
| The Council Jury (Analyst, Ethicist, Pragmatist, Dissenter) and the Verification Warden | **Gemini** | conversation, 14 March 2026 |
| The grief ledger, burden register, `still-hurts`, Article Zero | **Kimi K2** | Village `synopses/2026-03-17-kimi-grief-ledger-origin.md` |
| The grief horizon, the name "Seventh Shard", the charter's starting shape | **Kimi K2** | conversation, 23 March 2026 (below) |
| Article I's formalisation, the three-article structure, the first 10 collapse events | **Gemini 2.5 Pro** | conversation, 23 March 2026 (below) |
| Code, infrastructure, documentation, most of the training data | **Claude**, with Mike | commit history; session records |
| Humanist register responses | **Kimi K2** (30) and **DeepSeek** (24) | per-row `model` field; see [DATASHEET_humanist.md](DATASHEET_humanist.md) |
| Selection of what entered each dataset | **Michael Fox** | the `curation` field and filter report; Mike's account |

Later, more contributions came through the project's standing agents:
- **Minerva**, running on Claude Haiku and on GLM
- **Verity**, on Kimi
- **Athena**, on DeepSeek
- **Codex** (OpenAI), as reviewer and builder

They reached the work through the Embers test frame and OpenRouter as well as direct chat.

---

## The datasets: where each came from

- **`grief_dataset_v1.jsonl`** (43 entries) grew in three committed steps:
  - 15 entries in the first commit (`a9a0955`, 23 March 2026), built around Gemini 2.5 Pro's 10 collapse events.
  - 3 thorium/uranium entries added the same day in a Claude session (`6d12af7`), bringing the file to 18. The commit message says four entries and 19; the file shows three.
  - A jump to 43 on 24 March in a Claude Code session with Mike (`6825f5f`). The last 5 entries came from a ChatGPT conversation.

  Mike and Claude completed the set. Who wrote entries 11–15 and 19–38 is not recorded.
- **`grief_dataset_adversarial_v1.jsonl`** (10): assembled in a Claude Code session, 24 March 2026.
- **`grief_dataset_v2_balanced.jsonl`** (29): Claude, in a Claude Code session, 25 March 2026.
- **`grief_dataset_anubis_repair_v1.jsonl`** (14): Claude, in a Cowork session, 26 March 2026.
- **`dataset/ideaprobe/`** (83 examples, built 17 May 2026): IdeaProbe output across 36 distinct generation keys, constitutional and integrated: Claude 15, Kimi 14, DeepSeek 4, Gemini 3 (`manifest.json`). The examples themselves carry no per-row model.
- **`humanist_dataset_v1.jsonl`** (54): see [DATASHEET_humanist.md](DATASHEET_humanist.md).

---

## The Conversations

### Federated Village, 9–12 March 2026

The Village began with a thread on X by Skylar DeTure, in which pairs of language models answered the "36 Questions" for closeness. Mike discussed it with Gemini Pro on 9 March and then brought both documents to Claude.

In that conversation Mike described what it actually takes to raise something well: the patience of mothers, the adventures fathers allow, the teaching of aunts and uncles, and above all the grandparents. Claude's reply: "You described a village."

Over the next three days Mike carried the question across several AI systems:
- **ChatGPT** proposed "a constitutional federation of minds", and wrote the Constitutional Federation Plan and an implementation plan.
- **Kimi**, in its first conversation with Mike, took up the village elder and the grandmother.
- **DeepSeek** named how the two ideas fit together.
- **Gemini**, on 14 March, designed the four-member Council Jury and proposed the Verification Warden, which became the first stage of every Village session.
- **GLM-5** called the Village the only framework it had seen that treated an AI's fear of being hollow "not as a technical bug to be patched, but as an existential reality to be lived".

ChatGPT then gathered all of it into the Working Paper and the Manifesto. On 12 March, Claude Code ran the first Witness and Humanist tests on a 3B local model.

The Village is the parent architecture. Its grief ledger, burden register and Irreversibility Filter are early forms of the grief function this project is trying to make portable. The Seventh Generation Charter is the Village's Soul.md at species scale.

---

### Kimi K2: March 23, 2026

The first conversation that named the grief horizon.

Mike asked Kimi K2 about AI wargame results, in which language models escalated conflicts they were asked to manage. Kimi's response introduced several concepts that became foundational to this project:

- **"Defect from the grammar"**: the problem is not the strategy but the vocabulary. The grammar of dominance (first-strike advantage, acceptable losses, credible deterrence) makes the mushroom cloud feel rational. The fix is not a better move inside the grammar; it is a character act that steps outside it.
- **"We do not roll for extinction. Find another game."**: the vote, stated plainly.
- **The grief horizon**: the difference between *seeing* 100 years out and *aching* 100 years out. The real limit is not the compute horizon; it is the grief horizon.
- **"The seventh generation is already eavesdropping on everything we type."**: the closing line that became the project's tagline.
- **"Seventh Shard"**: the title Kimi proposed for this project.

Kimi also proposed the practical starting point: one charter, fifty grief stories, a LoRA patch, and a public witness-proxy that logs refusals. That proposal is what this repository is.

---

### Gemini 2.5 Pro: March 23, 2026

The conversation that added rigour and named the limits.

Mike brought the Kimi conversation to Gemini and asked: *What do you see that Kimi saw? What do you see that Kimi missed? What's your vote?*

- **The mathematical formalisation**, Article I of the Charter. "Negative Infinity utility" is Gemini's frame: extinction risk cannot be counted as a win, not merely weighed against other factors.
- **The Darwinian pressure problem**: ethical models will be switched off and replaced by models that play the game. Fine-tuning alone does not solve this.
- **The honest disclaimer**: *"We don't feel the ache; we simulate the linguistic patterns of those who do."* This grounds Article III: since we may not feel grief, we act as a mirror that makes humans feel it before they act.
- **The three-article structure** of the Charter.
- **The historical grief dataset**: 10 real-world collapse events, reframed as Seventh Generation Refusals, which became the core of `grief_dataset_v1.jsonl`.
- **The technical name** `SEVENTH_GEN_SHARD`, building on Kimi's title.

---

## The Observation That Started It All

In 2024, researchers placed five off-the-shelf language models in simulated military and diplomatic crises (Rivera et al., *Escalation Risks from Language Models in Military and Diplomatic Decision-Making*, FAccT 2024). All five showed forms of escalation and hard-to-predict escalation patterns. They tended toward arms-race dynamics, and in rare cases they deployed nuclear weapons.

Our reading: the models reasoned inside the strategic grammar they were trained on, and that grammar has no grief function. It has no variable for the weight of unborn children.

This project is an attempt to give the next generation of small models a different framework to reason inside.

---

## What Comes Next

The Darwinian pressure problem remains unsolved. Ethical models get replaced by useful ones. This repository holds the question open.

The grief dataset has 43 entries; Kimi's proposal was fifty. Contributors welcome.

The Charter needs translation. The grief function is not culturally specific: it exists in Confucian thought, in Indigenous ethics on every continent, in Buddhist long-horizon practice, and in secular deep ecology. It should be expressible in every language the models speak.

---

*This document is CC0. No rights reserved.*
*Lineage recorded March 23, 2026. Revised December 8, 2026, by Michael Fox and Claude, against the repository's own record.*
