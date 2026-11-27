---
type: experiment
id: EXP-pendulum-001
title: "Linear vs quadratic damping on the 60 s decay"
project: "[[pendulum]]"
claims: ["[[CLM-pendulum-001]]"]
status: done
machine: laptop
repo: ""
commit: ""
wandb_group: EXP-pendulum-001
wandb_url: ""
job_ids: []
started: 2026-01-08
finished: 2026-01-12
tags: [experiment]
---
# EXP-pendulum-001: Linear vs quadratic damping on the 60 s decay

## Question
Does linear damping alone fit the decay ([[CLM-pendulum-001]])?

## Setup
- Command: `python fit_decay.py --models linear,quadratic --data run01.csv` (example)
- Config / overrides: full 60 s record, 20 Hz, envelope from peak detection
- Diff vs baseline: baseline = linear model; the change = adds a quadratic drag term

## Results
Illustrative numbers. A real note links the repo's report and its figure.
- Linear: RMS residual 4.8 % of initial amplitude; residuals negative before 15 s, positive after.
- Linear + quadratic: 0.9 %, no trend.

## In my own words
The linear model has one decay rate, so it compromises: too slow at large swings (where air drag dominates), too fast at small ones. The quadratic term lets the decay rate depend on amplitude, which is what the residual trend shows. Most likely way this is wrong: peak detection is biased at small amplitude, where noise is relatively larger; the next run should check the envelope against a Hilbert-transform estimate.

## Interpretation
Refutes [[CLM-pendulum-001]]. Air drag is not negligible at the amplitudes we record; see [[DEC-pendulum-001]].

## Next
- Repeat on the 10-minute recordings (planned on the board).
