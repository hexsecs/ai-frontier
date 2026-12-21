---
uid: 92d9eb92-e17b-458d-bb66-3d3cd6689adc
title: "SWE-sweep-GUI"
summary: "A black-box benchmark measures what coding agents discover in Linux desktop applications without source access."
type: benchmark
created: 2026-12-21
updated: 2026-12-21
depth: deep
sources:
  - url: https://arxiv.org/html/2612.23840v1
    retrieved: 2026-12-21
---

# SWE-sweep-GUI

## What the study measured

[SWE-sweep-GUI](https://arxiv.org/html/2612.23840v1) assesses bug discovery with only the Linux desktop application and manual, not its source. Each configuration ran all 110 applications with up to six hours per application. Against 2,312 historical reference bugs, the strongest of 21 reported configurations found 13.06% of the references (§3.2, Table 2). The strongest configuration did better on bugs annotated as requiring data verification than on those requiring GUI control or visual/audio perception (§3.3). These are capability-associated subsets, not isolated interventions. The denominator is a curated historical set, not all defects, and this is not an estimate for human QA or for agents with source access.

## Interpretation

The benchmark tests discovery rather than handing the agent a known issue and asking it to patch. The union over all 21 configurations covered about 22% of the reference bugs (§3.2). That union aggregates separate runs; it is not a fixed-budget ensemble result. Use [[concepts/protocol-relative-scores]] when comparing this figure with patching or scripted GUI benchmarks: access to source, task scope, and scoring differ.

## Practical test

For a known version of an internal desktop app, seed a small set of functional defects and grade repeatable repros. Report file/data failures separately from display-only failures and retain screenshots or captures as evidence.
