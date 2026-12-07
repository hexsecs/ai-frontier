---
uid: 12a063fd-a41e-4c22-b52c-e1e82be8c53f
title: "TensorLean"
summary: "Formal GPU kernel verification separates analysis support from proofs of correctness, races, termination, and numerical tolerance."
type: project
created: 2026-12-07
updated: 2026-12-07
depth: brief
sources:
  - url: https://arxiv.org/html/2612.05654v1
    retrieved: 2026-12-07
---

# TensorLean

## Verification scope

The [TensorLean preprint](https://arxiv.org/html/2612.05654v1) uses tensor-level specifications to express correctness obligations across compiled GPU kernel instances. Section 6.1 reports 2,078 instances across fixed snapshots of FlashAttention, DeepGEMM, and Liger Kernel; 2,068 are supported and 1,180 were verified across all four properties. Support does not mean proof discharge.

The authors state assumptions about the tensor specification, launch preconditions, the instruction semantics, the compiler and hardware, and the verification stack. Treat the result as scoped to those contracts, not as a certificate for an entire AI system. This adjacent infrastructure study illustrates [[techniques/verification-and-evidence]] and supports the [[topics/verification-and-evaluation]] reading path.
