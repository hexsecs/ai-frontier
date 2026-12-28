---
uid: be12f353-ef13-499c-a08f-640c0646b485
title: "Repair-the-Repair"
summary: "Evaluates one-step repair from coding-agent states that pass target tests while regressing previously working behavior."
type: benchmark
created: 2026-12-28
updated: 2026-12-28
depth: full
sources:
  - url: https://arxiv.org/html/2612.41320v1
    retrieved: 2026-12-28
---

# Repair-the-Repair

## Mechanism and evidence

[Patch-Conditioned Regression Recovery / Repair-the-Repair](https://arxiv.org/html/2612.41320v1) (Anh and Luong, December 24) freezes 67 partial-success states drawn from 43 SWE-bench issues. Each materialized candidate passes target fail-to-pass checks but fails previously passing tests; recovery must retain both obligations (§§4–5). In one generation without intermediate test feedback, complete Recovery@1 ranges from 11.9% to 23.9% over three model/interface settings and two prompting conditions (Fig. 3). Making the dual obligation explicit increases regression repair in all three settings, but Qwen's regression-repair rate gains 7.4 points while target preservation loses 9.0, yielding −1.5 points complete recovery. Gemini rises from 11.9% to 20.9% complete recovery, with six paired gains and no losses (Fig. 4; issue-clustered 95% CI for difference +1.5 to +17.6 points). Qwen uses a different edit interface from Gemini and MiniMax, so this is not a controlled three-model ranking. Fourteen repeated issues include 38 states and 42 state pairs; outcomes vary even when both edits can be applied, though each is a single generation and cannot separate all stochastic variation. This is a curated challenge set using the SWE-bench test oracle, not a prevalence estimate or a full autonomous repair loop.

## Engineering implications

The key difference from a fresh issue is that regression repair has a previously achieved behavior to preserve. [[benchmarks/deepswe-pro]] grades interacting obligations jointly, whereas Repair-the-Repair begins in a state that already satisfies one obligation. [[techniques/adaptive-recovery]] and [[concepts/preservation-aware-agent-improvement]] separate an applicable edit, each obligation and accepted outcome. A rollback to the original base would fail the target fix; keeping the candidate fails regression tests.

**Proposed test:** Checkpoint the last passing target tests and baseline regression suite before a recovery attempt. Run target and regression tests together after each edit, save only independently accepted candidates, and compare fixed-budget continuation versus restart from base. Do not infer complete recovery from patch applicability or a single improved metric.
