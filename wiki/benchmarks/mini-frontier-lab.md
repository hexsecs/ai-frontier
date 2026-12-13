---
uid: 978d57cf-6755-4baf-9bbe-9573e69f0826
title: "Mini-Frontier-Lab"
summary: "An AI research benchmark grades individual training tasks and passes checkpoints between stages of a full training loop."
type: benchmark
created: 2026-12-13
updated: 2026-12-13
depth: full
sources:
  - url: https://arxiv.org/html/2612.17333v1
    retrieved: 2026-12-13
---

# Mini-Frontier-Lab

[Zhu et al.](https://arxiv.org/html/2612.17333v1) test whether an agent can deliver a research artifact that satisfies a performance target, rather than just start a training run. The authors curate 29 open-ended tasks on realistic training stacks and an eight-GPU node. Figure 1 distinguishes independent tasks from chained environments: in the five-stage full loop, the preceding stage’s actual deliverable becomes input for the next stage, from pretraining through preference tuning.

A human-guided reference recipe establishes a target for each task. Passing therefore depends on reaching an explicit performance bar, not just on whether a checkpoint exists or loss moved. The authors report a best pass@1 of 3.4%: Fable 5.2 (max) reached the frontier bar on 2 of 58 single-task trials, and led the eight-model comparison on this metric (section 3.2 and Table 2). Do not read this as the full-loop pass rate, a rate for human teams, or a measure of all AI research. The tight setup and selected tasks bound the claim.

Compare [[evaluations/pretraining-loss-and-agent-capability]], which asks whether a training proxy predicts downstream capability, and [[benchmarks/spec2repo]], where partial test passes are distinct from a fully accepted deliverable. A small internal counterpart would run the same downstream stage once on a fixed accepted artifact and once on the agent’s output, measuring how much loss is introduced at the handoff.
