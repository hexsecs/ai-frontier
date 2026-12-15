---
uid: ca45331e-28f9-46bc-8757-65afc5779fae
title: "EvidenceQuest"
summary: "A Portuguese web-agent benchmark compares frozen and live retrieval and audits deterministic answer grading."
type: benchmark
created: 2026-12-15
updated: 2026-12-15
depth: full
sources:
  - url: https://arxiv.org/html/2612.16826v1
    retrieved: 2026-12-15
---

# EvidenceQuest

## Instrument

[Corrêa and colleagues](https://arxiv.org/html/2612.16826v1) build 120 Brazilian Portuguese tasks around public evidence chains and filter with closed-book probes. A deterministic typed numeric grader is audited against human review: the authors report 99.0% agreement on 300 audited answers (§3.3). This is agreement on that sample, not proof that the grader transfers to open-ended synthesis. The frozen search snapshot stabilizes retrieval for the offline evaluation and the recorded traces support replay.

## Environment comparison

Ten models attempted the same tasks once in each environment. Five live runs met the study’s search-degradation criteria, which included rates of failed, empty, or judged irrelevant search results. Pooled accuracy across all ten models was 45.7% live and 48.9% local; the five runs with healthy search had pooled accuracy of 56.8% in both (§4.3; Appendix G). That equality is an aggregate, not equivalence for each task or model. A narrow language and source mix, numeric outcomes and saturation at the top bound the result.

## Engineering use

[[techniques/evaluation-and-simulation]] distinguishes a stable test instrument from field performance. Report offline capability and the live service outcome separately, logging search availability and relevance in the second arm. A frozen environment can expose a backend confounder; it cannot prove live reliability.
