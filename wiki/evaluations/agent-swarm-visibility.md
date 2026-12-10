---
uid: f858a7a8-5b86-42fe-a0da-eba86ee34e6d
title: "Agent swarm visibility and premature convergence"
summary: "An optimization study measures how peer visibility changes solution diversity and progress on an unseen judge."
type: evaluation
created: 2026-12-09
updated: 2026-12-09
depth: deep
sources:
  - url: https://arxiv.org/html/2612.10221v1
    retrieved: 2026-12-09
---

# Agent swarm visibility and premature convergence

[Cao et al., December 7, 2026 preprint, Setup, Results and Figure 1](https://arxiv.org/html/2612.10221v1) vary which peers’ attempts are visible to 32 coding agents solving a contest optimization problem. Agents can copy or adapt visible programs; the study traces their descendants into solution lineages. It uses a local grader during work and a separate official judge to measure generalization.

In the primary ALE-Bench task, fully visible swarms led on the official judge early. A takeover happened after a mean 0.43 million output tokens per agent (four runs), versus 0.82 million for static three-peer visibility (three runs). Fully visible swarms then largely plateaued on the official judge while the sparse condition improved. The plateau began before the measured spread of overfitted code; the two phenomena should not be conflated. A smaller second-task experiment showed a similar convergence pattern. These are author-reported contest experiments with few runs per condition, not independent replication or a universal result for parallel code review.

[[evaluations/multi-agent-value-and-coordination]] supplies a matched-budget criterion for judging coordination value. Here the critical comparison is whether sharing helps agents find a better final result, not whether it makes their intermediate attempts or scores agree sooner. Evaluate delayed exchange as a separate option rather than assuming it was tested in your setting.
