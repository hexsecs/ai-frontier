---
uid: 7baa2291-8104-4542-941e-990faceb838c
title: "LiveTrainBench"
summary: "Evaluates agents supervising one live, sandboxed training run under anonymized telemetry and reproducible counterfactual replays."
type: benchmark
created: 2026-12-29
updated: 2026-12-29
depth: full
sources:
  - url: https://arxiv.org/html/2612.44999v1
    retrieved: 2026-12-29
---

# LiveTrainBench

## Mechanism and evidence

[LiveTrainBench](https://arxiv.org/html/2612.44999v1) (Wu et al., December 28) gives an agent anonymized training/validation telemetry at scheduled pauses in a fixed 25-window training run; the test split is isolated until the end. Deterministic checkpoint snapshots and no-op twins permit comparison from identical mid-run state (§2). Across eight single-worker workloads, the benchmark scores relative to an observed ceiling, not absolute task accuracy. In Figure 5, with GPT-6.3 Astra and pre-run initialization, high reasoning at four hooks scores 76.5% of observed ceiling with 505k total tokens, while shallow low/medium reasoning at 24 hooks scores 58.1/68.0 with 2.12–2.6M tokens. High at 24 hooks reaches 88.8% but at additional inference cost. Frequent shallow steering helps 59/60 vision, supervised fine-tuning and graph runs yet hurts 19/20 step-sensitive language-model/stiff-PDE runs in that reported cohort. The metric normalizes against the best observed results, not an independently fixed theoretical maximum; the training budget is fixed, not agent tokens or wall time. Section 6 bounds the authors' results to 2.2–135M parameter single-worker workloads with synchronous pause latency of 0.9–14 minutes; distributed checkpointing and robust dynamic control-axis selection remain open.

## Engineering implications

Unlike [[benchmarks/rsibench]], which evolves a task harness across many attempts, LiveTrainBench measures decisions within an ongoing training trajectory. This is analogous to [[techniques/embodied-and-scientific-agents]]'s distinction between reactive observation and independent outcome acceptance; the test is computational, not physical-control evidence. Extra decision opportunities have a cost and may degrade a fragile run.

**Proposed test:** Use a small non-sensitive training workload with saved random and optimizer states. Compare no-op, sparse decisions, and frequent decisions at a fixed training budget; count inference and suspension cost separately. Replay from identical pre-decision state and evaluate held-out performance after restoring any checkpoint.
