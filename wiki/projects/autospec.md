---
uid: 47267bcd-88a9-4380-803b-cc02b580f3f2
title: "AutoSpec"
summary: "AutoSpec isolates proof generation for existing Rust programs with a Rust-to-Lean pipeline and explicitly changed numeric semantics."
type: project
created: 2026-12-03
updated: 2026-12-03
depth: full
sources:
  - url: https://arxiv.org/html/2611.37395v1
    retrieved: 2026-12-03
---

# AutoSpec

## Mechanism

It supplies existing Rust implementations, mechanically lowers them through Charon/Aeneas, and pairs the resulting Lean programs with manually written specifications. Numeric retargeting and term simplification expose abstractions that existing Mathlib lemmas can address. [AutoSpec, §§3.1–3.2 and 4.3](https://arxiv.org/html/2611.37395v1)

## Evidence and limits

The authors report evaluating eight coding agents on 159 testcases across nine algorithmic domains. Their analysis identifies loops, recursion and navigation of verification libraries as bottlenecks. Selected floating-point computations are represented by mathematical models rather than IEEE-754 executions; a proof of the retargeted term is not automatically a proof of the original machine arithmetic. Evidence is author-reported and was not independently reproduced. See [[concepts/scoped-assurance]] for the broader distinction.

## Proposed experiment

Compare proof completion on a small suite of Rust arithmetic routines twice: once under an explicitly stated mathematical abstraction and once under a bounded machine model. Keep the specification and model constant within each comparison and separately record proof success, the modeled semantics, and uncovered execution cases. Proposed, not executed.
