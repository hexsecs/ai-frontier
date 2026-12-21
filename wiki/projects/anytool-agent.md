---
uid: 631320b9-4146-49a2-a867-dacb33e0e9cc
title: "AnyTool-Agent"
summary: "API-guided synthesis and execution-grounded optimization adapt tool-using agents to data-scarce API ecosystems."
type: project
created: 2026-12-21
updated: 2026-12-21
depth: brief
sources:
  - url: https://arxiv.org/html/2612.12533v1
    retrieved: 2026-12-21
---

# AnyTool-Agent

## Mechanism

[AnyTool-Agent](https://arxiv.org/html/2612.12533v1) composes tasks bottom-up from target API combinations and environment entities. Expert trajectories passing semantic verification become supervised demonstrations; their core API sequences, replayed successfully in fresh sandboxes, become verified references for reinforcement learning. Execution-Grounded Policy Optimization scores actions by reference matching, deterministic execution feedback, and within-group scarcity weighting, without additional model inference during training.

## Evidence

On AppWorld, synthesis covers 2.4 times as many distinct APIs as random exploration at 800 retained tasks per method and yields 2.16 times as many verified demonstrations per recorded token as an APIGen-MT adaptation, with SFT avg@4 up 10.26 points under matched budgets. EGPO improves avg@4 over vanilla GRPO by 2.53–6.60 points on AppWorld and 3.81–7.38 on BFCL multi-turn. Author-reported training results on two benchmarks; no production API is evaluated.

## Practical test

Hold out one internal API family, synthesize demonstrations from its specification alone, and grade verified-trajectory yield per token before committing to fine-tuning.
