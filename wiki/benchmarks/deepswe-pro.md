---
uid: 5e05cdda-ba09-4cd8-8376-cb720df4c53e
title: "DeepSWE-Pro"
summary: "Coding benchmark with hidden requirements and selected tests of interactions between otherwise locally passing code changes."
type: benchmark
created: 2026-12-23
updated: 2026-12-23
depth: full
sources:
  - url: https://arxiv.org/html/2612.37611v1
    retrieved: 2026-12-23
---

# DeepSWE-Pro

## Scope and protocol

The December 22 preprint describes 227 tasks across 94 repositories and 22 programming languages, each with a pinned base and hidden isolated-container verifiers. The compared agents use mini-SWE-agent with a maximum of 1,000 steps and three hours per task. Full resolution requires all fail-to-pass and pass-to-pass checks; individual test coverage and complete resolution are different metrics.

## Evidence

The best strict pass@1 in the reported configurations is 113/227 (49.78%). Across 2,043 attempts, mean fail-to-pass coverage was 70.5% and the fraction passing the whole fail-to-pass set was 26.3% (§§4–5). Interaction analysis (§6.2.2) uses 16 selected comparisons and 121 eligible model-comparison pairs. Among 48 pairs from 26 unresolved submissions, three passed constituent tests but failed a joint check. A sqlite-utils submission passed 81 of 83 fail-to-pass tests yet failed the joint recovery check (§6.3). The hidden assertion is not available; these selected pairs are not independent and do not estimate prevalence.

## Interpretation and use

[[concepts/contracts-and-compositional-correctness]] distinguishes local and assembled acceptance. [[benchmarks/spec2repo]] likewise measures delivery beyond constituent successes, with a different task design. Neither comparison implies common failure rates. Test independent operations and their interactions, with the grader constructed separately from the candidate. Results are author-reported, not independently reproduced.
