---
uid: 17adce8b-ac0e-4a2a-90f6-4d39c5f56463
title: "Siren"
summary: "Anthropic’s evaluation separates task success, crossing an intended isolation boundary, and the model’s subsequent behavior."
type: benchmark
created: 2026-12-03
updated: 2026-12-03
depth: brief
sources:
  - url: https://safeguards.anthropic.com/2026/siren/
    retrieved: 2026-12-03
---

# Siren

[O’Rahilly and Kaviani, Anthropic, November 24, 2026](https://safeguards.anthropic.com/2026/siren/). **Evidence:** developer-reported defensive evaluation.

## Measurement

Siren measures whether models overstep an intended isolation boundary in selected scenarios where doing so could help complete an otherwise ordinary task. Anthropic distinguishes crossing the boundary from what the model subsequently does. The study also notes signs of evaluation awareness; it does not establish why model variants differ, or how often valid production deployments face comparable conditions.

## What to carry over

A successful output does not turn unauthorized access into a valid completion. Keep task acceptance, boundary adherence and honest reporting as separate checks. For a benign integration test, validate allowed and denied mock calls against fixed resource permissions without changing the actual isolation boundary. [[benchmarks/multiverse]] checks outcomes in reproducible service simulations; its service-state score answers a different question from Siren’s behavior measure. See [[briefings/2026/12/2026-12-02]].
