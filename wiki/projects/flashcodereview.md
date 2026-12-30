---
uid: 85df4047-58ea-4ca5-8b70-3d3c04be083d
title: "FlashCodeReview"
summary: "Gathers dependency evidence before parallel code review, using bounded follow-up reads and a separate finding-refinement pass."
type: project
created: 2026-12-30
updated: 2026-12-30
depth: full
sources:
  - url: https://arxiv.org/html/2612.45092v1
    retrieved: 2026-12-30
---

# FlashCodeReview

## Mechanism and evidence

[FlashCodeReview](https://arxiv.org/html/2612.45092v1) (He et al., December 28) groups related changes, prefetches relevant definitions and call sites, and lets general and scenario-regression reviewers inspect the same evidence independently; unresolved questions receive one batch of follow-up Git reads per group. Additional PR-wide review and verification consolidate findings. On AACR-Bench v2 (151 PRs, 944 reference comments; Appendix L), full FlashCodeReview and OpenCodeReview with DeepSeek-V4.1-Flash and thinking disabled score 31.03 and 28.81 F1 respectively, at 89.2k and 1,943.1k recorded tokens per PR and 15.04 and 110.40 seconds mean review time (Table 1). The version without scenario review scores 33.02 F1, trading recall for precision. On SWE-PRBench, removing final refinement lowers F1 from 48.20 to 42.00, with precision dropping from 52.80 to 43.10 (Table 3). In separate timed runs, 147/151 reports complete within 60 seconds versus 21/151 for OpenCodeReview (§6.3). These are reference-matching scores under specified adapters, concurrency and deadlines, not exhaustive defect detection or native-provider comparisons. The judge sees reference comments only at evaluation; the reference set need not cover every true defect. Timing excludes preparation and scoring.

## Engineering implications

[[projects/raven-review]] teaches reusable review procedures from prior examples; FlashCodeReview instead changes evidence acquisition and hypothesis scheduling. [[techniques/verification-and-evidence]] separates retrieval evidence from the independent oracle: the two reviewers may miss the same dependencies, so agreement is not a substitute for execution-backed acceptance.

**Proposed test:** On frozen historical PRs, compare sequential search with shared dependency packets and complementary reviewers. Record total tokens, time, newly seen evidence and independently adjudicated issue recall, including valid findings absent from reference comments. Keep final merge gates unchanged.
