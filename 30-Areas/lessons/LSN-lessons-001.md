---
type: lesson
id: LSN-lessons-001
title: "Insert template moved the open note"
kind: workflow
source: "me"
projects: []
rule: "Create notes only with 'Templater: Create new note from template', never 'Insert template'."
status: encoded
encoded_in: "90-System/templates/claim.md (run-mode guard)"
cost: medium
seen: [2026-01-12]
created: 2026-01-12
updated: 2026-01-12
tags: [lesson, example]
---
# LSN-lessons-001: Insert template moved the open note

## What happened
Running a note template with "Insert template" while a board was open moved the board into the new note's folder and renamed it.

## Root cause
Templates that move the note (`tp.file.move`) act on whatever note is open in insert mode.

## Prevention
Templates check `tp.config.run_mode` and refuse insert mode.

## Recurrences
