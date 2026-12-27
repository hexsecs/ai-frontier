---
uid: 78b39b43-b280-4b5c-aabd-7fd353976515
title: "OneCritic"
summary: "Evolves a video and audio critic harness, trains its model on grounded evidence, and then tests whether the harness can be simplified."
type: project
created: 2026-12-27
updated: 2026-12-27
depth: full
sources:
  - url: https://arxiv.org/html/2612.40984v1
    retrieved: 2026-12-27
---

# OneCritic

## Mechanism and evidence

[OneCritic](https://arxiv.org/html/2612.40984v1) (Fu et al., December 24) separates context extraction and routing, candidate-defect localization, specialist verification and rubric-based adjudication. A shared evidence record preserves the observed span, bounding boxes, objective observation, reason and severity (§§3–4). The authors report per-backbone harness evolution across 11 visual and 10 audio criteria, with 200 curated clips per criterion; mean visual F1 for Qwen-3.8-Flash rises from .709 to .803 (Table 3). Their evolution loop repeatedly gates edits on isolated evaluation clips (§5.2), so these are selected configurations rather than a prospective untouched test. In the separate Motion Stability experiment (Table 7, 200 clips), the mid-training Keye-Omni checkpoint scores .772 with the evolved harness and .708 direct. After RL training, the same heavy harness scores .842 and direct scores .743. Pruning the harness with the trained checkpoint reduces average tokens from 50k to 33k and calls from 8.4 to 5.5 while preserving reported .842 F1. This is a fixed-checkpoint comparison for one criterion, not proof of general non-inferiority or total training-cost savings. The authors report deployment in KlingAI evaluation and data-quality pipelines; occlusion and overlapping sounds remain limitations (§7).

## Engineering implications

The important comparison is the heavy and lean harness with identical trained weights, not a trained system versus an earlier untrained baseline. Compare [[projects/rsi-galaxy]], which deliberately trains a new student from evolved-harness trajectories, and [[concepts/improvement-lives-in-external-state]]. OneCritic makes the two changing variables explicit. An unchanged score can still hide changed detections, as [[concepts/preservation-aware-agent-improvement]] explains.

**Proposed test:** Freeze a set of labeled synthetic video inspection cases before touching a critic. Compare heavy and lean harnesses under old and new checkpoints; report per-defect gains/losses, spatial/temporal evidence match, cost including training and selection, and results on unseen clips. Do not infer that removing a check preserves coverage from rounded F1 alone.
