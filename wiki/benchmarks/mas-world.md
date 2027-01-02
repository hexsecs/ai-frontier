---
uid: 9e928fc0-99e7-4fd2-a2a9-17de2e15f2b4
title: "MAS-World: shared construction environments"
summary: "Measures large shared-world construction tasks under fixed-time and fixed-round team budgets with distinct block and view scores."
type: benchmark
created: 2027-01-02
updated: 2027-01-02
depth: full
sources:
  - url: https://arxiv.org/html/2612.46738v1
    retrieved: 2027-01-02
---

# MAS-World: shared construction environments

## Protocol

Yang et al.'s [December 29 paper](https://arxiv.org/html/2612.46738v1) provides 71 Minecraft evaluation blueprints of 1,766–31,626 target blocks plus 120 smaller separate training tasks. Builders choose discrete actions in rounds against a shared live game environment; a step can change another worker's options. Block hit rate (BHR) measures correct target-block placement, while view hit rate (VHR) checks visible material agreement from five directions. VHR omits depth and orientation. An offline surface-only construction obtains 100% VHR yet mean 44.96% BHR across all 71 blueprints (§5.1); report both rather than taking a view metric as structural acceptance.

## Evidence

Under the two-hour budget, single-to-two-builder changes are heterogeneous: Qwen4-Max BHR 0.70% to 5.11%, GLM-5.3 4.96% to 2.97%, GPT-6.2 Sol 10.62% to 10.78% with VHR falling 11.73% to 10.00% (Table 3; model identifiers as reported). Across 213 matched model–blueprint pairs (three models), four versus eight builders under the same two-hour deadline have pooled BHR 0.97% vs 0.70% and VHR 2.23% vs 1.88%. The larger team gets 45.5% more action slots but fewer rounds. At the round counts achieved by corresponding two-builder runs, BHR is 2.48% vs 2.60%, VHR 4.15% vs 4.59% (Table 5). Extra actions do not supply extra feedback revisions. Slowest-worker synchronization and sequential commands consume time; trace analysis suggests messages may displace placement-confirmation feedback (§6.6). These are effects in this harness, not a causal isolation of communication alone. Even the stronger absolute BHR values are low and larger teams retain more action slots at matched rounds.

## Engineering implication

[[evaluations/multi-agent-value-and-coordination]] distinguishes fixed elapsed time, fixed total spend and communication overhead. MAS-World adds a direct contrast between elapsed time and decision rounds, as well as a measurable gap between visible and internal artifact correctness. [[projects/protoguard]] checks coordination transitions rather than construction fidelity; neither provides a universal team-size claim.

**Proposed test:** In a local shared workspace, construct a multi-module artifact with a machine-readable expected state. Compare synchronous and asynchronous teams at fixed elapsed time, per-worker round count and total action budget. Preserve tool receipts separately from team chat, measure duplicate work, regressions and fully accepted artifacts rather than visible progress alone.
