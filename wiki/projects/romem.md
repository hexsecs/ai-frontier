---
uid: bbf0fec9-8045-43bd-bfe7-e97ca40ed58b
title: "RoMem"
summary: "Role-owned multi-agent memory keeps raw records with their owners and scopes retrieval through collaboration traces."
type: project
created: 2026-12-21
updated: 2026-12-21
depth: brief
sources:
  - url: https://arxiv.org/html/2612.17124v1
    retrieved: 2026-12-21
---

# RoMem

## Mechanism

[RoMem](https://arxiv.org/html/2612.17124v1) stores agent-produced records in owner-specific raw memory pools, represents collaboration traces with a SegmentGraph, and evolves recurring patterns into private, pairwise, and subteam insights. Complete raw records remain directly accessible only to their owners; graph-hop retrieval exposes controlled graph views and scoped insights for role-aware augmentation.

## Evidence

The authors report the highest overall average score of 67.94 on MARBLE/MultiAgentBench and G-Memory settings, 5.69 points above the strongest baseline, and the best result in eight of nine framework-task settings across AutoGen, DyLAN, and MacNet. These are author-reported benchmark results, not an independent replication, and they do not measure information leakage between roles.

## Practical test

Compare owner-scoped pools against a shared pool on identical multi-agent tasks, grading task score and cross-role leakage of records a role should not see.
