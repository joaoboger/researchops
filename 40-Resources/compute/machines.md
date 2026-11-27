---
type: resource
title: Machines
---
# Machines

Where experiments run. The experiment template's machine list (`MACHINES` in `90-System/templates/experiment.md`) should match the names here. Never put passwords, keys or private IP addresses here.

| Name | What | Use it for | Limits |
|---|---|---|---|
| laptop | your own computer | writing, the vault, unit tests, small-first runs | memory; keep full runs off it |
| workstation | a shared GPU box | interactive dev, medium runs | |
| cluster | your HPC scheduler (SLURM/LSF) | long or large jobs | queue, quotas |
| cloud | rented GPUs | bursts | cost |
