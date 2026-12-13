---
uid: e9c02e01-758e-43e4-bd21-0fed64962bd0
title: "Typed Plans, Lightweight Judges"
summary: "Typed tool plans and a selective reviewer are compared on their fixes, regressions and review cost."
type: evaluation
created: 2026-12-13
updated: 2026-12-13
depth: full
sources:
  - url: https://arxiv.org/html/2612.17231v1
    retrieved: 2026-12-13
---

# Typed Plans, Lightweight Judges

[Pandey et al.](https://arxiv.org/html/2612.17231v1) use a typed intermediate representation for tool plans, with explicit return types, dependencies and conditions. They separate deterministic structural checks from a lightweight learned judge that can route selected cases to a larger editor. The evaluator measures help and harm: did the edit fix a plan that was wrong or break a plan that was initially right?

Section 5 reports BFCL Non-Live relevance of 91.2 versus 91.8 for the cited prior system, and large-reviewer calls of 0.14 versus 1.33 per task. Those are comparisons of systems rather than isolated causal estimates of reviewer policy. In a more local comparison in the authors’ own pipeline, review harmed 0.6% of typed plans versus 1.4% of graph plans on that slice. On some multi-step TaskBench subsets the judge produced many false alarms; the paper notes short, mostly chain-shaped benchmarks and that most runs were single trials.

The mechanism complements [[techniques/verification-and-evidence]]: a type check can reject a structurally invalid call without establishing that a valid plan is the right one. [[benchmarks/cooperation-bench]] asks the neighboring question of whether a valid action is appropriate to a particular person and context. Before enabling automatic editing, measure false interventions on already-correct plans and evaluate a read-only review arm alongside actual plan replacement.
