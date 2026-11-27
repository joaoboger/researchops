---
type: routine
title: Weekly review draft
---
# Weekly review draft

Draft the weekly review note for the week that just ended (Monday to Sunday before today), so the owner can edit it during their Monday review. You WRITE one new note; everything else is read-only.

## Paths
- Vault: this folder. Read `AGENTS.md` first (note types, YAML rules, Kanban and Tasks rules).
- Template: `90-System/templates/weekly.md` (Templater code inside `<%* … -%>`; reproduce its output structure, not the code).
- Output: `50-Journal/weekly/GGGG-WWW.md`, the ISO week of LAST week (run on Mon 2026-01-12 → `2026-W02.md`). If that file exists, don't touch it; report that and stop.
- Repos (read-only): the vault itself and the `clone` path of every project note with `status: active` in `10-Projects/*/<slug>.md`. Skip a clone that does not exist and say so.

## Gather (last week only)
1. Per repo: `git log --all --since=<Mon> --until=<Mon+7d> --format='%h %ad %an %s' --date=short` and `git status -sb` (unpushed commits, uncommitted work). You may `git fetch -q`; never pull, merge, commit, push, checkout or clean.
2. Vault: `git log` over the same window with `--name-only`; read changed notes in `10-Projects/*/{experiments,claims,papers}/` and each `board.md` (cards with ✅ dates in the window, cards In progress, 📅 dates in the next 14 days or overdue); `20-Literature/` notes created or whose `status` changed; new lessons.
3. Papers: `type: paper` notes; flag any deadline within 60 days.

## Write the note
Front matter exactly as the template produces (`type: weekly`, `week`, `date` = today, `tags: [weekly]`), heading `# Week GGGG-WWW`, then one line: `> Draft by the AI on <today>; edit freely, then tick the checklist.` Then the template's sections in order, keeping every ```tasks / ```base block verbatim:
- **Review checklist**: the template's checklist, unticked.
- **What moved**: short bullets grouped by project, naming the repo and short commit hashes and linking notes (`[[EXP-…]]`, `[[CLM-…]]`). Facts only.
- **Claims changed**: one bullet per claim whose `updated` falls in the window (status, confidence, evidence).
- **Blocked**: bullets prefixed `(suggested)`: unpushed commits, uncommitted work, overdue 📅 cards, experiments `running` with no change for 7+ days.
- **Next week's top 3**: leave the three lines empty, and under them a comment `<!-- candidates: … -->` listing in-progress cards, nearest 📅 dates and deadlines. Choosing is the owner's job.
Keep it under ~60 lines of prose. Valid YAML. No secrets. Create or edit no other note, delete nothing, don't commit.

## Finish
Reply with the path of the note and three lines: what moved most, what looks blocked, and anything you could not read.
