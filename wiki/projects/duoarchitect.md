---
uid: 3fc384a6-e2c9-431b-b90d-8e64babe98bf
title: "DuoArchitect"
summary: "Agents co-design data prefetchers across cache levels using local diagnostic proxies and independent simulation."
type: project
created: 2026-12-03
updated: 2026-12-03
depth: brief
sources:
  - url: https://arxiv.org/html/2611.31983v1
    retrieved: 2026-12-03
---

# DuoArchitect

[Kon, Jain et al., November 24, 2026, v1](https://arxiv.org/html/2611.31983v1), §§2–5. **Evidence:** author-reported simulation.

## Mechanism

An orchestrator coordinates agents editing prefetcher modules across cache levels. Workers can change local simulator copies to estimate how much a bottleneck matters before writing a candidate fix. An official evaluator builds only the submitted modules against a clean ChampSim copy. Disclosed traces are for search; withheld traces and mixes measure generalization. The evaluator tracks single-core full and limited bandwidth as well as four-core shared-cache behavior.

## Evidence and applicability

With L2 and the last-level cache both halved, the authors report +10.52% against the same-size baseline and −6.20% against the full-cache baseline. Both comparisons refer to modeled workloads, not silicon measurements. Good average IPC does not establish gains for an unseen trace family, a different bandwidth regime or a different cache budget.

This extends the kind of acceptance separation seen in [[projects/coding-agents-for-automatic-algorithm-design]]: development machinery can be flexible, while the delivered component is scored with independently controlled inputs and rules. The two studies do not share a benchmark. See [[briefings/2026/11/2026-11-28]].
