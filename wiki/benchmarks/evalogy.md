---
uid: fdf84400-83b1-4733-96e2-c769d946d74f
title: "Evalogy: ontology-derived agent evaluation"
summary: "Derives deterministic probes from a reference ontology and measures which class-specific detections disappear under ablation."
type: benchmark
created: 2026-12-25
updated: 2026-12-25
depth: full
sources:
  - url: https://arxiv.org/html/2612.40776v1
    retrieved: 2026-12-25
---

# Evalogy: ontology-derived agent evaluation

## Mechanism and evidence

Festa and Cugliari's December 22 [preprint](https://arxiv.org/html/2612.40776v1) generates a synthetic enterprise and deterministic probes from a typed ontology of structure, behavior and governance. The 299-probe suite spans twelve families; one has only one probe, while link lookup has 115 (§X). In model-free ablations, 23 of 36 class-by-strategy comparisons lose significantly more detections than size-matched random removal (FDR 0.05); each removes probes for a rule the strategy ignores (§X-C). These are fixed strategies, not agent runs. In a separate preregistered five-model panel, supplying the ontology did not meet both the significance and five-point relevance thresholds. A scorer erroneously required reading an object record for a refusal settled by the rule alone; post-hoc rescoring shows 11.4–16.4-point improvements for three models, exploratory until replicated (§XI). The synthetic reference ontology is true by construction, not a verified representation of a real organization; errors it cannot express remain outside the derived suite.

## Engineering implications

Compare [[benchmarks/multiverse]], where a simulator's implemented endpoints delimit the state it can score. Evalogy explicitly derives tests from a reference ontology, which makes coverage loss measurable but not automatically exhaustive. Audit starvation additionally concerns which detected candidate failures actually receive inspection, rather than what the instrument can describe. See [[techniques/verification-and-evidence]].

**Proposed test:** Define explicit permission, temporal and lineage rules for one mock enterprise, derive separate probes and plant independent error classes. Remove one rule family, compare lost detections with size-matched removal, and freeze the corrected scoring contract before a new held-out run.
