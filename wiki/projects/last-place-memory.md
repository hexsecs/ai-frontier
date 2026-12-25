---
uid: 53e4f009-c3e0-4b5c-8ebd-ee0837cbaf5d
title: "Last-place memory"
summary: "Preserves visible-test acceptance and budgets the conditional loss of memory-assisted retries."
type: project
created: 2026-12-25
updated: 2026-12-25
depth: full
sources:
  - url: https://arxiv.org/html/2612.41406v1
    retrieved: 2026-12-25
---

# Last-place memory

## Mechanism and evidence

Mehmet Iscan's December 24 [preprint](https://arxiv.org/html/2612.41406v1) tries ordinary solutions without memory first. Only after visible tests reject the baseline does retrieval supply a record in a fresh context; the new answer is retained only if it passes. A prepaid account reserves maximum cost and harm until assessment. On 61 failed MBPP+ functions, Qwen3.5-4B gained 0.461 solved functions per failure versus a second retry (95% CI 0.346–0.576), using records constructed from the actual repair (§3.3). Diagnosis-only records gave Qwen2.5-1.5B no significant gain. In §3.5 replay with overfitting records, maximum observed net loss versus one retry per issue was 4.0 solved issues with a budget of 5, versus 30.8 without the account. Mean reward versus stopping increased with accounting in that setting but still trailed a memory-free retry. These are author-reported offline function tasks, with no tools, and replay from 16 selected HumanEvalFix failures; a passing visible test may still accept a wrong answer. The formal bound requires correct assessments, bounded cost and harm, and issue independence for the comparison to the original memory-free agent.

## Engineering implications

A last-place policy constrains when a record influences a candidate, rather than predicting which memory is trustworthy. Compare [[projects/dual-polarity-memory]], which learns from local outcomes; the two mechanisms are not interchangeable. Even the last-place rule cannot prevent errors that accepted visible tests miss. See [[concepts/preservation-aware-agent-improvement]].

**Proposed test:** Freeze the original accepted patch and compare stopping, equal-budget ordinary retry, and memory retry on held-out independent tasks. Reserve the maximum reviewable loss before retrying; score hidden-test regressions, costs and delayed assessment separately.
