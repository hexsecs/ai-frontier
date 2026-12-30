---
uid: a351590c-572b-46c9-bd2c-f11c7a722b6d
title: "Reelvolve"
summary: "Replays and evolves scene-construction and video-conditioning programs under multidimensional video evaluation."
type: project
created: 2026-12-30
updated: 2026-12-30
depth: full
sources:
  - url: https://arxiv.org/html/2612.45391v1
    retrieved: 2026-12-30
---

# Reelvolve

## Mechanism and evidence

[Reelvolve](https://arxiv.org/html/2612.45391v1) (Lei et al., December 28) saves scene code, intermediate proxy renders and generation requests so an improver can rerun a selected stage or vary one conditioning field. It updates both scene construction and prompt/conditioning programs while holding foundation-model weights fixed. CVRSI-Bench splits 122 tasks into 92 development and 30 evaluation tasks; the latter are repeatedly used for candidate selection, with only summary scores and decisions returned to the improver (§§3–5). With MiniMax H3 and fixed GPT-6.2 Sol, Table 3 reports overall judge scores 71.7 for both initial stages, 70.2 for initial scene code with evolved video conditioning, 75.4 for evolved scene code with initial conditioning, and 76.8 for both evolved. Appearance realization rises from 46.4 to 66.4 with both evolved, and task/control compliance from 87.5 to 88.1. The conditioning-stage improvement depends on which scene generator supplies it. A Gemini 4 Argon judge supplies four weighted dimensions, with per-dimension tolerances and severe-failure count bounds for selection. Seven rounds allow up to 24 video-model calls for experimentation per round, aside from evaluation. Final evolved production uses one generation per task, but reported inference costs omit offline search and external evaluation. Repeated selection on the evaluation set is not untouched-test evidence, and visual judge measurements do not establish physical correctness.

## Engineering implications

[[concepts/preservation-aware-agent-improvement]] distinguishes aggregate gains from retained task coverage. Reelvolve adds a stage interaction: a stronger conditioning program can score worse with the old scene program. [[techniques/embodied-and-scientific-agents]] discusses checking intermediate representations against outcomes rather than assuming fidelity to a proxy is the objective.

**Proposed test:** Use benign original geometric animation tasks with deterministic motion, frame timing and camera checks. Freeze two scene-program and conditioning-program versions and run all four combinations, holding generation backbone fixed. Grade explicit event constraints separately from visual quality on untouched tasks, repeating stochastic generations and counting offline evolution costs.
