---
uid: 2373b64c-cd9a-40db-a816-c8aee22104a8
title: "Verification Loops in Agentic Workflows"
summary: "Formal conditions characterize when local verifier/repair loops preserve or improve end-to-end correctness."
type: evaluation
created: 2026-12-22
updated: 2026-12-22
depth: full
sources:
  - url: https://arxiv.org/html/2612.35337v1
    retrieved: 2026-12-22
---

# Verification Loops in Agentic Workflows

## Evidence

The [Verification Loops study](https://arxiv.org/html/2612.35337v1) (December 21) models each workflow step's correctness as binary. Under its stated assumptions, a chain can safely combine locally non-harmful loops relative to one-pass execution if downstream conditional correctness is monotone and loop rates do not vary with input correctness; for a general DAG, local non-harm must hold under every parent-correctness configuration. Even when the guarantee holds, adding a second loop may reduce accuracy relative to using the first alone (Example 2). The paper reports Lean checks of central formal results under those assumptions; that is not a certificate of a deployed agent's rates.

## Limits and interpretation

This is a conditional mathematical guarantee, not a general law of retries. Example 2 illustrates interference: both loops together improve on the one-pass baseline yet perform worse than just the upstream loop. The model uses fixed conditional mechanisms; pooled gains can mask harm across task types (§§4–5). A real deployment must estimate fix/break rates and dependencies for its own workload and budget; the paper's formal artifact does not establish those empirical preconditions. Related: [[techniques/adaptive-recovery]].

## Practical experiment

On a fixed workflow, log corrections of initially wrong outputs and regressions of initially right ones, separately by task type and upstream state. With held-out end-to-end grading, compare one pass, each loop alone, and both loops together.
