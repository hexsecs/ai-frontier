---
uid: a3b80920-6e76-42c4-8d75-01e283d88e43
title: "Evidence retention under context compression"
summary: "An evaluation measures evidence survival separately from answers at matched approximate input savings."
type: evaluation
created: 2026-12-15
updated: 2026-12-15
depth: full
sources:
  - url: https://arxiv.org/html/2612.22551v1
    retrieved: 2026-12-15
---

# Evidence retention under context compression

## Mechanism and measurement

[Sokolov](https://arxiv.org/html/2612.22551v1) supplies each case with evidence phrases and required answer elements. The study counts phrase survival in the compressed material before the runner reads it; answer coverage and blinded judge scores are separate measurements. Its approximate text savings are not the runner’s billed tokens. Case-folded substring checks favor exact strings over equivalent paraphrases, while lexical answer coverage can give credit for generic overlapping words.

## Evidence and limits

Across 17 cases under the six methods run on every case in the compress-only comparison, the author reports Spearman −0.11 between approximate savings and verbatim retention (102 cells, §4.2 and Figure 3A). This is not a causal estimate or a universal relationship. A method’s behavior depends on where evidence sits and whether it carries markers or record structure. The main experiments feed compressed input into a one-turn runner; they do not measure full-session state recovery or interventions in live compaction.

## Use in engineering

[[techniques/agent-skills-and-memory]] separates stored information from information the agent can use. A team can hold the budget constant and test three outcomes: exact identifiers and values retained, meaning retained after paraphrase, and independent answer correctness. Include at least one mid-log failure that disappears if only the edges are kept.
