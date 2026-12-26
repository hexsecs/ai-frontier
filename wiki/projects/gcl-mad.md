---
uid: eb202d43-9dd1-479f-ad9e-5532b15d7bca
title: "GCL-MAD"
summary: "Routes verification calls to typed conflicts between reasoning roles, then adjudicates only when candidates diverge."
type: project
created: 2026-12-26
updated: 2026-12-26
depth: full
sources:
  - url: https://arxiv.org/html/2612.41017v1
    retrieved: 2026-12-26
---

# GCL-MAD

## Mechanism and evidence

[GCL-MAD](https://arxiv.org/html/2612.41017v1) (Wan et al., December 24) decomposes role-agent reasoning into typed components, reviews candidate conflict edges, consolidates and filters them, then asks a verifier to inspect the endpoints and original problem. A judge is invoked when verification proposes a different normalized answer (§2). In the controlled routing comparison (Table 3), the variants share role outputs, verifier and adjudicator and use the same number of verifier calls per example, except exhaustive all-edge verification. For GPT-5-mini on sampled GPQA, graph routing scores 75.22% versus 74.33% flat conflict ranking, 72.99% random routing, 70.76% whole-trajectory verification and 68.97% exhaustive edges. DeepSeek-V4-Flash MATH scores 83.89% versus 81.55% flat ranking and 79.55% whole-trajectory verification. Call counts are matched, not necessarily all token or graph-construction costs. These are author-reported sampled reasoning benchmarks, not software engineering trials; graph construction and verification remain fallible model judgments. Judge activation is not the rate of verifier calls (§3.6); equivalent MATH expressions may remain distinct during adjudication.

## Engineering implications

[[evaluations/verification-loop-placement]] distinguishes a useful correction from interference by another check. GCL-MAD varies the target of a verifier rather than simply increasing debate rounds; a conflict graph is an allocation mechanism, not a proof of correctness. See [[techniques/multi-agent-orchestration]].

**Proposed test:** On a fixed set of engineering design questions, retain the same candidate answers and compare localized conflict checks against random, flat and whole-answer checks at equal total cost. Grade final correctness independently and report harmful revisions as well as repairs.
