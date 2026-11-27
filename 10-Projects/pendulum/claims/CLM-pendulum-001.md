---
type: claim
id: CLM-pendulum-001
title: "Linear damping fits the 60 s decay"
project: "[[pendulum]]"
status: refuted
confidence: high
evidence:
  - "[[EXP-pendulum-001]]"
relies_on: []
created: 2026-01-05
updated: 2026-01-12
tags: [claim]
---
# CLM-pendulum-001: Linear damping fits the 60 s decay

## Statement
A linearly damped oscillator fits the amplitude envelope of the 60 s recording with RMS residual below 2 % of the initial amplitude, with no trend in the residuals.

Related literature: <!-- [[@citekey]] -->
Relies on: [[drv-pendulum-smallangle]] (period at small amplitude)

## Why it matters
If linear damping is enough, the period-drift prediction needs one parameter; if not, the model needs air drag.

## How to test
Fit linear and linear + quadratic damping to the full 60 s envelope. Refuted if the linear fit's RMS residual is above 2 % of the initial amplitude, or its residuals change sign systematically (early too fast, late too slow).

## Evidence log
- 2026-01-12 [[EXP-pendulum-001]]: linear RMS residual 4.8 %, residuals trend from negative to positive; quadratic model 0.9 % with no trend → status hypothesis → refuted, confidence high
