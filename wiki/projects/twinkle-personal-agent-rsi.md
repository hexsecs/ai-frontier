---
uid: 0834a824-207d-4272-add5-5992cc2c1ac2
title: "Twinkle: continual personal-agent improvement"
summary: "Trains a shared proposer-solver policy on synthesized artifact tasks, with separate user-adapter experiments and verifier audits."
type: project
created: 2027-01-02
updated: 2027-01-02
depth: full
sources:
  - url: https://arxiv.org/html/2612.46397v1
    retrieved: 2027-01-02
---

# Twinkle: continual personal-agent improvement

## Mechanism

Liu et al. ([December 29 technical report](https://arxiv.org/html/2612.46397v1), §§2–3) implement a shared policy which proposes and solves tasks in isolated tool-equipped environments. Instead of writing a problem first, the policy creates an artifact, an external API model drafts a verifier from the workspace and a task statement follows. The verifier must accept the artifact, reject an empty output and reject at least one mutation. Eight fresh solver attempts estimate difficulty; the shifted reward favors two successes out of eight, while novelty compares proposal text. The proposer and solver are jointly updated with GRPO. An optional token-level router combines the agent and a pretrained memory decoder. This updates weights and is distinct from frozen-model harness search. The authors point to Twinkle for the environment and training pipeline; no implementation execution is claimed.

## Measured results

One main run at each Qwen3 instruction-tuned scale raises the equally weighted ten-benchmark mean by 1.73, 0.94 and 0.75 percentage points at 4B, 8B and 14B, respectively (Table 1). At 4B all ten rise; the larger models have some math regressions, and BIRD SQL execution declines at every scale (Table 7). In the separate fixed-history PersonalWAB four-choice prediction task, 100 users supply 2,000 future questions. With profile/history/topics held constant, a shared adapter trained using other users' questions scores 40.45% versus 38.10% for its pre-adapter fused model (question-weighted Table 2). The 14B base model with profile/history alone scores 50.40%; history itself is a major contributor.

Private users' SFT adapters use earlier events only and a KL rollback threshold. User-weighted mean performance changes from 37.70% to 41.03% (paired gain 3.33 points, 95% bootstrap interval 1.47–5.28), with 57 improved, nine tied and 34 declined across all 100 users (Figure 4). Separately, 28 users triggered rollback; the original-weight reevaluation of this subgroup averaged +0.21 points. The 72 retained updates averaged +4.55 points. User-weighted versus question-weighted scores are not interchangeable. This measures product prediction from a fixed candidate set, not open-ended personalization or improved agent execution. Two preliminary GRPO personal updates provide much smaller mean changes; the authors identify sparse nonzero group advantages.

## Verifier and preservation limits

In Table 6 a generated eigensystem verifier checks internal agreement rather than the prescribed matrix, and a spectrum verifier fails to check non-DC values. Both permit six of eight attempts to pass. Sample admission and truncated rollouts also varied in historical runs (§4). Mutation rejection is therefore not complete specification coverage. General improvements are single-run per scale, and training budget, external verifier cost and update effects matter.

Compare [[projects/rsi-galaxy]]'s frozen-harness search and separately distilled student. [[concepts/preservation-aware-agent-improvement]] motivates measuring new and lost capabilities across users and domains before promotion. Neither an aggregate better mean nor KL closeness certifies an individual's correct preferences or authorizes actions.

**Proposed test:** Generate safe local artifact tasks with multiple independent reference computations and hidden semantic mutation tests; compare the generated verifier and independent checker on identical solver outputs, then compare unchanged and updated adapters on locked earlier capabilities and held-out user-specific queries.
