---
uid: baddda33-2b5d-41dd-827e-a5ebd93c90d0
title: "Vayl: typed write-time memory reconciliation"
summary: "Separates model extraction and deterministic slot reconciliation, measuring loss of valid values and retention of expired ones."
type: project
created: 2026-12-31
updated: 2026-12-31
depth: full
sources:
  - url: https://arxiv.org/html/2612.46553v1
    retrieved: 2026-12-31
---

# Vayl: typed write-time memory reconciliation

## Mechanism and evidence

Chauhan and Baktash's [December 29 study](https://arxiv.org/html/2612.46553v1) uses Vayl to isolate the consequences of changing a memory schema while retaining the write rule. A subject and scope identify a slot. The proposed operation and temporal classification come from an extractor; code resolves aliases, applies replacement or coexistence rules and retains historical assertions (§2). It can hold uncertain proposals rather than accepting them as present facts. Optional extra verification passes were disabled in all reported experiments.

Table 3 evaluates three extractors on constructed ten-user conversations repeated three times (180 valid list values per condition). With no declarations, names alone, and full declarations including aliases and multiplicity, the fractions of valid items lost are 6.1/16.7/0% (Haiku 5.5), 0.6/38.3/0% (Sonnet 5.6), and 31.7/82.2/1.7% (Qwen3.5-9B). On StaleBench, the same relation may be singular for one entity and plural for another. Marking every slot plural preserves 97.6–99.4% of ended values across the two Claude models' subgroups, and initially only 1.1–4.2% of Qwen's writes use the declared keys under the named/list settings (Table 4). A repair selected on 200 facts and tested on 200 disjoint facts allows recent plain contradictions to resolve outside gated slots and maps owner-prefixed keys. For Haiku with no declaration, single-current-value loss falls from 47% to 3%, but 40.2% of ended values remain active (Table 6). All other results precede the repair.

These are stored-state scores, not downstream answer accuracy, authorization, clinical safety or production durability. Replayed alternative write rules reuse previously generated extraction replies rather than re-running agents with their changed histories.

## Engineering implications

[[techniques/agent-skills-and-memory]] distinguishes authoritative updates from retrieval. A key collision is useful only when scope and cardinality are correct: a successful normalization can accidentally collapse different valid items. [[techniques/gated-admission-and-revalidation]] addresses applicability of retained guidance; neither a current-value rule nor timestamp alone authorizes tool use.

**Proposed test:** Replay authorized synthetic profile changes, plural preferences, time-qualified statements and scoped exceptions under fixed extraction and retrieval settings. Score key adoption, pending conflicts, valid item loss and stale item retention separately, then evaluate subsequent answers. Never use the latest-message rule as a permission override.
