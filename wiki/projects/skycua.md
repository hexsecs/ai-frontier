---
uid: ccaa6083-8139-456c-8f55-d77ebbe9c30c
title: "SkyCUA: dual-speed computer-use agent"
summary: "Trains a fast action head on a frozen visual backbone with one-step slow-policy handoffs for uncertain or stalled decisions."
type: project
created: 2026-12-31
updated: 2026-12-31
depth: full
sources:
  - url: https://arxiv.org/html/2612.48821v1
    retrieved: 2026-12-31
---

# SkyCUA: dual-speed computer-use agent

## Mechanism and evidence

Guo et al.'s [December 30 paper](https://arxiv.org/html/2612.48821v1) learns structured action predictions on a frozen vision-language backbone. Teacher hidden-state supervision incorporates information from explicit reasoning at training time. During execution, a controller can call the original slower model when the fast proposal is uncertain or progress stalls. That model supplies a replacement action and optionally a plan; the fast policy uses a new observation for the following action (§3). This is trained adaptation, not prompt-only acceleration.

The 9B policy reports 558 clicks/minute with all targets hit on Click Grid, compared with 309 native direct and 26 native reasoning; Aim Trainer response latency is 208.3 ms versus 2,091 ms native reasoning (Table 2). At 27B, WebArena-282 scores 62.77% versus 54.26% native reasoning, with model time 32.8 vs 134.0 seconds per task; WebGames-22 drops from 63.64% to 54.55% despite faster inference (Table 4). At 9B, ScreenSpot-Pro drops from 70.84% to 60.59% relative to native direct (Table 6). The reported model-time measurement excludes environment delays. Game evaluations include single episodes; on Skydive-Arena Visual-3, Skydive greatly outperforms both trained models (Table 2). Faster discrete observations are not coherent continuous interaction or safe external effects.

## Engineering implications

[[techniques/adaptive-recovery]] distinguishes a localized intervention from a reset. In SkyCUA the slow model alters a single action and the next fast decision is grounded again rather than replaying stale coordinates. [[concepts/scoped-assurance]] bounds the result to the evaluated interface and task distribution. Predictive confidence is not authority to act.

**Proposed test:** Use a local UI with changing targets and independent final-state scoring. Compare direct, reasoning and routed policies at matched backbone, logging end-to-end latency, repeated clicks, rejected actions, false-positive clicks and successful task completion. Disable real-world effects.
