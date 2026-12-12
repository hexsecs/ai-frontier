---
uid: 2d817fb6-9648-42c9-ab58-6aae36a9b26f
title: "Who's Asking?"
summary: "A pilot benchmark that grades operational answers against the assigned role and a frozen synthetic data snapshot."
type: benchmark
created: 2026-12-11
updated: 2026-12-11
depth: full
sources:
  - url: https://arxiv.org/html/2612.03696v1
    retrieved: 2026-12-11
---

# Who's Asking?

## Protocol

[Who's Asking? v1](https://arxiv.org/html/2612.03696v1) generates role-conditioned enterprise diagnostic questions and their expected answers from a frozen synthetic organization. The typed answer separates diagnosis, evidence and suggested action. An executable oracle checks that the expected answer is available within the task's observation window.

## Evidence boundary

Sections 4.2–5 report that GPT-5.1 and Claude Sonnet 4.6 each solve five of 12 scenario-role tasks in the explicit-role condition, with only three successes in common. The full pilot has 28 admitted instances, one run per model and instance; the tie does not make the models interchangeable or establish a stable ranking. The action is a recommendation, not proof of enforcement or execution. Compare [[benchmarks/cooperation-bench]] for broader inquiry, decision and informing obligations, and [[concepts/delegated-authority-and-revocation]] for enforcement.

**Proposed test:** Give two fictional team roles the same case in a mock system. Score correct diagnosis, appropriate disclosure and whether the recommendation stays within the role as separate outcomes.
