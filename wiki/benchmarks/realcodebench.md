---
uid: d5f492b5-bb60-48a7-8f62-9fc28a76187c
title: "RealCodeBench"
summary: "Scores coding-agent delivery at successive checkpoints against requirements active at each turn."
type: benchmark
created: 2027-01-01
updated: 2027-01-01
depth: full
sources:
  - url: https://arxiv.org/html/2612.46964v1
    retrieved: 2027-01-01
---

# RealCodeBench

Ren et al. ([December 29 preprint](https://arxiv.org/html/2612.46964v1), §§3–4) reconstruct 100 scenarios from contributor-agent sessions, with containerized workloads, scripted or profile-driven simulated users and controller-triggered environment changes. The evaluation saves each turn and restores it in an isolated offline verifier. Criteria become binding upon disclosure and cease to bind when revised or withdrawn; the last applicable check retains final credit. The dataset has 2,263 requirements and 4,788 criteria, median 13 planned user turns; 41 scenarios include changed workspace or service state (§3.5).

## Measurement

Final score is an importance-weighted mean of requirement passing at each criterion's last applicable checkpoint. Lifecycle credit discounts a passing requirement by dividing by one plus its earlier failed checkpoints. Success requires every requirement to earn full final credit. This differs from requiring all criteria to pass at every intermediate checkpoint.

Nine model configurations use Claude Code. Table 2 reports 2–22% all-requirement success; the highest configuration, GPT-6.2 Sol as named by the authors, has final score 88.81/100. Lifecycle scores are 4.8–6.9 points below final scores. Across all configurations, 48.61% of the 72 successful runs eligible for regression analysis contain at least one pass-fail-pass criterion sequence (§5.2). In 42 successful responsive runs with zero corrective feedback, 21 still regress. The model judge audit on 180 balanced checks reports agreement between two model judges of 85.56% intermediate and 93.33% final (Table 4), not ground truth. Cases represent single-session, single-developer work; lifecycle discounts are not measured human labor.

## Engineering implication

Compare [[benchmarks/evolvingresearch]]: that suite changes report scope via predefined text turns; RealCodeBench includes workspace and service changes and verifies snapshots. [[concepts/preservation-aware-agent-improvement]] explains why a repaired regression need not count as preserved behavior, and [[concepts/protocol-relative-scores]] explains why lifecycle and final metrics cannot be pooled.

**Proposed test:** Replay a synthetic feature request with a state change and one withdrawn requirement, retaining the per-turn active contract. Independently grade final acceptance, lost-and-recovered constraints, and actual developer review time.
