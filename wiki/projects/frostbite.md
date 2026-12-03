---
uid: c64317f9-9166-4002-8bc6-a521407054c7
title: "Frostbite"
summary: "Architect Labs reports an agent-assisted interaction-net processor design and modeled results against one conventional core."
type: project
created: 2026-12-03
updated: 2026-12-03
depth: brief
sources:
  - url: https://architectlabs.com/blog/frostbite
    retrieved: 2026-12-03
---

# Frostbite

[Architect Labs, November 18, 2026, “RTL and alignment” and “Results”](https://architectlabs.com/blog/frostbite). **Evidence:** vendor-reported pre-silicon results.

## Architecture

Programs are represented as graphs; interacting nodes reduce through local rewrites. The vendor reports using agents to explore architecture and co-design the instruction set and implementation. The intended benefit is exposing more independent work for execution, but moving and scheduling graph data has hardware cost. The report also describes model estimates diverging from later implementation estimates, a reminder that early simulation is not a final signoff.

## Comparison and limits

The reported 4.59× geometric-mean performance per watt combines ten search workloads and 15 held-out workloads; the holdout-only value is 3.83×. The reference is a selected superscalar in-order CPU core, not the range of commercial CPUs. The vendor compared modeled hardware under its stated assumptions; the result is not measured on a fabricated Frostbite chip. [[concepts/comparator-construction-shapes-margins]] explains why workload selection and matched resource conditions matter. See [[briefings/2026/12/2026-12-02]].
