---
uid: d68e76c1-eeb5-4b61-8351-367b4cdf1ae0
title: "SearchEvo"
summary: "A research-agent harness optimizer that locks the evaluator and edits one execution layer at a time."
type: project
created: 2026-12-11
updated: 2026-12-11
depth: full
sources:
  - url: https://arxiv.org/html/2612.15230v1
    retrieved: 2026-12-11
---

# SearchEvo

## Mechanism
[Liu and colleagues' December 9 preprint](https://arxiv.org/html/2612.15230v1) splits the search agent into a fixed sandbox, gateway and judge, and four editable layers: retrieval tools, evidence memory, loop control and planning. An optimizer diagnoses execution traces on practice tasks and proposes a single-layer edit; evaluation and candidate admission are separate from the search model, whose weights stay fixed.

## What the results show
Figure 7 reports about 2.7–3.5 web operations per DRACO tool call after batching, versus one before, across the model scales tested. For DeepSeek-V4.1-Flash-1017 on WideSearch, estimated execution-time API cost fell 57% while Item F1 rose 7.7 percentage points in the authors' comparison (section 5.3). The API estimate includes auxiliary extraction calls and uses published prices. It is a task-run estimate, not a bill for building and selecting the harness. A call can contain multiple operations, so log both the interface event and the underlying work.

## Transfer and limits
Practicing on one set and keeping blind evaluation separate tests the tuned workflow, not an independent replication. Judge choice matters: the authors report the controlled comparisons and the separate frontier comparison with different specified judges. In [[benchmarks/her-bench]] the transfer unit is a source paper; here the paper distinguishes blind tasks and transfer to an additional benchmark. These are different tests of [[concepts/preservation-aware-agent-improvement]], not interchangeable scores.

**Proposed test:** Change only retrieval batching against a frozen, authorized corpus. Compare tool calls, actual corpus operations, duplicate fetches, verified citations and acceptance on questions hidden from the editor.
