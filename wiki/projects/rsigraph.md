---
uid: fb5758af-6792-4e3c-8055-06a165db3f7a
title: "RSIGraph"
summary: "A learned planning procedure selects fixed graph operations under coverage, edge-preservation and search-budget constraints."
type: project
created: 2026-12-17
updated: 2026-12-17
depth: full
sources:
  - url: https://arxiv.org/html/2612.25152v1
    retrieved: 2026-12-17
---

# RSIGraph

## Mechanism

[Alamri and Cui](https://arxiv.org/html/2612.25152v1) use an LM planner to choose from a fixed set of ordering and partitioning operations. A deterministic executor applies each operation and checks node coverage and edge preservation. Overloaded regions can be split recursively subject to depth and action limits; a failed plan counts as such rather than discarding graph structure. The reusable skill changes, not the weights or operation implementations.

## Evidence and limits

The authors sample six skill-evolution questions and test on separate held-out questions in the standard NLGraph setup. On NLGraph-extended, GPT-OSS-120B reaches 80.33% on 80–100 node shortest-path questions, against 76.33% for the strongest listed comparator (Table 3). Several standard tasks tie at ceiling (Table 2). These comparisons use named LM baselines, not conventional graph solvers. Structural validity of a partition is not correctness of the answer.

## Engineering use

[[techniques/deterministic-workflow-reuse]] provides a comparison: fixed operations can be paired with adaptable high-level selection. Test the planner with unseen graph families, a conventional correctness oracle and cost accounting that includes rejected plans.
