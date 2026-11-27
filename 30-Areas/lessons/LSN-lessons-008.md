---
type: lesson
id: LSN-lessons-008
title: "A theorem marked verified after one reading"
kind: workflow
source: "AI"
projects: []
rule: "A paper result becomes V in the results dictionary only after a second, independent reading of the source agrees; a corrected entry stays P until another reading confirms the fix."
status: encoded
encoded_in: "90-System/lint/results_lint.py"
cost: medium
seen: [2026-01-12]
created: 2026-01-12
updated: 2026-01-12
tags: [lesson, example]
---
# LSN-lessons-008: A theorem marked verified after one reading

## What happened
A result was marked V after the drafting agent re-read its own summary; a second reading found a missing hypothesis.

## Root cause
Re-reading your own paraphrase is not an independent check.

## Prevention
90-System/lint/results_lint.py reports V results with fewer than two readings.

## Recurrences
