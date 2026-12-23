---
uid: 6aeff853-acc1-45f3-a67e-c83a615ccdfa
title: "Senior SWE-bench"
summary: "Evaluates underspecified software engineering tasks using fixed and adaptive executable tests plus assessed maintainability."
type: benchmark
created: 2026-12-22
updated: 2026-12-22
depth: full
sources:
  - url: https://arxiv.org/html/2612.35119v1
    retrieved: 2026-12-22
---

# Senior SWE-bench

## Evidence

[Senior SWE-bench](https://arxiv.org/html/2612.35119v1) (December 21) constructs 100 tasks drawn from 12 repositories. The investigate-and-fix tasks use prewritten tests; for design-and-build tasks, expert-written test recipes guide a separate verification agent to adapt executable tests to the submitted interface (§4.1–4.2). A separate quality assessment considers repository conventions, task rubric, reference solution and patch size. On 95 scored tasks (five excluded for consistent signs of leakage), the authors report maxima of 60.7% behavioral correctness and 34.6% overall avg@3 across 46 configurations using mini-SWE-agent (§5). These are maxima of different metrics, not a paired decline in one model. Overall is correctness multiplied by graded quality credit, not a second binary pass rate.

## Limits and interpretation

The verifier's recipe exposes the functional stories to the solver but not how the test is written or its parameterized cases. The verifier produces scripts and an evaluator checks whether the tests properly exercise requirements. The authors found its validation errors lower than the static and nonexecuting grader alternatives on their expert-labeled sample (§4.2). Adaptation is itself an evaluation mechanism that needs audits; it does not mean the solver may redefine acceptance. Compare [[concepts/protocol-relative-scores]] and [[case-studies/cfd-port-bitwise-validation]]: run conditions and metric definitions affect the meaning of success.

## Practical experiment

Pick a feature with two legitimate implementation designs. Freeze the behavioral contract; have a separate verifier write tests for each interface against that contract, and retain a static regression suite. Compare false rejections and missed behavior against human adjudication as well as cost.
