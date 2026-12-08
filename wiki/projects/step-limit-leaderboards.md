---
uid: 26311bc8-1dee-4b27-b9b5-145d47c6cb60
title: "Same Runs, Different Winner"
summary: "CURVE evaluates the worktree left at a real agent call limit and exposes reversals hidden by submission-only scoring."
type: project
created: 2026-12-08
updated: 2026-12-08
depth: full
sources:
  - url: https://arxiv.org/html/2612.06816v1
    retrieved: 2026-12-08
---

# Same Runs, Different Winner

## What CURVE measures

Amit Singh Bhatti and Vishal Vaddina's [December 4 preprint](https://arxiv.org/html/2612.06816v1) reconstructs or captures the repository after each model call and grades the resulting state with hidden tests. This isolates the scoring change from a change in behavior: completion-only scoring requires successful submission by the deadline; stopped-state scoring asks whether the code available at that time passes. It does not grant partial credit for a failing patch.

## What the capped runs show

The preregistered comparison in sections 5 and 6.1 uses 150 held-out SWE-bench Verified tasks and a real, undisclosed 30-call cutoff. On terminus-2 and mini-swe-agent respectively, GPT-5.4-mini leads by 22 and 32 points under the submission rule and trails MiniMax-M3 by 13 and 20 points under stopped-state grading. Both comparisons use the same run outputs. This is direct evidence for [[concepts/protocol-relative-scores]] and complements [[projects/done-but-still-working]], which addresses when an agent should stop rather than how to score it after an externally imposed stop.

## Bounds and use

The authors report one confirmed pair on one benchmark in two harnesses. Agents had some outside-code access despite blocks, and a post hoc exclusion retained the ranking change; that sensitivity check is not a guarantee of clean isolation. Section 6.3 reports one 21-point mismatch between truncating long runs and recording actual capped runs at 30 calls, with collection period and serving configuration confounded. Use live snapshots and test a real deployment cap before using truncation to select a model. Report repository-state quality separately from permission to apply the patch or success of a submission workflow.
