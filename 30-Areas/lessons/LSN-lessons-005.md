---
type: lesson
id: LSN-lessons-005
title: "Multiprocessing workers lost module globals"
kind: code
source: "me"
projects: []
rule: "Hand data to multiprocessing workers through the Pool initializer or the task arguments, never through module globals set in the parent: macOS (and Python >= 3.14 on Linux) starts workers with spawn."
status: open
encoded_in: ""
cost: medium
seen: [2026-01-12]
created: 2026-01-12
updated: 2026-01-12
tags: [lesson, example]
---
# LSN-lessons-005: Multiprocessing workers lost module globals

## What happened
A parallel scan ran fine on Linux and failed on macOS with empty data in every worker.

## Root cause
Spawned workers re-import the module; globals set at runtime in the parent are not copied.

## Prevention
A test that runs the pool with the spawn start method.

## Recurrences
