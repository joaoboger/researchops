---
type: system
title: How I work (research loop)
---
# How I work

For the click-by-click version with a worked example, see [[using-the-vault]]. For why the steps split between you and the AI as they do, see [[think-first]].

One loop for every project. The vault holds the why and the index; the code repo holds the code, numbers and detailed findings; the tracker (W&B, MLflow, JSON files) holds the runs; the paper repo holds the prose.

## The loop
| # | Step | Where | Template / tool | You | The AI can… |
|---|---|---|---|---|---|
| 0 | **Idea**: anything worth trying | `00-Inbox/` or `10-Projects/<slug>/ideas/` | `idea` (raw → developing → promoted/dropped) | jot it | turn a chat or email into an idea note |
| 1 | **Claim**: one falsifiable sentence + what would refute it | `claims/CLM-<slug>-NNN` | `claim` (status hypothesis) | write the sentence and the refutation test; answer the clarify questions | mark gaps `[NEEDS CLARIFICATION: …]` and ask you (≤ 5 questions), never fill them |
| 2 | **Plan the experiment**: question, setup, acceptance check | `experiments/EXP-<slug>-NNN` + a card in *Planned* | `experiment`; links claim ↔ experiment both ways | choose metric, baseline, threshold | create both notes and the card |
| 3 | **Implement** on a branch, small first | the code repo (its own agent rules win) | your coding agent | review the diff until you can explain it | code + tests, from a public example; an independent check for numerics |
| 4 | **Run**: record where and what | your machines; tracker group = EXP id | experiment note: `status: running`, `commit`, `machine`, `job_ids`, `started` | | launch, monitor, fill the fields |
| 5 | **Results**: the repo's report is the source; the note links it | repo report / tracker | experiment note: Results, `status: done`, `finished` | write "In my own words" | show the plot first, then summarise and fill the note |
| 6 | **Update the claim**: only with evidence | claim note | dated line in *Evidence log*, status/confidence, `updated` | decide | draft the line |
| 7 | **Decide** when a result changes direction | repo `decisions/` (code-coupled) or `decisions/DEC-…` | `decision` (ADR; supersede, never edit) | decide | draft the record |
| 8 | **Read** papers that bear on a claim | Zotero → ZotLit → `20-Literature/@citekey` | `Related literature:` line in the claim | read, pick | find, summarise, check a result against your setting |
| 9 | **Write**: figures and numbers flow from code, never typed | paper repo | `paper` note | write the argument | sync, check numbers |
| 10 | **Learn from it**: a bug, a wasted run, feedback | `30-Areas/lessons/LSN-lessons-NNN` | `lesson` (one-line `rule`) | choose the rule | log it, read all rules before work, propose a check |
| 11 | **Weekly review** | `50-Journal/weekly/` | drafted by [[weekly-review-routine|a routine]] | edit, pick the top 3 | draft it |

## Rules of thumb
- **A claim before a run.** "See if it helps" becomes a claim with a metric, a baseline and a threshold.
- **One change per experiment** against a fixed baseline. Combinations get their own experiment after the single changes are measured.
- **Small first, scale last** (subsample, short range), then the full run.
- **Record the commit that ran**, not the one that wrote the report. A dirty tree is recorded as dirty.
- **Never edit history:** abandoned claims and experiments get a status, not deletion; decisions are superseded.
- **Talk to the AI in IDs** ("plan EXP-pendulum-002 for CLM-pendulum-001", "close EXP-pendulum-001 with these results") so notes stay linked.

## Asking the AI
- "New idea for <slug>: …" → idea note.
- "Help me make this a claim, then plan the experiment" → it marks the gaps, asks you up to five clarify questions, then creates claim + experiment + card.
- "Implement EXP-…" in the repo → branch, code, tests.
- "EXP-… finished; here's the report" → fills Results, shows the figure, drafts the claim update; you write "In my own words" and decide.
- "Weekly review" → same as the Monday draft.
- "Lesson: …" → a lesson note, or a recurrence on an existing one, and a proposal to encode it.
- "Quiz me on …" → one question at a time, hints, no answers until you have tried.
