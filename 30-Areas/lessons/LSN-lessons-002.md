---
type: lesson
id: LSN-lessons-002
title: "Two agents took the same ID"
kind: workflow
source: "AI"
projects: []
rule: "Take the next ID by listing the folder right before creating the note, and create it no-clobber (set -o noclobber; cat > file); never overwrite an existing ID note."
status: open
encoded_in: ""
cost: medium
seen: [2026-01-12]
created: 2026-01-12
updated: 2026-01-12
tags: [lesson, example]
---
# LSN-lessons-002: Two agents took the same ID

## What happened
Two agent sessions created experiment notes at the same time; both picked the same next number and the second write replaced the first note.

## Root cause
The ID was computed early and the file written with a plain overwrite.

## Prevention
AGENTS.md IDs section. Open until a script creates ID notes atomically.

## Recurrences
