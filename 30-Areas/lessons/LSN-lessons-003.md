---
type: lesson
id: LSN-lessons-003
title: "np.interp held end values outside the data"
kind: code
source: "me"
projects: []
rule: "When comparing two curves on a common grid with np.interp, restrict the grid to the overlap of both x ranges; np.interp holds end values silently outside them."
status: open
encoded_in: ""
cost: medium
seen: [2026-01-12]
created: 2026-01-12
updated: 2026-01-12
tags: [lesson, example]
---
# LSN-lessons-003: np.interp held end values outside the data

## What happened
Two spectra were compared on a common frequency grid wider than one of them; the comparison looked flat at high frequency because np.interp repeated the last value.

## Root cause
np.interp extrapolates by holding the end values, without a warning.

## Prevention
A test that compares on a grid wider than the data and expects an error.

## Recurrences
