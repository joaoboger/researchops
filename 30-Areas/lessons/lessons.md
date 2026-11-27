---
type: dashboard
title: Lessons (errors, bugs, feedback)
tags: [lesson]
---
# Lessons

A dictionary of things that went wrong once, so they don't go wrong twice: bugs, failed or wasted runs, infra accidents, and feedback from supervisors, co-authors, reviewers, or you to your AI agent. Each entry is an `LSN-lessons-NNN` note (template *lesson*) with a one-line `rule`. The repo keeps the technical detail (failing test, commit, a repo `LESSONS.md`); the note links it and keeps the rule that carries over to other projects.

## How it runs
1. **Log it when it happens.** After a bug fix, a run that failed or wasted compute for a preventable reason, or feedback that would apply again: ⌘P → "Templater: Create new note from template" → *lesson*, or tell your agent "lesson: …". Fill What happened (with links), Root cause and the `rule`.
2. **Same mistake again?** Don't make a new note. Add the date to `seen`, a line under Recurrences, and update `updated`.
3. **Encode it.** A rule that relies on remembering is `status: open`. Once a test, assert, template guard or script makes the mistake fail loudly, set `status: encoded` and `encoded_in`. Anything in **Recurring** that is still open gets encoded first. A line in AGENTS.md or in an agent's memory helps the agent but keeps the lesson open.
4. **Weekly review:** the weekly checklist asks for this week's lessons and for one open lesson to encode.
5. **The agent reads the rules** before starting project work: `grep -H '^rule:' 30-Areas/lessons/LSN-*.md` (set in [[AGENTS]]). To make agents read them in your code repos too, add the same line, with the vault's path, to your global agent instructions (e.g. `~/.claude/CLAUDE.md`, `~/.codex/AGENTS.md`, `~/.gemini/GEMINI.md`).
6. Never delete: a rule that no longer applies gets `status: retired`.

`kind`: code · experiment · writing (text, figures, notation) · infra (machines, jobs, memory) · workflow (vault, tools, process). `source`: who surfaced it (me, AI, or the person's name). The eight lessons shipped here are examples; keep or retire them.

## Dictionary
![[lessons.base#Dictionary]]

## Recurring
![[lessons.base#Recurring]]

## Not encoded yet
![[lessons.base#Not encoded]]

## Feedback from others
![[lessons.base#Feedback from others]]
