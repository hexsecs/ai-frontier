---
uid: 5306b954-e635-4e5f-9075-be42ba266a79
title: "Dual-Polarity Memory"
summary: "DualPM maintains separate stores of procedural lessons derived from local successes and failures."
type: project
created: 2026-12-03
updated: 2026-12-03
depth: full
sources:
  - url: https://arxiv.org/html/2611.33612v1
    retrieved: 2026-12-03
---

# Dual-Polarity Memory

## Mechanism

It reflects on completed multi-step traces, writes lessons from successes and failures within the same trace, and periodically consolidates the two pools under a fixed capacity. The maintained guidance is supplied without query-time retrieval. In the online evaluation, tasks are assessed before their experience can inform later ones. [Dual-Polarity Memory, §§2, 3.1–3.2 and Limitations](https://arxiv.org/html/2611.33612v1)

## Evidence and limits

The authors report that failure-derived guidance broadened task coverage and success-derived guidance improved efficiency in their evaluation; the combined condition brought both benefits. This is not a guarantee under a different task mix, capacity budget or quality of reflection. Local failure is not equivalent to an unsuccessful episode. Evidence is author-reported and was not independently reproduced. See [[techniques/agent-skills-and-memory]] for the broader distinction.

## Proposed experiment

On recorded benign repository tasks, compare no memory, success only, failure only and both. Keep task order, prompt budget and verifier fixed; score first-time completion, repeat-task efficiency, negative transfer and whether consolidation drops necessary boundary cases. Proposed, not executed.
