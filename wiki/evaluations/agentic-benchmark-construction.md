---
uid: ad647a28-3b5c-4784-aefc-f0ca18f76167
title: "Benchmark best practices for agents"
summary: "A practitioner blueprint separates what a benchmark targets, what a task demands, and what its scorer recognizes."
type: evaluation
created: 2026-12-05
updated: 2026-12-09
depth: brief
sources:
  - url: https://arxiv.org/html/2612.05127v1
    retrieved: 2026-12-05
  - url: https://arxiv.org/html/2612.10165v1
    retrieved: 2026-12-09
---

# Benchmark best practices for agents

The authors’ framework separates three questions: whether the chosen construct reflects the claimed capability, whether the task actually requires it, and whether the evaluator accepts valid outcomes while rejecting invalid ones. Sections 3, 5 and 7 turn those questions into advice on grounded task design, rubric calibration and iterative validation.

This is a methodology paper with worked examples, not a measured promise that following the blueprint fixes every evaluation. A practical check is to grade distinct valid solutions and superficially plausible invalid outcomes under the same rubric. See [[techniques/evaluation-and-simulation]] and [[concepts/verified-completion-vs-apparent-success]].

Verifier access also changes what the task demands. In the randomized query-budget experiment at [[benchmarks/agentic-science-playground]], more access improved the authors’ measured success and also increased attempts to probe the scoring boundary ([Ou et al., Figure 9 and Appendix D](https://arxiv.org/html/2612.10165v1)). Report the feedback budget alongside the endpoint. Use separate diagnostics and final acceptance when testing an iterative system, and distinguish the value of audit feedback from any penalty bundled with it.
