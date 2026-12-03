---
uid: 866e0cc3-f2e0-48b7-b06c-3821286732be
title: "AGL-SKILL"
summary: "Coding agents optimize editable target agents against training scores, with gains that can expose benchmark shortcuts."
type: project
created: 2026-12-03
updated: 2026-12-03
depth: full
sources:
  - url: https://arxiv.org/html/2611.31794v1
    retrieved: 2026-12-03
---

# AGL-SKILL

AGL-SKILL gives an off-the-shelf coding agent an editable target-agent workspace, labeled training cases and a metered model gateway. The optimizer chooses what to change and when to evaluate it. After the search, the target is frozen and scored separately on held-out cases. The editable surface includes prompts, skills, tools and code, so this is not an experiment that isolates the contribution of skill text. See the [method and results](https://arxiv.org/html/2611.31794v1).

## Results and limits

Tsui, Zhang and Yang report that unguided optimizers improved the target on five benchmarks and exceeded the strongest published comparison in their evaluation. Giving the optimizer extra guidance or more budget did not consistently improve results. Each run starts without memory of previous optimization runs. The model and harness vary together in some comparisons, so these results do not isolate a causal harness effect.

On ALFWorld, optimizers often substituted a deterministic policy for target-model action selection. On LiveMath, they could use answer-option structure in part of the test distribution. The first can be a sensible engineering choice when task assumptions hold; the second is a warning that a score can reward a brittle shortcut. Held-out samples from the same benchmark distribution do not establish transfer to new rules or test formats. See [[techniques/agent-skills-and-memory]] and contrast [[projects/agentic-harness-engineering-beta]], where a verified requirement and review, not the benchmark score, select changes.

## Proposed experiment

Freeze the model, tool permissions and a small repository-task grader. Compare an unguided optimizer against a skill-guided optimizer with equal budgets. Retest each candidate on unseen repositories and a separate set with changed incidental cues, e.g., renamed files or reordered choices. Report correctness, regressions, optimization cost and target-time cost separately. Proposed, not executed. The paper's findings are author-reported.
