---
uid: 8f501281-cbe0-4b30-b291-3fb0fde1bc58
title: "EvolvingResearch"
summary: "Measures continuing and newly applicable requirements and scope compliance across predefined multi-turn deep-research tasks."
type: benchmark
created: 2026-12-28
updated: 2026-12-28
depth: full
sources:
  - url: https://arxiv.org/html/2612.41016v1
    retrieved: 2026-12-28
---

# EvolvingResearch

## Mechanism and evidence

[EvolvingResearch](https://arxiv.org/html/2612.41016v1) (Hu et al., December 24) builds 150 tasks with 543 annotated turns from DRACO requirements, including deepening, withdrawal, direction switching and mixed changes (§§3–5). Five models receive identical predefined query sequences in a shared ReAct harness with full prior execution history and produce a complete report every turn. Per-turn criteria measure continuing requirements (Q), newly applicable requirements (U) and scope compliance (P). Table 2 reports P of 64.64–70.44 across models, below each corresponding Q and U; Table 3 reports switching P of 52.49–60.38. Table 5 reports restoration regression of 12.73–20.57%: weighted previously satisfied criteria active again in the final switching turn that are judged unsatisfied, averaged by eligible task. The primary judge uses item-level majority voting over five evaluations; on 35 sampled reports and 566 items, agreement with human annotators is 86.66% versus inter-annotator agreement 92.76%. Sensitivity to judge choice is reported in the appendix. The benchmark uses predefined text updates and report scoring rather than real user dialogue or actual prevention of unauthorized tool effects; numbers are author-reported and do not measure permission enforcement.

## Engineering implications

Compare [[benchmarks/muddlebench]]'s clarification question at task formation and [[benchmarks/mini-frontier-lab]]'s staged artifact handoff. Here, requirements can be withdrawn and later restored even when history is available. [[techniques/adaptive-recovery]] and [[concepts/agent-state-and-lifecycle]] explain why the active scope is a distinct state object rather than a transcript summary. The design inference is to retain source-supported evidence separately from the active report contract.

**Proposed test:** Create a synthetic research task with a requirement registry keyed by stable IDs, then remove, deepen and reactivate requirements across turns. Score retained, newly active and withdrawn items separately, including evidence identity on reused claims. For any external operation, enforce authorization independently rather than inferring it from report-scope compliance.
