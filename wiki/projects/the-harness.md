---
uid: d7cb269c-1f71-462a-b403-8bbc4c1ec65a
title: "The Harness"
summary: "Configurable hierarchical agent execution using bounded symbolic skills, learned policies and reactive guards."
type: project
created: 2026-12-24
updated: 2026-12-24
depth: full
sources:
  - url: https://arxiv.org/html/2612.39739v1
    retrieved: 2026-12-24
---

# The Harness

## Architecture

Xu et al. (December 23, §3) combine a frozen foundation model and an execution harness. The model supplies programs at decision points; bounded executions specify parameters, duration, effect scope and termination predicate, with traced termination events. Programs may call learned skills; reactive handlers can respond without a model call. A fixed shield rejects commands outside its enforcement rules.

## Results

Table 4 reports Fast OSWorld success 59.36% versus 46.40% for GUI policy alone. The compiled-program Max RoboDojo run reports 72.12 Score and 64.58% success on 34 non-Open tasks (seed 3), using selected task programs and no runtime LLM calls. The paper explicitly distinguishes this ceiling from controlled Fast results and identifies calibration/early-stop/task-selection residuals; it is not verified Agent Track compliance or a matched ablation. Open tasks and multi-seed Max averages remain incomplete (§5).

## Limits and experiment

The robot experiments are simulated and the shield does not certify contact forces; desktop mediation relies on the VM. Compare [[techniques/embodied-and-scientific-agents]] and [[techniques/durable-agent-execution]] for evidence tiers and bounded recovery. In a sandbox, measure policy-alone and handler-assisted runs under identical conditions; verify scope, stop behavior and independent task acceptance. Results are author-reported.
