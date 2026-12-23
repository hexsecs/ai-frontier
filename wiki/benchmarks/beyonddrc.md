---
uid: ed52525d-47c5-490a-9aea-ddee157cd0ff
title: "BeyondDRC"
summary: "Analog layout benchmark separates basic verification from five held-out physical stress checks against human reference layouts."
type: benchmark
created: 2026-12-22
updated: 2026-12-22
depth: full
sources:
  - url: https://arxiv.org/html/2612.35410v1
    retrieved: 2026-12-22
---

# BeyondDRC

## Evidence

[BeyondDRC](https://arxiv.org/html/2612.35410v1) (December 21) evaluates nine model configurations across 30 SKY130A analog circuits with a shared 180-minute per-run budget. Of 270 runs, 146 agent layouts passed the basic verification stage. The paper reports that 94.5% of those passing layouts trailed the human reference on at least one of five hidden physical stress tests; the share remained 45.9% on at least one of the other four tests when excluding via redundancy (Figure 1 and §4). Stress tests use first-order models, not measurements from fabricated silicon.

## Limits and interpretation

The second stage tests via redundancy, electromigration and three modeled electrical or process effects. In the reported comparison, hidden stress metrics reveal shortfalls invisible to the initial pass criteria. The study uses one open process family and 30 reference layouts; its stress checks are approximations rather than tapeout or foundry sign-off (§7 limitations). This complements [[case-studies/cfd-port-bitwise-validation]] without treating numerical equality and analog robustness as interchangeable outcomes.

## Practical experiment

For a non-safety-critical analog design benchmark, separate baseline rule/simulation checks from held-out physical stress tests. Evaluate guidelines against baseline, keep stress cases hidden during generation, and report pass rate and stress results among passing layouts as separate outcomes.
