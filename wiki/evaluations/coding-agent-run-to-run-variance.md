---
uid: 72d105ee-67e7-43d5-9ff1-f8e6669ea1e4
title: "Coding-agent run-to-run variance audit"
summary: "Measures repeated-run coverage, restart policies, test-free candidate selection and diversity using public leaderboard trajectories."
type: evaluation
created: 2026-12-31
updated: 2026-12-31
depth: full
sources:
  - url: https://arxiv.org/html/2612.47484v1
    retrieved: 2026-12-31
---

# Coding-agent run-to-run variance audit

## Mechanism and evidence

Milad Shabani's [December 27 analysis](https://arxiv.org/html/2612.47484v1) groups repeated public leaderboard attempts by configuration and task, using hidden-test labels. Table 1 includes 3,509 Python SWE-rebench pairs, 1,776 multilingual pairs and 5,674 Terminal-Bench 2.0 pairs, each with five trials. Mixed success and failure occur in 30.6%, 35.6% and 28.4% respectively. The pass@1 to pass@5 gap is 14.8, 17.6 and 12.7 percentage points. The study treats pass@5 as an oracle coverage bound, not a deployable selection result.

With offline resampling of those five runs and budgets measured in tool calls or execution time, blind fixed and Luby cutoffs do not outperform allowing progress with crash retry and keeping the last crashed patch (Table 2). The replay cannot sample trajectories not in the observed set. In test-free selection, larger-patch heuristics recover 14% of the Python and 11% of the multilingual oracle gap; Claude Sonnet 5.5 recovers 49% and 39%, GPT-6.2 44% and 49% (Table 5). The judges see issue text and candidate patches, not hidden tests. A pre-task-release Opus 4.5 judge recovers 26% in both sets. Differences in model strength, possible training exposure, truncation and candidate-order sensitivity prevent attributing the newer judges' advantage solely to reasoning. Five runs plus judging are matched or beaten in reported cost/success by one run of another configuration for 16 of 20 Python configurations with costs (§6).

The additive difficulty/strength model overpredicts coverage of repeated same-configuration runs by 6–8 points, while mixed-configuration coverage agrees more closely (Table 7). Mixing changes the agent, and the audit cannot distinguish task-specific success rates from dependent runs. It measures oracle coverage, not selection utility.

## Engineering implications

[[projects/swe-xplorer]] uses in-search reconciliation and tournament selection. This separate audit shows why a larger pool must be evaluated against a practical selector and total cost. [[concepts/preservation-aware-agent-improvement]] requires repeated unchanged runs before assigning credit to a repair.

**Proposed test:** On frozen tasks record same-agent and mixed-agent attempts at matched total spend, independent oracle coverage and selected results. Compare test-free reviewers with executable acceptance, separating candidate cost and review cost. Preserve partial artifacts when a genuine crash occurs.
