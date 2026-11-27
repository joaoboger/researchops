---
type: lesson
id: LSN-lessons-006
title: "Curves differed only by colour"
kind: writing
source: "a reviewer"
projects: []
rule: "Never let colour be the only difference between curves: give each model its own line style or marker, and keep it across figures."
status: open
encoded_in: ""
cost: medium
seen: [2026-01-12]
created: 2026-01-12
updated: 2026-01-12
tags: [lesson, example]
---
# LSN-lessons-006: Curves differed only by colour

## What happened
A reviewer printed the paper in grayscale and could not tell two models apart.

## Root cause
Default plotting cycles only colours.

## Prevention
A shared style dictionary per model, used by every figure script.

## Recurrences
