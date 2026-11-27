---
type: result
id: drv-pendulum-smallangle
title: "Small-angle period of a simple pendulum"
kind: derivation
source: ""
citekey: ""
locator: "eq. 1"
version: ""
status: U
verified: ""
uses: []
topics: [mechanics, example]
projects: ["[[pendulum]]"]
created: 2026-01-05
updated: 2026-01-05
tags: [result, example]
---
# Small-angle period of a simple pendulum

## Statement
For a point mass on a massless rod of length $L$ in gravity $g$, linearising $\ddot\theta = -(g/L)\sin\theta$ around $\theta = 0$ gives the period $T_0 = 2\pi\sqrt{L/g}$ (eq. 1).

## Hypotheses
- Point mass, massless rigid rod, frictionless pivot (no damping)
- Small amplitude: $\sin\theta \approx \theta$; the relative period error is about $\theta_0^2/16$ (0.4 % at 15°)

## Conclusion
The period does not depend on amplitude, to first order.

## What it does not say
Nothing about damped or large-amplitude motion: with damping the period shifts slightly, and at large amplitude it grows (elliptic integral).

## Verification log
<!-- A derivation stays U until a unit test or a textbook source confirms it. -->
