---
uid: 66f5be68-6c04-4846-8fd1-b419119c1aef
title: "MultiVerse"
summary: "MultiVerse measures cross-service completion, behavioral instructions and clarification under reproducible service simulations."
type: benchmark
created: 2026-12-03
updated: 2026-12-03
depth: full
sources:
  - url: https://arxiv.org/html/2611.37957v1
    retrieved: 2026-12-03
---

# MultiVerse

## Mechanism

It simulates 35 documented services and exposes 809 tools in resettable sandboxes. A user simulator supplies missing information in multi-turn tasks. Evaluation separates final service-state assertions, behavioral steering and selected complementary judge scores, with separate accounting for infrastructure failures. The same tasks can be run with distinct harnesses. [MultiVerse, §§3, 5.1–5.2 and Appendix A](https://arxiv.org/html/2611.37957v1)

## Evidence and limits

The authors compare model–harness combinations, not model capability independent of that stack. Simulated implementations approximate documented service behavior; most were not tested end-to-end against the live counterparts. Replaying a gold path supports solvability under the simulation, not equivalence with production services. Evidence is author-reported and was not independently reproduced. See [[techniques/evaluation-and-simulation]] for the broader distinction.

## Proposed experiment

Use a synthetic repository task that requires reading a saved handoff and making a permitted write. Score actual persistence, tool/instruction order and whether missing authorization is clarified. Inject a provider outage as a separate infrastructure label, not an agent-success score. Proposed, not executed.
