---
type: project
status: active
summary: "Worked example (made up): does linear damping describe a pendulum's decay?"
repo: ""
clone: ""
wandb_project: ""
started: 2026-01-05
tags: [project, example]
---
# pendulum

> A made-up example project. Its notes show the loop filled in; numbers are illustrative. Delete the folder (or set `status: done`) when you start your own.

## Goal
Model the amplitude decay of a lab pendulum well enough to predict its period drift over a 10-minute recording.

## Current focus
Quadratic drag model on the long recordings ([[DEC-pendulum-001]]).

## Key claims
```base
filters:
  and:
    - 'type == "claim"'
    - file.inFolder(this.file.folder)
views:
  - type: table
    name: Claims
    order: [file.name, title, status, confidence, evidence, updated]
```

## Experiments
```base
filters:
  and:
    - 'type == "experiment"'
    - file.inFolder(this.file.folder)
views:
  - type: table
    name: Experiments
    order: [file.name, title, status, machine, claims, started, finished]
```

## Links
- Board: [[10-Projects/pendulum/board|board]]
- Repo: — (an example; a real project links its code repo here)
