---
uid: e11a9906-ca1d-4dd3-8ab4-5a6a61f90151
title: "Sakana Code"
summary: "An open coding harness exposes replaceable components and reports matched-model comparisons across three harnesses."
type: project
created: 2026-12-17
updated: 2026-12-17
depth: full
sources:
  - url: https://sakana.ai/sakana-code-release/
    retrieved: 2026-12-17
---

# Sakana Code

## Mechanism

[Sakana AI's announcement](https://sakana.ai/sakana-code-release/) describes an Apache-2.0 engine and CLI with replaceable control loop, tools, middleware and interface, including a WebAssembly middleware option. The release pairs this harness with Fugu Max v2 but the harness and the model service are separate artifacts.

## Evidence and limits

With Fugu Max v2 at xhigh, the vendor reports five-benchmark means of 75.4% for Sakana Code, 72.5% for Codex and 73.4% for Pi. For the same model at high effort the first two are 72.1% and 72.2%. The release notes say the five suites span 1,120 tasks and 3,112 trials per harness and effort setting. SWE-PolyBench Verified is excluded from the mean because network isolation differed and some runs encountered reference fixes. The results do not isolate the effect of any individual middleware component.

## Engineering use

[[evaluations/harnesstax]] similarly treats the harness as an experimental variable. Compare configurations under matched network, tool and effort constraints; report disagreement by task and keep token-priced cost separate from accuracy. Compare license and deployment terms separately for each component.
