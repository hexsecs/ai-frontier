---
uid: 97821256-9dc3-44a7-8aa4-a40ae75572c2
title: "CarryBench"
summary: "Measures the burden of understanding, reusing and testing frozen generated code with fixed downstream maintainers."
type: benchmark
created: 2027-01-01
updated: 2027-01-01
depth: full
sources:
  - url: https://arxiv.org/html/2612.45894v1
    retrieved: 2027-01-01
---

# CarryBench

Chi et al. ([December 29 preprint](https://arxiv.org/html/2612.45894v1), §§3–4) have nine producer models reproduce the behavior of 13 ProgramBench executable cases without original source or internet. The 117 frozen repositories are assessed by three fixed maintainer profiles. Analysability asks a worker to predict behavior from source; reusability asks it to build a new consumer; testability asks it to build a black-box suite. A static state-cohesion proxy covers only 66 eligible artifacts. Self-maintenance pairs are excluded.

## Evidence

Each maintainer profile evaluates 104 analysability and reuse tasks and 96 testability task runs (12 instances across seven independent cases, aggregated by artifact). Reuse acceptance includes substitution of the original artifact with a successful no-op: the consumer must now fail, so a separate implementation is not sufficient. Test suites must match observations from that same artifact in two source-blind replays with private inputs, not prove the artifact correct relative to the original reference.

All reuse and testability runs eventually reach acceptance. Cost is cumulative through first acceptance. Across five outcome pairs, mean within-maintainer producer ranking agreement (Kendall tau-a) is +0.04, -0.02 and -0.07. Between maintainer profiles it averages +0.46 for source reuse share and +0.49 for reuse construction tokens, versus +0.16 for analysability and -0.02 for testability tokens (§4.2). Cohesion correlations with downstream outcomes are weak and mixed (§4.3). Small case count, specific downstream protocols and LLM-only maintainers limit generalization; correlations are not causal.

## Application

[[benchmarks/senior-swe-bench]] measures a patch's behavior and code quality; CarryBench instead asks whether another worker can use a fixed artifact. [[concepts/protocol-relative-scores]] distinguishes the artifact property under measurement from maintainer-specific performance. Compare [[benchmarks/mini-frontier-lab]] for a different downstream handoff setting.

**Proposed test:** Freeze two behaviorally accepted internal implementations, assign identical new-use tasks to fixed workers other than the producers, and record acceptance, reuse dependence and effort. Vary the maintainer only in a separate panel.
