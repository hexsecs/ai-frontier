---
uid: 823f6112-4562-46de-9ac4-35d48f26d129
title: "ACTA: Autonomous Controller Tuning Agent"
summary: "A coding agent proposes controller configurations under a fixed evaluation pipeline and separately scoped feedback."
type: project
created: 2026-12-15
updated: 2026-12-15
depth: full
sources:
  - url: https://arxiv.org/html/2612.22550v1
    retrieved: 2026-12-15
---

# ACTA: Autonomous Controller Tuning Agent

## Mechanism

[Risi and colleagues](https://arxiv.org/html/2612.22550v1) describe a loop in which a coding agent proposes controller changes, using either observed scalar costs or operator feedback as a search signal. The fixed evaluation pipeline is distinct from the editable controller configuration. In the quantitative mode the acceptance rule compares improvement against the incumbent’s estimated standard error; that heuristic is not a general statistical guarantee.

## Measured case

For simulated in-hand cube reorientation (Table 3), the autonomous campaign spent 63 training runs, with random search and TPE spending 180 each. On the held-out batch, the seed-A policy selected for each arm scored 0.177, 0.271, and 0.305 respectively (lower is better). The paper reports one search per arm and one selected held-out policy per arm. It does not establish a general sample-efficiency advantage, give a repeated-search variance estimate, or validate real-world safety.

## Engineering implication

[[techniques/embodied-and-scientific-agents]] distinguishes controllable search from deployment authority. For a controlled test, freeze scenario definitions and acceptance tests, repeat the search under equal budgets, and only then evaluate the selected outputs on new scenarios. Treat qualitative feedback as a way to steer proposals, not as acceptance evidence.
