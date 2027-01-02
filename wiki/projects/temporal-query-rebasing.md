---
uid: 41ce6e5a-7f7c-4e2f-8449-698abe5c88b5
title: "Temporal Query Rebasing"
summary: "Reformulates remaining historical queries relative to a state already recovered by the memory system."
type: project
created: 2027-01-02
updated: 2027-01-02
depth: full
sources:
  - url: https://arxiv.org/html/2612.45998v1
    retrieved: 2027-01-02
---

# Temporal Query Rebasing

## Mechanism

Jiayu Ying's [December 29 preprint](https://arxiv.org/html/2612.45998v1) separates a historical query into the sequence that defines an offset, the offset itself and the requested property. A source-specific parser selects only events that advance the relevant sequence, including repeated values, then reconstructs the target state from revisions, event prefixes or intervals. If the request counts back k events and retrieval has already traversed u events of that same sequence, the remaining offset is k minus u. The experiments focus on complete lookups: the reader is given the selected state and a query that asks for the property rather than the historical selection again. Expiry and other conditions that remain unresolved must still be evaluated (§3, Algorithm 1).

## Measured effects and bounds

On all 8,726 MINTEval questions, Qwen3-4B reports macro exact match of 55.98% on Git Commits, 43.00% on Wiki Revisions and 89.79% on bAbI (Table 1). The best listed baseline scores are 49.70%, 36.30% and 68.60%, respectively, but the baseline results come from the dataset paper with different answering configurations. More diagnostic is the within-model comparison: with the same retrieved evidence on 602 Git History questions, Qwen3-4B scores 62.46% with the original question plus an explicit completion reminder and 75.25% with rebasing; the 12.79-point increase has a paired 95% session-bootstrap interval of 8.37–17.55 points (Table 2). In the factorial Table 3, original-retrieval excerpts held fixed yield 62.29% with the original reader question and 74.92% with the rebased reader question. Rebasing only retrieval produces a much smaller average gain. The source-specific parser and complete lookup are important assumptions, and the study does not quantify confidence in ambiguous real-world temporal parsing. Results are author-reported.

## Engineering implications

Unlike [[projects/vayl]], which reconciles stored slot values at write time, rebasing changes the reader's remaining task after a verified lookup. [[techniques/agent-skills-and-memory]] separates evidence availability from effective use. Use a state identifier and evidence receipt to record resolved operations; never remove an unresolved condition or reinterpret historical access as current permission.

**Proposed test:** Freeze a history with repeated updates, coexisting values, expired facts and interleaved entities. Use identical retrieved evidence and model, compare original question, completion reminder and rebasing, then inject an ambiguous or incomplete lookup and require abstention or the remaining offset instead of silently stripping it.
