# ResearchOps

[![checks](https://github.com/joaoboger/researchops/actions/workflows/checks.yml/badge.svg)](https://github.com/joaoboger/researchops/actions/workflows/checks.yml)

**The operations layer for research and development with AI agents: claims, experiments, evidence and lessons in one loop. Agents automate the bookkeeping; you keep the judgment.**

![The research loop as an iterated map: judgment J (you) chooses the question, states what refutes the claim, interprets and decides; agents A search, plan, run and record, constrained by lessons L.](90-System/figures/think-first-loop.svg)

An open-source Obsidian vault for people who run research or development across several projects. It structures the loop from question to claim, experiment, evidence and decision, and keeps a record of what went wrong. AI agents (Claude, Codex, Gemini) handle the bookkeeping under one shared rulebook, `AGENTS.md`. Judgment stays with you: what to test, what counts as evidence, what to conclude.

**In use.** This template is extracted from the vault I have used every day since October 2026 across 7 research projects: 136 experiments, 56 claims and 62 lessons, 22 of them now enforced by tests or checks. Built by João Böger, PhD researcher at DTU working on machine learning for dynamical systems ([Google Scholar](https://scholar.google.com/citations?user=Y4KcyjUAAAAJ&hl=en), [LinkedIn](https://www.linkedin.com/in/joaoboger/)).

## Why
AI can improve the work you hand in while weakening your ability to do it and to judge it. Miles Cranmer's talk [How to Avoid AI Brain Rot](https://www.youtube.com/watch?v=uXC7OuCas2Q) is a good source of ideas and guidelines for using AI to extend your thinking rather than replace it. 

This vault aims to build that philosophy into the structure of the notes. Routine work is delegated to agents. Claims, interpretation and decisions are not: they have fields that only you fill, and a lint reports when they are left empty.

## A typical week
- **Reading.** A weekly digest lists 5 new papers in your areas; you choose 3. A theory recap asks 3 questions, with answers folded until you have tried.
- **A new idea.** You ask the agent to turn it into a claim. It drafts one, asks what result would refute it, and does not fill in thresholds or baselines you have not stated.
- **Planning.** The agent creates the experiment note, its ID, a board card and the links to the claim. Open points are marked `[NEEDS CLARIFICATION]` and put to you one at a time.
- **Results.** The agent records commit and machine and shows the figure before any number. You write "In my own words": what the result means and how it could be wrong.
- **A bug.** The fix starts from a failing test. The mistake becomes a lesson, a one-line rule agents read before related work.
- **Review.** The agent drafts the weekly review from git and note changes; a lint lists loose ends. You set the next week's priorities.

![An experiment and the claim it tests, side by side in Obsidian: the claim states what would refute it, the experiment records results and the owner's own interpretation, and the evidence log links them.](90-System/figures/obsidian-pendulum.png)
*The worked example in Obsidian: an experiment (left) and the claim it refuted (right).*

## Contents
| Component | Purpose |
|---|---|
| Projects | Index note and Kanban board per project |
| Claims, experiments, decisions | `CLM`/`EXP`/`DEC` notes with sequential IDs, linked both ways; each experiment records its commit and run |
| Home dashboard | Running experiments, claims without evidence, overdue tasks |
| Lessons | Past mistakes as rules; `open` until a test or check enforces them |
| Literature | Zotero → one note per paper, named by citekey |
| Results dictionary | Theorems with their hypotheses; verified only after two independent readings |
| Routines | Weekly review, literature watch, career watch, as plain prompt files you schedule |
| Checks | `vault_lint.py` (loop integrity), `results_lint.py` (results dictionary) |
| Admin | Grants, conference trips, career tracker, self-study by book |
| Example | `10-Projects/pendulum/`: idea → claim → experiment → refutation → decision → lesson |

## Getting started
1. Create a private copy: **Use this template → Private repository**, or
   ```bash
   gh repo create my-vault --template joaoboger/researchops --private --clone
   ```
2. Open the folder in Obsidian and install the community plugins Templater, Kanban and Tasks.
3. Open an agent in the folder (Claude Code, Codex CLI, Gemini CLI, Cursor) and give it:
   ```text
   Read AGENTS.md and 90-System/how-i-work.md. Then ask me, one question at a time,
   about my field, my projects and how I work. From my answers:
   1. replace the reference examples in AGENTS.md with ones from my field,
   2. create a project note and a board for each project,
   3. draft my current open question as a claim, marking what I left unspecified.
   Do not decide for me; show each change.
   ```

Details in [`90-System/setup.md`](90-System/setup.md).

## Adapting it
The vault is a starting point. Notes are Markdown with YAML properties, and the rules live in one file, so changes are small and can be made by hand or by asking an agent:
- "Remove the grants module and its links."
- "Add a note type for interviews, with a template and a Base view."
- "Run the weekly review on Thursdays and include teaching."
- "Add a rule: plots use SI units."

Contributions are welcome: routines, templates and checks that keep judgment with the researcher. Keep them field-agnostic and free of personal data.

## Agent compatibility
| Agent | Reads |
|---|---|
| Codex CLI / ChatGPT agents, Cursor, others using the AGENTS.md convention | `AGENTS.md` |
| Claude Code, Claude desktop | `CLAUDE.md` → imports `AGENTS.md` |
| Gemini CLI | `GEMINI.md` → imports `AGENTS.md` |

Background and the studies behind the approach: [`90-System/think-first.md`](90-System/think-first.md).

## Credits
- Miles Cranmer, [How to Avoid AI Brain Rot](https://www.youtube.com/watch?v=uXC7OuCas2Q): the idea of using AI to extend your thinking, not replace it.
- Waldemar Neto, [Dev Lab](https://www.youtube.com/@WaldemarNetoDevLab): practices for AI-assisted development that keep the code and the agents' context small and manageable.

## License
MIT. See [LICENSE](LICENSE).
