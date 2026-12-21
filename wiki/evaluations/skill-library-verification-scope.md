---
uid: 375c3a59-0526-4969-83b3-77862838136c
title: "When Skill Libraries Help Coding Agents"
summary: "A 54-setting study distinguishes skill discovery, adherence and verification scope from accepted solutions."
type: evaluation
created: 2026-12-21
updated: 2026-12-21
depth: deep
sources:
  - url: https://arxiv.org/html/2612.26833v1
    retrieved: 2026-12-21
---

# When Skill Libraries Help Coding Agents

## What the study measured

[When Skill Libraries Help Coding Agents](https://arxiv.org/html/2612.26833v1) separates whether an agent finds the relevant instructions, follows them, and actually checks the task requirements. The authors observed statistically significant resolution gains in nine of 54 deployment settings. In the targeted changes, stronger routing or adherence changed behavior without significant resolution gains; the verification-scope variant improved SWE-bench Pro resolution by 11.3 percentage points over the original library (§VII). The associations across configurations are not causal, and this was not repeated-run evidence for arbitrary libraries.

## Interpretation

The comparison spans three libraries, three models, two harnesses and three benchmarks. In the paper's discussion, the configurations satisfying all three diagnostic conditions came from SWE-bench Verified, so the association may partly reflect benchmark differences. The verification-scope modification tracks grading requirements through implementation and checks; these grading targets are easier to obtain in a benchmark than in real work. In practice, draw them from independent acceptance criteria rather than the candidate patch. Compare [[evaluations/coding-agent-process-rule-transfer]]: rule adherence can be useful to measure even when it is not sufficient for a correct patch.

## Practical test

Use the same model, harness and task set for two runs. In the second, make the skill check each acceptance requirement explicitly. Count complete solutions, newly rescued and newly broken tasks, and run cost, not just skill calls.
