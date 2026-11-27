---
type: system
title: Setup
---
# Setup

About 20 minutes. You need [Obsidian](https://obsidian.md) (free) and, for the AI part, any coding agent that reads files: [Claude Code](https://docs.claude.com/en/docs/claude-code), [Codex CLI](https://github.com/openai/codex), [Gemini CLI](https://github.com/google-gemini/gemini-cli), or an editor agent such as Cursor.

## 1. Get your copy, and keep it private
On GitHub, **Use this template → Create a new repository → Private**. Your vault will hold unpublished ideas, results and career plans: never push it to a public repo or a public fork. Then clone it, or download the ZIP if you don't want git.

## 2. Open it in Obsidian
Open folder as vault → trust the author → Settings → Community plugins → turn on, then **Browse** and install + enable:

| Plugin | Needed for |
|---|---|
| Templater | creating notes with IDs and links (required) |
| Kanban | project boards and reading boards |
| Tasks | 📅 due dates, overdue list on Home |
| ZotLit | literature notes from Zotero (optional) |
| Excalidraw | sketches (optional) |
| Obsidian Git | automatic commits and sync (optional; see 5) |

The settings for Templater (templates folder `90-System/templates`, scripts folder `90-System/scripts`, folder templates for the journal), ZotLit and Excalidraw are already in `.obsidian/plugins/*/data.json` and apply when you install. Bases (the tables on Home) is a core plugin; it needs Obsidian 1.9 or newer.

## 3. Make it yours
1. Open `Home.md`. Then open the example project [[pendulum]] and follow [[using-the-vault]] once.
2. ⌘P / Ctrl+P → "Templater: Create new note from template" → `project` → your first project.
3. Edit `AGENTS.md`: the **Reference examples** list (public code your agent should start from) and anything about how you want to be worked with.
4. Fill [[machines]], and the `MACHINES` list at the top of `90-System/templates/experiment.md`.
5. Optional modules: fill **My areas and sources** in [[literature-watch]] and replace the example rows of [[canon]] and [[theory]]; fill [[profile]] for the career watch; copy `30-Areas/study/example-book/` per book.
6. When you are ready: set the example's notes to `status: done` / `retired`, or delete `10-Projects/pendulum/` and the example lessons.

## 4. Connect your AI agent
Open your agent in the vault folder. All instructions are in `AGENTS.md`; `CLAUDE.md` and `GEMINI.md` import it, and Codex reads it directly. Try: "Read AGENTS.md, then tell me what the pendulum project found and what I should do next."

So that agents follow your lessons in your code repos too, add one line to your global instructions file (`~/.claude/CLAUDE.md`, `~/.codex/AGENTS.md` or `~/.gemini/GEMINI.md`):
```
Before project work, read the rules of past mistakes: grep -H '^rule:' <path-to-vault>/30-Areas/lessons/LSN-*.md
```

Schedule the routines (weekly review, literature watch, career watch) as described in [[90-System/routines/README|Routines]].

## 5. Sync (optional)
Obsidian Git can commit and push every few minutes (Settings → Obsidian Git → auto commit-and-sync interval). Only turn it on once the remote is private. Literature: install Zotero with the Better BibTeX plugin, then point ZotLit at it; citekeys become note names (`20-Literature/@citekey.md`).

## Privacy checklist
- Your vault repo is private; this template contains nothing personal.
- No passwords, tokens, ID numbers, booking numbers or card details in notes (templates remind you).
- AI tools send what they read to their provider. Keep notes you would not share with that provider outside the vault, or tell the agent which folders to skip.
