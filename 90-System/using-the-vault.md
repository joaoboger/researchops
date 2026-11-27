---
type: system
title: Using the vault day to day
---
# Using the vault day to day

How to keep track of what you are doing, what you believe, what you decided and why. The running example is [[pendulum]], a made-up project in `10-Projects/pendulum/`: open its notes side by side with this page.

## The things you track, and where they live
| I want to record… | Note type | Lives in | Status lifecycle |
|---|---|---|---|
| "maybe we should try X" | **idea** | `10-Projects/<slug>/ideas/` (or `00-Inbox/`) | raw → developing → promoted (became a claim) / dropped |
| "I think X is true, and here's how I'd know" | **claim** `CLM-<slug>-NNN` | `claims/` | hypothesis → testing → supported / refuted / abandoned; plus confidence |
| "I ran (or will run) Y to test it" | **experiment** `EXP-<slug>-NNN` | `experiments/` | planned → running → done / failed / abandoned |
| "we chose A over B, because…" | **decision** `DEC-<slug>-NNN` | `decisions/` (or the repo's `decisions/` if it is about code) | proposed → accepted → superseded |
| "this went wrong; next time…" | **lesson** `LSN-lessons-NNN` | `30-Areas/lessons/` | open → encoded (a check enforces it) → retired |
| what I'm doing this week | **card** on `board.md` | each project's board | Planned → In progress → Waiting review → Done |

An idea becomes a claim once you can say what result would prove it wrong.

## Where to look
- **Home** (`Home.md`): papers by deadline, cards in progress, overdue 📅 cards, running and planned experiments, open claims, claims without evidence, lessons not encoded yet, recent decisions, reading list.
- **Project note** (e.g. [[pendulum]]): goal, current focus, live tables of its claims and experiments.
- **Board** (`10-Projects/<slug>/board.md`): next actions, Kanban view.
- **A claim note**: the whole story of one hypothesis, with its dated evidence log.

## Creating notes
Always from a template, so IDs, folders and links are right: **⌘P / Ctrl+P → "Templater: Create new note from template"** → pick the type. Never use "Insert template" for these: it would move the open note into the new note's folder (the main templates refuse to run in insert mode). Or ask your AI agent; it follows [[AGENTS]].

## The example, start to finish
1. **An idea.** A recording of a pendulum decays faster than expected. Template *idea* → [[Is linear damping enough]], status `raw`.
2. **A claim.** You write what would prove it wrong: [[CLM-pendulum-001]] says linear damping fits the decay with residuals below 2 % of the initial amplitude. The idea becomes `promoted` and links the claim.
3. **An experiment and cards.** Template *experiment* → pick the claim → [[EXP-pendulum-001]], status `planned`; it adds itself to the claim's `evidence`. On the board, one card per next action: `- [ ] Fit linear and quadratic damping #exp [[EXP-pendulum-001]] 📅 2026-01-12`.
4. **It runs.** Drag the card to *In progress*; in the EXP note set `status: running`, `started`, `commit`, `machine`.
5. **Results.** The AI fills Results from the repo's report and shows the figure. You write **In my own words**. Then you decide the claim: one dated line in its Evidence log, and `status` / `confidence` / `updated` change together. Here the claim was refuted.
6. **A decision.** The refutation changes direction: [[DEC-pendulum-001]] adopts quadratic drag for long recordings. Decisions are never edited; a change of mind supersedes them.
7. **A lesson.** Fitting only the first seconds hid the misfit, so [[LSN-lessons-007]] records the rule "fit decay models on the full record".
8. **Monday.** The weekly review draft appears in `50-Journal/weekly/`. Go through its checklist and write next week's top 3 yourself.

## Rules that keep it trustworthy
- One claim = one falsifiable sentence.
- Write *How to test* before running.
- One change per experiment.
- Evidence first, then status.
- Numbers and details stay in the repo; the vault links them.
- Nothing is deleted; statuses carry the history.
