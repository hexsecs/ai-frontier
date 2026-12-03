---
uid: 00000000-0000-4000-8000-09ce894552e7
title: "LLM-as-Code: Agentic Programming for Agent Harness"
summary: "Call-tree/DAG-derived context and deterministic control flow rather than an LLM controlling every step."
type: project
created: 2026-11-11
updated: 2026-12-03
depth: brief
related: [projects/receipt, concepts/structural-constraint-over-instruction]
sources:
  - url: https://arxiv.org/html/2606.15874v3
    retrieved: 2026-12-03
  - https://arxiv.org/abs/2606.15874
---

# LLM-as-Code: Agentic Programming for Agent Harness

**Original source:** https://arxiv.org/abs/2606.15874
**Date:** 2026-11-09 revision (original June 14)
**Evidence status:** Author-reported research; not independently replicated in this knowledge base.

## Mechanism

A program-directed agent harness where deterministic code owns branching, looping and stopping while models are invoked for bounded reasoning; the paper includes a computer-use case study and links implementation code.

Call-tree/DAG-derived context and deterministic control flow rather than an LLM controlling every step.

## Significance and comparison

Separates the model's probabilistic judgments from the workflow's correctness-critical transitions. A substantive recent revision, not a newly introduced November project.

Complements RECEIPT's execution-state observation: control-flow ownership and truthful completion are distinct layers.

## Practical experiment

Refactor one 20-step browser or CI workflow into explicit program-owned states with model calls only for ambiguous decisions; compare retries, token usage and unverified completion.

## Limits

In [v3, Appendix E and Table 2](https://arxiv.org/html/2606.15874v3), the authors report 86.8% on their targeted OSWorld GUI evaluation at a 15-step cap, versus 80.4% for the strongest cited leaderboard baseline at 100 steps. This is an author-reported comparison of complete systems; it does not isolate the control-flow change or certify reliability outside the tested tasks.

## Related

- [[projects/receipt]] — analyst `compares_with`: deterministic transition control versus observing incomplete process execution; no head-to-head benchmark (https://arxiv.org/abs/2606.15874; https://arxiv.org/abs/2611.01930).
- [[concepts/structural-constraint-over-instruction]] — architecture-level support, not proof of effectiveness.

- [[briefings/2026/11/2026-11-11]]

## Conceptual context

Compare reusable procedures by applicability conditions, execution boundaries and fallback rather than assuming universal benefits. See [[techniques/deterministic-workflow-reuse]]. Distinguish admitting a reusable artifact from certifying every later invocation or transfer. See [[techniques/gated-admission-and-revalidation]].
