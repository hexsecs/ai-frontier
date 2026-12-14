---
uid: 92adb27a-652b-4f66-b9f4-55db4ee9d962
title: "Reusable Partial-Order Skills"
summary: "Trace-derived precedence graphs can support reusable execution; the measured online savings are for an entire composite executor."
type: evaluation
created: 2026-12-14
updated: 2026-12-14
depth: full
sources:
  - url: https://arxiv.org/html/2612.17451v1
    retrieved: 2026-12-14
---

# Reusable Partial-Order Skills

## Mechanism

Li and colleagues learn where a skill starts and ends, which skill is being used, and which labeled actions must precede others. The canonical action dictionary and number of skills are supplied. A skill instance has its own validity state: repeating an upstream action may invalidate downstream outputs and trigger repair, while the reusable precedence graph stays acyclic. This separates the serial order observed in one run from dependencies that must hold across valid runs.

## What the evaluation establishes

In [sections 5.3–5.4 and Appendix G](https://arxiv.org/html/2612.17451v1), on 120 paired synthetic Retail tasks with fresh parameters from 23 known families, both arms used qwen3.8-flash with identical requests, tools and initial state. The composite executor used 86.97% fewer online tokens. It recorded 120/120 strict successes versus 103/120 for the stepwise agent; business completion was 120/120 versus 119/120. Strict success also checked final responses, policy and required evidence. The authors report meeting a prespecified five-percentage-point non-inferiority margin under their task-parameter assumptions.

The executor combined the learned library with 14 prepared API templates, business prerequisites and policy checks. The comparison does not isolate the library, estimate offline setup cost, or test new task families. Simple sequence baselines also scored lower negative log likelihood on the separate 20-trace Retail prediction test; that does not assess whether their representation supports dependency-aware scheduling.

## Engineering implication

[[techniques/agent-skills-and-memory]] distinguishes procedural knowledge from retrieving prior text. Here the useful artifact is a graph with explicit conditions for reusing or invalidating outputs. Compare a learned graph with a manually specified graph using identical templates and fallback. Test a changed upstream result and a new task family, recording stale downstream effects, acceptance and cost separately. This is a proposed test, not a reproduced benchmark.
