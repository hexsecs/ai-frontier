---
uid: 27cbd7a6-2314-4bf6-8d4f-53fd672db706
title: "Multi-agent value and coordination"
summary: "Compare delegation by accepted output, information exchange and total resource cost under matched evaluation conditions."
type: evaluation
created: 2026-11-14
updated: 2027-01-02
depth: full
sources:
  - url: https://arxiv.org/html/2612.46738v1
    retrieved: 2027-01-02
  - url: https://arxiv.org/html/2611.37528v1
    retrieved: 2026-12-03
  - https://arxiv.org/html/2610.04672v2
  - https://arxiv.org/html/2610.07763v1
  - https://raw.githubusercontent.com/microsoft/Agensh/2dae4e14a653da48549fd9aa093f834841475d6c/README.md
  - https://raw.githubusercontent.com/compozy/compozy/8cbf8a5a4dcb343f349e2b47635a461bea0c9b24/CHANGELOG.md
---

# Multi-agent value and coordination

## The question

Delegation is useful when the integrated accepted output justifies its resource and coordination costs. More workers, better information exchange, broader task coverage and better conditional answer quality are different explanations. A useful comparison identifies which explanation the experiment can isolate.

## Evidence map

| Evidence | Question isolated | Boundary |
|---|---|---|
| [[projects/masbench]] | How protocol, memory and routing close deliberately distributed information gaps. | Partial-observability tasks and communication rules define what can be inferred. |
| [[projects/st-bench]] | Whether generated teams improve scientific task outcomes relative to a single-agent baseline, and at what cost. | Coverage and quality conditional on producing realistic output must be separated. |
| [[projects/agensh]] | How self-organized workers coordinate through shared workspace, messages and context. | A larger team can receive more aggregate compute even when wall-clock duration is fixed. |

Sources: [MASBench](https://arxiv.org/html/2610.04672v2), [ST-Bench](https://arxiv.org/html/2610.07763v1), [Agensh README](https://raw.githubusercontent.com/microsoft/Agensh/2dae4e14a653da48549fd9aa093f834841475d6c/README.md). The table is an analyst comparison, not a pooled empirical ranking.

## What the evidence does and does not support

MASBench constructs tasks where agents hold different information, allowing controlled study of collaboration mechanisms. That design differs from giving every worker the complete prompt. ST-Bench reports that much of the team advantage comes from producing realistic numerical outputs on more queries, while conditional numerical quality is comparable to its baseline. It also reports additional inference-time cost and variation across configurations. Consequently, “more successful tasks” does not by itself show that every completed answer improved.

Agensh documents asynchronous cooperation through a Git workspace, messages and shared context. Its architecture is relevant to integration, but its worker count alone cannot establish cost efficiency. No result here establishes a universal best team size. [[concepts/protocol-relative-scores]] and [[concepts/comparator-construction-shapes-margins]] explain why budgets and baseline construction must remain visible.

The shared construction benchmark [[benchmarks/mas-world]] ([Table 5](https://arxiv.org/html/2612.46738v1)) separates equal time from equal feedback rounds: across 213 model–blueprint pairs eight builders trail four on both fidelity metrics at two hours, but lead on view fidelity at matched rounds with a small block-fidelity change. The larger team has more action slots even when rounds match. Surface-only reconstruction scores 100% view fidelity but 44.96% mean block fidelity. Record per-worker feedback cycles, critical-path wait and completed artifact properties in addition to total actions or visual progress. The synchronous game harness is not a causal estimate of message sharing alone, nor a ranking of software-agent team sizes.

[[projects/workflowarena]] adds a distinct instrument for authored worker workflows; [[projects/tandembench]] examines coordination-plan selection; [[projects/geofaham]] supplies artifact-centric coordination in another domain. Consult their canonical records for source-specific evidence; these are reading links, not additional results independently verified by this comparison.

[[projects/coding-agents-zero-shot-coordinators]] ([preprint](https://arxiv.org/html/2611.37528v1)): Cross-play separates coordination with unfamiliar partners from performance with copies of the same policy. The coding-agent study reports different results on these measures in Hanabi, illustrating why a high self-play score does not certify interoperability. This is evidence from bounded games, not evidence about repository teamwork.

## Lifecycle conformance is a separate evaluation axis

A team can produce useful output on completed runs while stranding parents after cancellation or leaving authority behind after restart. [[projects/compozy]] documents fixes for precisely these lifecycle boundaries ([changelog](https://raw.githubusercontent.com/compozy/compozy/8cbf8a5a4dcb343f349e2b47635a461bea0c9b24/CHANGELOG.md)); that release evidence is not a team-quality benchmark or a measured failure distribution.

The existing accepted-output/cost comparison should therefore record termination, orphaned work and permission violations as separate outcomes. [[concepts/agent-state-and-lifecycle]] defines the distinction, and [[experiments/lifecycle-authority-and-retention]] proposes controlled fault injection. Benchmark delegation quality, operational conformance and aggregate resource use separately; a strong final-output score does not erase a lifecycle violation.

## Proposed controlled experiment

Run fixed interdependent tasks with 1, 2, 4 and 8 workers under two separate conditions: fixed total token/spend budget, and fixed wall-clock budget with aggregate resource use recorded. Hold model, tools, input access and acceptance checker constant. Repeat tasks across seeds or run order. Record fully accepted deliverables, regressions, partial-information mistakes, conflicts, communication cost, total tokens and critical-path time. Separate coverage from quality conditional on completion, and include setup and integration overhead. Report per-task outcomes rather than only an average.

This protocol tests team value; it does not assume a favorable result. [[concepts/verified-completion-vs-apparent-success]] motivates independent integrated acceptance.

## Evidence status and reading path

Primary documents were read on November 14, 2026. Study outcomes remain author-reported; no benchmark or framework was executed here. Continue through [[topics/coordination-and-orchestration]] and [[techniques/multi-agent-orchestration]].
