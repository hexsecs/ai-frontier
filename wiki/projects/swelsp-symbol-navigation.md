---
uid: a028a623-e4fc-49cd-897e-948d18e8e330
title: "SWElsp"
summary: "Symbol handles embedded in shell search output let coding agents navigate directly to language-server definitions and references."
type: project
created: 2026-12-20
updated: 2026-12-20
depth: full
sources:
  - url: https://arxiv.org/html/2612.29124v1
    retrieved: 2026-12-20
---

# SWElsp

## Mechanism

[Go et al.](https://arxiv.org/html/2612.29124v1) augment shell navigation output rather than requiring the agent to begin with a new tool. A search hit includes a reusable symbol handle, which can be followed to a definition or references through the Language Server Protocol. A useful comparison is a plain-text baseline with the same model and harness.

## Evidence and limits

Table 1 evaluates all 300 SWE-bench Multilingual instances in Mini-SWE-Agent with three models. The reported API cost decreases by 10.1–21.3% and Pass@1 holds or rises in the reported arms. With V4-Flash, SWElsp is cheaper per resolved instance than SWE-Pruner, but SWE-Pruner resolves a larger share of tasks. Table 2 uses OpenHands on 144 questions from three Python repositories; it evaluates judged answer quality, not patch acceptance. The API-based savings do not establish end-to-end savings on a cold or poorly supported index. Compare against [[techniques/evaluation-and-simulation]] for the experiment pattern: change the evidence interface and keep acceptance separate from price.
