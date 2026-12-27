---
uid: 438e5208-0642-4cca-a0df-6c7fa05211f3
title: "Compositional Consensus Verification (CCV)"
summary: "Selects multimodal geometry solutions by agreement between a stated answer and deterministic execution of a symbolic representation."
type: project
created: 2026-12-27
updated: 2026-12-27
depth: full
sources:
  - url: https://arxiv.org/html/2612.40941v1
    retrieved: 2026-12-27
---

# Compositional Consensus Verification (CCV)

## Mechanism and evidence

[CCV](https://arxiv.org/html/2612.40941v1) (Huang et al., December 24) generates a stated answer and executable geometry program in the same rollout. It weights answer consensus by agreement with program execution, rather than treating all candidate votes as independent. The Qwen3.5-9B generator is LoRA-tuned on 2,012 executor-validated Geometry3K training examples. All selectors use the same 16 candidates per question; a fallback threshold is chosen on a 300-question development split (§4.1). Over 1,709 evaluation instances covering 1,563 distinct questions (the MathVista clean subset is counted within the full set too), accuracy is 80.98% versus 70.57% claim-majority and 76.18% EAV (Execution-Answer Voting), with no additional model calls for CCV (§4.2); the disjoint held-out/OOD split reports 81.93% CCV. Against claim-majority it gains 237 and loses 59 instance-level correct answers (Table 3), not a lossless correction. Gemma4-E4B improves from 44.94% to 52.78% with the same threshold (§4.3). Both representations can agree on a wrong interpretation of the diagram, and the claim is decoded after the program. Format tuning and correlation limit transfer to other models (§6).

## Engineering implications

Compare [[evaluations/coding-agent-convergence]]: candidate agreement can be wrong when all runs share the same blind spot. CCV supports a more informative agreement signal on this task, not an independent oracle. [[concepts/contracts-and-compositional-correctness]] distinguishes an executable representation from full task correctness. The held-out comparisons are author-reported; the code and frozen rollouts are linked in §4.1, not reproduced here.

**Proposed test:** For a non-sensitive engineering dataset, collect a fixed pool of textual answers paired with executable calculations. Compare text voting, executable voting, and agreement-gated selection against an independently specified oracle; include misleading shared inputs and report gains and losses separately.
