---
uid: 2802477d-64d9-44c1-996e-ac1b72a49fc9
title: "Harness effects on measured agent safety"
summary: "Holding models fixed, harness changes shift safety-relevant behavior rates by at least 10 points in every tested setting."
type: evaluation
created: 2026-12-21
updated: 2026-12-21
depth: brief
sources:
  - url: https://arxiv.org/html/2612.09954v1
    retrieved: 2026-12-21
---

# Harness effects on measured agent safety

## What the study measured

[Menon and colleagues](https://arxiv.org/html/2612.09954v1) evaluate four models in three open-source harnesses plus vendor CLIs across five agent safety settings, holding each model fixed. Harness changes shift safety-relevant behavior rates by at least 10 percentage points relative to the same model's reference harness in all five evaluations and all four models, with differences up to 46 percentage points in fraud concealment. Effects vary in sign: a harness that increases safe behavior on one model may reduce it on another, and prompt and tool ablations depend on model and task.

## Interpretation

The rates are author-reported comparisons against evaluation-specific reference harnesses. They show that a safety result is a property of a model-harness pair under a protocol, comparable to the protocol dependence in [[concepts/protocol-relative-scores]]; they do not estimate deployment risk for any specific product. Cost-side harness comparisons are covered by [[evaluations/harnesstax]].

## Practical test

Run one safety suite in both the evaluation harness and the deployment harness for the same model. Report per-setting deltas with direction, not a single averaged safety score.
