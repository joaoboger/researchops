# think-first-vault

**An Obsidian vault for research with AI agents, where the AI does the bookkeeping and you keep the thinking.**

For PhD and MSc students, researchers and professionals who juggle several projects: one place for ideas, falsifiable claims, experiments, decisions, reading and lessons learned, with instructions that Claude, ChatGPT (Codex) and Gemini agents all follow.

## Why
AI can make what you hand in better while making you worse at doing it and judging it. Miles Cranmer's talk [How to Avoid AI Brain Rot](https://www.youtube.com/watch?v=uXC7OuCas2Q) argues for using AI to extend your abilities rather than replace your thinking: keep the struggle when you learn, delegate only what you can check, and be able to explain and defend anything you rely on.

This vault turns that into structure instead of willpower:

| You keep | The AI does |
|---|---|
| The question, and the claim that could prove you wrong | Notes, IDs, links, board cards |
| Judging evidence: a claim's status changes only when you say so | Experiment bookkeeping, drafting the evidence line |
| "In my own words": what a result means and how it could be wrong | Code under tests, a plot before every claimed result |
| Choosing 3 papers of 5 each week | Searching new papers, writing the digest |
| Answering the theory self-test before opening the answers | Writing the recap and the questions |
| Decisions and next week's top 3 | Drafting the weekly review from your git history |
| Trying first when you learn | Quizzing you with hints, not answers |

More in [`90-System/think-first.md`](90-System/think-first.md), with the studies behind it.

## The loop
```mermaid
flowchart LR
  I[Idea] --> C[Claim<br/>falsifiable]
  C --> E[Experiment<br/>planned]
  E --> R[Run<br/>commit + machine]
  R --> O[Results<br/>plot first]
  O --> W[In my own words]
  W --> U[Claim update<br/>you decide]
  U --> D[Decision]
  U --> L[Lesson<br/>rule for next time]
  L -. read before work .-> E
```
A worked example, `10-Projects/pendulum/`, goes through every step (idea → refuted claim → decision → lesson).

## What's inside
- **Core:** projects with Kanban boards; ideas, claims (`CLM-…`), experiments (`EXP-…`), decisions (`DEC-…`), papers; daily and weekly journal; a Home dashboard (Obsidian Bases + Tasks) with running experiments, claims without evidence, overdue cards.
- **Lessons:** one note per mistake or piece of feedback, with a one-line rule your agents read before any work, `open` until a test or check enforces it.
- **Checks:** `vault_lint.py` reports broken promises of the loop (one-way links, experiments closed without your own words or a commit, claims moved without evidence, open `[NEEDS CLARIFICATION]` markers); `results_lint.py` checks the theorem dictionary.
- **Literature:** Zotero → ZotLit notes named by citekey; a results dictionary of theorems with their hypotheses, verified only after two independent readings (with a lint script).
- **Routines:** prompts for a weekly review draft, a weekly literature watch (5 candidates, you pick 3, plus a canon re-read and a theory self-test) and a career watch (new openings and deadlines). Run them from Claude's scheduled tasks or from cron with any agent CLI.
- **Admin:** grant and trip notes, a career tracker with calendar and board views, and self-study pages per book.

## Works with
| Agent | Reads |
|---|---|
| Codex CLI / ChatGPT agents, Cursor, others following the AGENTS.md convention | `AGENTS.md` |
| Claude Code, Claude desktop | `CLAUDE.md` → imports `AGENTS.md` |
| Gemini CLI | `GEMINI.md` → imports `AGENTS.md` |

One instruction file, so every agent works by the same rules.

## Quick start
1. **Use this template → Private repository.** Your vault holds unpublished work; keep it private.
2. Open the folder in Obsidian and install the community plugins Templater, Kanban and Tasks (ZotLit, Excalidraw and Obsidian Git optional). Settings are preconfigured.
3. Read `Home.md`, walk through the pendulum example, then create your first project with "Templater: Create new note from template".
4. Open your AI agent in the folder: "Read AGENTS.md and help me set up my first project."

Full guide: [`90-System/setup.md`](90-System/setup.md).

## Contributing
Issues and pull requests are welcome, especially routines and templates that keep the thinking with the human. Keep changes field-agnostic and free of personal data.

## License
MIT. See [LICENSE](LICENSE).
