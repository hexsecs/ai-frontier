---
uid: 31c70229-3b76-472c-992e-a444cbb7df13
title: "MGMem"
summary: "MGMem links mentions across source dialogue turns without generative re-indexing, preserving a route back to the original wording."
type: project
created: 2026-12-03
updated: 2026-12-03
depth: full
sources:
  - url: https://arxiv.org/html/2611.33174v1
    retrieved: 2026-12-03
---

# MGMem

## Mechanism

It splits dialogues into episodes, connects recurring surface mentions in an incidence graph, and resolves query subjects through exact matches, local graph bridges and then broader graph bridges. It retrieves original episodes instead of generating a replacement history during indexing. A separate reader still generates answers. [MGMem, §§3.3–3.5, 4.2 and appendix G](https://arxiv.org/html/2611.33174v1)

## Evidence and limits

The author's reported LongMemEval-S overall accuracy is 72.60%, compared with 74.60% for BM25 and 73.80% for Hybrid in the local comparisons. The transfer result is a useful counterexample to assuming better traceability produces better answers. Surface recurrence can fail when the same person or event is paraphrased or named differently; provenance identifies the source, not its truth. Evidence is author-reported and was not independently reproduced. See [[techniques/artifact-and-claim-provenance]] for the broader distinction.

## Proposed experiment

Compare graph retrieval with BM25 on synthetic project decision logs that deliberately vary aliases and time references. Measure attribution to exact turns, first-result evidence recall and reader accuracy separately; keep the reader fixed. Proposed, not executed.
