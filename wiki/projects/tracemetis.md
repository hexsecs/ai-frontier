---
uid: d01a44ee-4a2d-4f1e-b037-0dc03ec18cbc
title: "TraceMetis"
summary: "A goal-based view of long agent runs that preserves anchors to their chronological source events."
type: project
created: 2026-12-11
updated: 2026-12-11
depth: full
sources:
  - url: https://arxiv.org/html/2612.05953v1
    retrieved: 2026-12-11
---

# TraceMetis

## Evidence view

[TraceMetis v1](https://arxiv.org/html/2612.05953v1) reorganizes interleaving action logs by inferred goals and subgoals. The model can revise its interpretation after seeing later events. Programmatic checks validate edits to the representation, and viewers can follow a summarized item back to the raw trace. The goal tree supplements chronological evidence; it does not replace it.

## What was evaluated

In §6.2 and Figure 12, the authors report that 14 agent users reviewed paired trees on 142 of their own sessions, rating 78.7% of the examined trees helpful. This is a user judgment about comprehensibility, not ground truth for inferred intent or proof that a side effect was authorized or persisted. See [[techniques/artifact-and-claim-provenance]].

**Proposed test:** Show independent reviewers the same cleared support trace as either a timeline or a goal outline plus raw links. Ask them to find a failed operation and identify the event supporting an outcome, then score time and correctness separately.
