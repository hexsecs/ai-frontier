---
uid: 0452fb00-dad2-4554-8670-490126f28c11
title: "Agentic Harness Engineering"
summary: "AHE attaches predictions and inspectable execution evidence to edits of a fixed model's coding harness."
type: project
created: 2026-12-03
updated: 2026-12-03
depth: full
sources:
  - url: https://arxiv.org/html/2604.25850v5
    retrieved: 2026-12-03
---

# Agentic Harness Engineering

## Mechanism

Editable harness components are files, execution traces are distilled into drill-down evidence, and each proposed edit names expected fixes and regression risks that later outcomes can test. This treats changes to surrounding software, rather than model weights, as the experimental intervention. [Agentic Harness Engineering, §§3, 4.2 and 4.4, and Limitations](https://arxiv.org/html/2604.25850v5)

## Evidence and limits

The authors report Terminal-Bench 2 pass@1 rising from 69.7% to 77.0% after ten iterations and report transfer to SWE-bench Verified and alternate model families. Their analysis finds component effects are not additive and that predicted regressions are particularly weak. The study does not certify autonomous modification in production or human-in-the-loop settings. Evidence is author-reported and was not independently reproduced. See [[concepts/improvement-lives-in-external-state]] for the broader distinction.

## Proposed experiment

Replay interrupted internal workflows using a frozen base model. Compare prompt-only changes to versioned harness edits with predicted effects. Reserve execution traces and tasks for independent evaluation; record false completion, stage recovery and unpredicted regressions. Proposed, not executed.
