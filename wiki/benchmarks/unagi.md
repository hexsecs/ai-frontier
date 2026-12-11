---
uid: 75e727aa-9256-4830-bb94-d3d7e0ae743a
title: "UNAGI"
summary: "A test-verified methodology for separating developer output and supervision load in concurrent agentic coding."
type: benchmark
created: 2026-12-11
updated: 2026-12-11
depth: full
sources:
  - url: https://arxiv.org/html/2612.16094v1
    retrieved: 2026-12-11
---

# UNAGI

## Measurement protocol
[Savelieva and colleagues' December 10 preprint](https://arxiv.org/html/2612.16094v1) pairs executable progress milestones with self-reported control, demand and ability to keep track. It distinguishes taking on more tasks from accomplishing more per productive task. The demonstration asked 24 participants to use concurrent coding sessions on short, bounded Python tasks.

## Evidence boundary
Sections V and VI report a median perceived sustainable limit of three sessions among the 19 giving an exact numeric answer. Mean reported lost-track ratings rose from 1.29 at one available session to 5.38 at ten. This is a short-session observation, not a threshold for safe work. Each load used a different task bundle, and three sessions were always the warm-up. Those conditions do not isolate a causal effect of load; a higher milestone score also does not establish stronger production quality.

This is human supervision capacity rather than independent agents sharing candidates, as in [[evaluations/agent-swarm-visibility]]. Both make it worth logging who saw which state, but the experiments answer different questions.

**Proposed test:** Counterbalance matched, solvable code tasks across agent loads and put practice before measured blocks. Log unstarted tasks, interventions, independently verified milestones, defects after handoff and the operator's sense of control.
