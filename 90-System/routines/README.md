---
type: system
title: Routines
---
# Routines

Prompts for recurring jobs, written for any agent that can read and write files in this vault and search the web. Each file is the whole instruction; to change a routine, edit its file.

| Routine | When | Writes | You then |
|---|---|---|---|
| [[weekly-review-routine]] | Monday morning | `50-Journal/weekly/GGGG-WWW.md` (last week) | edit it, tick the checklist, write the top 3 |
| [[literature-watch-routine]] | Monday morning | a digest in `30-Areas/literature-watch/weekly/`, cards on its board | pick 3 papers, answer the self-test |
| [[career-watch-routine]] | Wednesday morning | OPP notes + a digest in `30-Areas/career/watch/` | triage each card: apply or discard |

Every routine drafts and proposes; none decides, deletes, commits, applies or contacts anyone.

## Scheduling them
Run from the vault folder. Pick one:
- **Claude** (desktop app, Code tab): ask "create a scheduled task, Mondays 09:00, in this folder: follow 90-System/routines/weekly-review-routine.md". It runs while the app is open, or on next launch.
- **Claude Code / Codex CLI / Gemini CLI from cron or launchd** (non-interactive mode), e.g. a crontab line:
  ```
  0 9 * * 1  cd ~/think-first-vault && claude -p "Follow 90-System/routines/weekly-review-routine.md"
  ```
  Use `codex exec "…"` or `gemini -p "…"` for the other CLIs. Each needs permission to edit files and search the web without asking; set that in the tool's own config and keep it limited to this folder.
- **By hand:** open your agent in the vault and say "run the weekly review routine".

Chat apps without file access (ChatGPT or Gemini on the web) can't run these. They can still help: upload `AGENTS.md` and the routine as project instructions and paste in the notes it needs.
