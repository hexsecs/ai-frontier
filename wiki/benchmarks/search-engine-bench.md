---
uid: 1deb2403-0047-42a8-b4e2-5716248b2556
title: "Search-Engine Bench"
summary: "Isolated evaluation of agent-built search pipelines on hidden queries under quality and resource constraints."
type: benchmark
created: 2026-12-11
updated: 2026-12-11
depth: full
sources:
  - url: https://arxiv.org/html/2612.16984v1
    retrieved: 2026-12-11
---

# Search-Engine Bench

## Measurement protocol
[Chen and colleagues' December 10 preprint](https://arxiv.org/html/2612.16984v1) defines 47 search-system tasks spanning retrieval pipelines, model adaptation and retrieval-augmented generation. Agents iterate on public validation data, then a separate container rebuilds or runs the declared deliverable on private queries. Runtime and compliance gates can zero a submission even when its isolated quality score would be nonzero. Some tasks reward resource savings only after meeting a quality floor.

## What to infer from a score
Section 2.3 defines the overall result as mean normalized utility, not the proportion of deployable systems. The 14 tested model-and-harness configurations ran once per task. Per-task uncertainty is not repeated-trial stability, and task and resource mix constrain the result. Some scores use deterministic outputs; open-ended answer and evidence tasks use rubric-based model judgments. An executable artifact is the start of acceptance, not the end.

[[benchmarks/spec2repo]] asks whether required behaviors compose into a complete delivery. Search-Engine Bench separately asks how well a valid artifact serves hidden queries under limits, a continuous endpoint that should not be collapsed into the same percentage.

**Proposed test:** For an internal document-search system, freeze a clean build and use unseen queries. Require correctness on must-have filters, then report retrieval quality, p95 latency and memory rather than allowing one aggregate to hide a broken filter.
