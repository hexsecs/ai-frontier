---
uid: 4952ce02-9e5f-433e-99f9-80b65725e771
title: "SWE-Xplorer"
summary: "Iterative tree search shares observations at equal tracked code states, then selects a repair from retained candidates."
type: project
created: 2026-12-30
updated: 2026-12-30
depth: full
sources:
  - url: https://arxiv.org/html/2612.44936v1
    retrieved: 2026-12-30
---

# SWE-Xplorer

## Mechanism and evidence

[SWE-Xplorer](https://arxiv.org/html/2612.44936v1) (Dihan, Ali and Parvez, December 28) divides repair exploration into rounds, uses recent path scores rather than only the latest action, reconciles observations from paths at identical tracked code states and prunes the frontier before continuing. Candidate patches enter a final tournament. On all 500 SWE-bench Verified tasks with gpt-5-mini, the authors report 54.6% resolved with 30 expansions and 61.4% with 50, while SWE-Search changes from 54.2% to 54.8% (Fig. 2). The fraction with at least one resolving candidate rises from 60.8% to 67.0%; selection still misses some. Five independent mini-SWE-agent rollouts using the same tournament achieve 57.2% at $0.158 per task, versus 61.4% at $0.137 for the search (§4.4). At lower budgets independent sampling can lead. API cost excludes self-hosted reward inference, and an expansion is not a single action or token-matched compute unit. Without reconciliation the single ablation scores 58.2%; its extra computation was not reallocated. Git-tracked state omits ignored files and external effects (Appendix B), so same commit does not mean arbitrary environments can share observations safely.

## Engineering implications

[[techniques/adaptive-recovery]] distinguishes repairing a contribution from restarting a whole attempt. SWE-Xplorer instead searches alternative action histories before delivery. [[projects/evidence-carrying-agent-harness]] measures whether a final endorsement is justified; candidate coverage is not final correctness or evidence of trustworthy endorsement.

**Proposed test:** Freeze a small sandboxed task suite. Compare independent runs, same-state deduplication without synthesis, and iterative reconciliation at matched total model calls and compute. Count candidate oracle coverage separately from selected-patch correctness; scope cached observations to all dependencies and forbid non-reversible effects.
