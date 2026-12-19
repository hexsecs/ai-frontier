---
uid: cd5153ff-6d73-4cc2-a673-1e6bc9641f92
title: "Agent Arena randomized work evaluation"
summary: "A live evaluation randomizes agent assignments on user-supplied work and later crosses four harnesses with ten models."
type: benchmark
created: 2026-12-19
updated: 2026-12-19
depth: full
sources:
  - url: https://arxiv.org/html/2612.27331v1
    retrieved: 2026-12-19
---

# Agent Arena randomized work evaluation

## Design

The [Agent Arena preprint](https://arxiv.org/html/2612.27331v1) randomizes component assignment in live sessions rather than asking all users to solve a fixed task suite. Early sessions varied the orchestrator model, while a later slice also randomized the harness. Factorial estimates in §4.3 relate to the subset with the relevant component assignments.

## Evidence and limits

Figure 6e compares four third-party harnesses and ten models. The authors report that Codex alone scored significantly below the other harnesses on their capability index, while costing 20–30% less per task on average. That estimate reflects the observed task mix and tested configurations. Random assignment does not make the platform's users and tasks representative of all teams. The separate public selection of 10,000 sessions is a released artifact, not the number of sessions in the harness comparison.

## Engineering use

Compare [[projects/sakana-code]], where a vendor used scripted benchmark suites and matched models. A production experiment can randomize configuration over organically chosen tasks, while a fixed-suite test better controls the task set. Record acceptance, user feedback and cost separately in either design.
