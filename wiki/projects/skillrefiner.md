---
uid: 6fd9d16a-43e2-4694-b288-8192b74e35ce
title: "SkillRefiner"
summary: "Offline skill editing groups historical traces and checks proposed repairs against evidence before evaluating on held-out tasks."
type: project
created: 2026-12-16
updated: 2026-12-16
depth: full
sources:
  - url: https://arxiv.org/html/2612.22969v1
    retrieved: 2026-12-16
  - url: https://github.com/OpenHands/SkillRefiner
    retrieved: 2026-12-16
---

# SkillRefiner

## Mechanism

[Khatry and colleagues](https://arxiv.org/html/2612.22969v1) separate skill editing from rollout collection. They summarize executions, split by outcome, and cluster recurring patterns. Positive clusters suggest reusable behavior; negative clusters propose repairs with a separate check against the supporting traces. A merger turns accepted proposals into updated natural-language instructions. This resembles [[techniques/gated-admission-and-revalidation]] at the candidate-edit boundary, rather than an online reward loop.

## Evidence and limits

On SpreadsheetBench with an LLM-authored initial skill and GPT-5.4-mini, the authors report 84% accuracy versus 77.5% for the starting skill and 78.5% for GEPA (Table 1; 200 held-out examples). With the human-authored skill and the same model, 86.5% is only 0.5 percentage points above the initial 86%. The offline method does not need candidate rollouts for refinement; it still needs downstream evaluation to estimate generalization.

For review (§3.2, Tables 1 and 3), 639 historical PRs supply training evidence and 145 supply held-out evaluation. For GPT-5.4-mini the F1 values are 0.18 for SkillRefiner, 0.16 for the initial procedure, and 0.13 for Trace2Skill. The fixed judge matches suggestions to issues inferred from the final revision. Valid ignored findings and changes made for unrelated reasons can distort that proxy. No independent replication or prospective effect is established.

## Engineering use

Version the skill, separate the time windows by PR, and inspect disagreements between human defect labels and the revision proxy. [[techniques/agent-skills-and-memory]] distinguishes the evidence behind a proposed persistent instruction from proof that it will transfer.
