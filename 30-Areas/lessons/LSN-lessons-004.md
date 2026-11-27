---
type: lesson
id: LSN-lessons-004
title: "Closure in a loop saw the last value"
kind: code
source: "me"
projects: []
rule: "A closure built inside a loop binds every loop variable it uses as a default argument (lambda c, I0=I0: ...); otherwise it sees the last iteration's value."
status: open
encoded_in: ""
cost: medium
seen: [2026-01-12]
created: 2026-01-12
updated: 2026-01-12
tags: [lesson, example]
---
# LSN-lessons-004: Closure in a loop saw the last value

## What happened
A list of fit functions built in a loop all used the last initial condition.

## Root cause
Python closures look up loop variables when called, not when defined.

## Prevention
A test that calls each closure and checks its own parameter.

## Recurrences
