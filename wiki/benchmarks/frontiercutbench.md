---
uid: df8d16f5-020d-4b1d-acd7-c9fd5b8cce78
title: "FrontierCutBench"
summary: "A 225-task video benchmark checks real deliverables and uses different grading methods for deterministic and open-ended work."
type: benchmark
created: 2026-12-20
updated: 2026-12-20
depth: full
sources:
  - url: https://arxiv.org/html/2612.29424v1
    retrieved: 2026-12-20
---

# FrontierCutBench

## Protocol

[Liu et al.](https://arxiv.org/html/2612.29424v1) compare 13 systems on 225 tasks spanning nine editing categories. Systems receive the same public briefs and source media. Outputs undergo automated stream and full-decode checks. The deterministic tier does not use a model judge; the other two tiers combine programmatic checks with blinded audiovisual judging.

## Evidence and limits

Table 2 uses a nine-category macro-average on a 0–100 scale. Manus 2.0 in its native app scores 56.82 and GPT-6.3 Astra in Codex 56.79. That near tie is descriptive. Different pairs use different native harnesses, with at least one different effort setting to avoid timeouts; the experiment is not a controlled model-only comparison. Missing or invalid deliverables, refusal, failure and timeout receive zero. The overall figure therefore includes differences in a system's ability to deliver any valid artifact. For evaluation design, see [[techniques/evaluation-and-simulation]] and [[benchmarks/agent-arena-randomized-work]] for a complementary way to isolate components rather than compare bundled systems.
