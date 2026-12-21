---
uid: 57a562ab-9d7d-4ad4-a27b-5a09369475ce
title: "Production CFD Port with Bitwise Validation"
summary: "A Fortran-to-C++ case shows how changing the grid and process count exposed errors missed by the initial numerical oracle."
type: case-study
created: 2026-12-21
updated: 2026-12-21
depth: deep
sources:
  - url: https://arxiv.org/html/2612.30539v1
    retrieved: 2026-12-21
---

# Production CFD Port with Bitwise Validation

## What the study measured

A [Kyoto University case study](https://arxiv.org/html/2612.30539v1) describes using OpenCode and a self-hosted DeepSeek-family model to translate to C++ the routines reachable under one simulation configuration. The roughly 110,000 lines describe the full Fortran input tree, including unused legacy code, not the subset translated (§3.2). The team recorded 18 active days and 865 human instructions, with about 7.0 billion of 7.2 billion counted tokens served from cache. Initial agent-chosen tests agreed bit for bit on a small grid; varying the grid and MPI process count exposed discrepancies. After agent fixes, human-run validation found bitwise agreement on examined AArch64 outputs under the reported configurations; on x86-64, matching one matrix multiplication path required reuse of the Fortran runtime routine (§§4.1–4.3). This is an author-reported case, not unattended portability or a speedup against a human team.

## Interpretation

The paper's §4.2 describes an initial 16³ grid, eight MPI processes and 20 steps. Holding grid and process count fixed extended agreement to 1,000 steps; using 32³ and 12 processes exposed disagreement after 25 steps. A missing halo exchange and a subtraction with reversed operands were among the diagnosed issues. Bitwise comparison made even very small differences investigable, but is not a proof of scientific correctness: the source implementation may also be wrong, and library or architecture changes can alter floating-point order. Keep a [[techniques/verification-and-evidence|verification matrix]] with tested and untested regimes.

## Practical test

Before porting a numerical kernel, freeze a small acceptance matrix including representative sizes, process counts and architectures, plus an independent comparison script. Inspect the first divergent step before loosening a tolerance.
