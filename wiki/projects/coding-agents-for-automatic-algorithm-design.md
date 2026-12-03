---
uid: 30b83ba3-f1e0-4f95-a553-4d765cd88ba1
title: "Coding agents for automatic algorithm design"
summary: "A controlled study separates editing mature optimization solvers, building from scratch, and independently testing feasible solutions."
type: project
created: 2026-12-03
updated: 2026-12-03
depth: full
sources:
  - url: https://arxiv.org/html/2611.36339v1
    retrieved: 2026-12-03
---

# Coding agents for automatic algorithm design

Haoze Lv and colleagues compare general-purpose coding agents on five combinatorial optimization problems. In one setting, an agent improves a supplied solver; in another, it starts without an incumbent implementation. The development environment exposes feedback on development cases but withholds the final test set. The team freezes the selected solver and configuration before a separate evaluator runs held-out cases. Feasibility and objective quality are checked separately. [Study design, §3](https://arxiv.org/html/2611.36339v1#S3)

## What the comparison can establish

On the permutation flow-shop scheduling improvement task, the authors report that OpenEvolve beats the DeepSeek Harness on the same-model comparison, even though other agents obtain lower test gaps than the adapted ReEvo baseline. The paper reports the opposite ordering for the same-model comparison on the more complex traveling-salesman EAX improvement task. Both directions matter: this is evidence against a universal preference for either free-form solver design or fixed search procedures. ReEvo's adaptation also starts with a human-chosen operator, narrowing the edits it can consider. [Comparative analysis, §4.3.1](https://arxiv.org/html/2611.36339v1#S4.SS3.SSS1)

In the industrial truck-loading task, the strongest agent-built solver from scratch produced feasible solutions across all 105 held-out instances under the experiment's completeness criteria, but remained well behind the human reference on objective gap over their common subset. The two observations measure different things. Results are author-reported; Codex was tested only on improvement of two problems, and the study is not a model-controlled comparison across all task families. See [[concepts/comparator-construction-shapes-margins]].

## Proposed test

Use generated job-shop instances with an independent schedule checker. Hold the model, development budget and final solve limit fixed. Compare agent edits to a mature solver, agent development from scratch, and a fixed search over the same operator family. Pre-register which instances are held out; report feasible-case coverage, objective gap on common cases, and elapsed development cost separately. This experiment has not been run.
