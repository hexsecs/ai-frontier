---
uid: e4503295-b748-4d34-a81c-d47997b3f2a6
title: "EvoGraph"
summary: "Coding-agent skills carry repository scope and lineage, with measured task resolution and inference costs."
type: project
created: 2026-12-18
updated: 2026-12-18
depth: full
sources:
  - url: https://arxiv.org/html/2612.28888v1
    retrieved: 2026-12-18
---

# EvoGraph

## Mechanism

The [EvoGraph preprint](https://arxiv.org/html/2612.28888v1) restricts edit targets to eligible general and current-repository skills. Procedure changes that depend on local APIs or conventions stay repository-scoped. Periodic consolidation replaces overlapping active skills in the same scope while retaining links to predecessors.

## Evidence and limits

In Table 1, Qwen3.6-27B with EvoGraph resolves 71.2% of SWE-bench Verified versus 66.0% for the Claude Code configuration, using 1.277M versus 1.132M average tokens. EvoGraph is built on Claude Code, but the comparison measures a package of interventions. A faster, cheaper or safer skill policy cannot be inferred from that score alone.

## Engineering use

[[projects/skillrefiner]] derives edits from clustered historical trajectories; EvoGraph instead emphasizes scope and lineage in a live skill graph. Preserve provenance by repo and measure retention on previously solved tasks, not only improvement on new ones.
