---
uid: c67a4eda-23d3-4cd2-9d28-bc6ae8b071f7
title: "HarnessTax"
summary: "A same-model evaluation of API-priced cost and success across production coding harness configurations."
type: evaluation
created: 2026-12-11
updated: 2026-12-11
depth: full
sources:
  - url: https://arxiv.org/html/2612.05657v1
    retrieved: 2026-12-11
---

# HarnessTax

## What is compared

[HarnessTax v1](https://arxiv.org/html/2612.05657v1) compares production coding harnesses on matched tasks, reporting test success and API-priced cost separately. It varies complete configurations in its cross-harness comparisons. These can differ in tool overhead, prompt payload, context retention and how API calls are routed.

## What the evidence supports

On TB4, Table 5 reports that Claude Code with Claude Fable 5 cost 2.14 times as much on average as Pi with the same named model (28.6% and 33.3% success, respectively). The observed success difference was not statistically detectable and the comparison did not establish equivalence. It is not a universal ordering, an all-in operating cost, or an estimate of one component's isolated effect.

[[case-studies/puq-code-harness-cost]] instead measures a bundle of changes within one harness. The combined lesson for planning is to measure matched outcomes and report spend per accepted result, not to treat either paper as a price guarantee.

**Proposed test:** Run the same mundane maintenance tasks with the same model, task snapshots, budget policy and tests across two pinned harnesses. Record context/cache costs, errors and independently accepted changes.
