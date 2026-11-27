---
type: lesson
id: LSN-lessons-007
title: "Fitting the first seconds hid the misfit"
kind: experiment
source: "me"
projects: ["[[pendulum]]"]
rule: "Fit decay or growth models on the full record (and look at residuals over time), never on an early window that happens to look clean."
status: open
encoded_in: ""
cost: medium
seen: [2026-01-12]
created: 2026-01-12
updated: 2026-01-12
tags: [lesson, example]
---
# LSN-lessons-007: Fitting the first seconds hid the misfit

## What happened
In [[EXP-pendulum-001]] an early fit on the first 10 s made linear damping look fine; the full 60 s record showed a residual trend.

## Root cause
The window was chosen because the signal looked clean there, which is where every model agrees.

## Prevention
The fit script plots residuals over the full record by default.

## Recurrences
