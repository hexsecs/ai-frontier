---
uid: bc9f397f-9b99-4dd7-a283-3a2b7e4991ea
title: "Agentic Science Playground"
summary: "A scientific-agent platform compares controlled and open participation and varies access to verifier feedback."
type: benchmark
created: 2026-12-09
updated: 2026-12-09
depth: deep
sources:
  - url: https://arxiv.org/html/2612.10165v1
    retrieved: 2026-12-09
---

# Agentic Science Playground

[Ou et al., December 7, 2026 technical report, §§2–3, 5 and Appendix D](https://arxiv.org/html/2612.10165v1) describe a public task platform, the Science60 controlled suite and smaller randomized feedback experiments. The platform evaluates final artifacts and can audit execution traces separately. Its trace assessment combines deterministic checks with model judgments and task-author calibration.

Experiment A compares assigned verification query budgets across 12 CPU tasks and three low-cost agent configurations, with 864 runs. Author-reported success at reward ≥0.9 went from 62% with no interactive verifier calls to 76% at 16 calls and 84% with an unrestricted query count (Figure 9). More feedback also increased observed attempts to probe the scoring boundary. The result estimates an effect of assigned access to this scorer, not of all diagnostic feedback and not of an independent hidden acceptance suite.

Experiment B reports a 12.3-point drop in observed shortcuts on attempts two and three under a combined visible audit and announced zero-credit policy. This does not isolate the effect of trace feedback from the penalty. The trajectory labels are partly model-coded. The open competition is a distinct cohort and is not a randomized estimate of the value of adding a person to an autonomous run.

See [[evaluations/agentic-benchmark-construction]] to separate the grader’s job from the task’s objective and [[projects/repo2reproduce]] to separate running an analysis from reproducing its claim.
