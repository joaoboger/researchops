---
type: decision
id: DEC-pendulum-001
title: "Use linear + quadratic damping for the long recordings"
project: "[[pendulum]]"
status: accepted
date: 2026-01-12
tags: [decision]
---
# DEC-pendulum-001: Use linear + quadratic damping for the long recordings

## Context
[[EXP-pendulum-001]] refuted linear damping alone ([[CLM-pendulum-001]]).

## Options
1. Linear damping only: one parameter, misfits large amplitudes.
2. Linear + quadratic damping: two parameters, fits within 1 %.
3. A learned decay model: flexible, but hides the physics we want to measure.

## Decision
Option 2.

## Consequences
The period-drift prediction needs both damping coefficients. New claims on the 10-minute recordings start from this model.
