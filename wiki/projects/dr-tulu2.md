---
uid: 8a0e483b-0db6-4c33-804a-5cde679cfaaa
title: "DR Tulu 2"
summary: "Ai2’s open research agent measures transfer from simulated search training to three live-web evaluation settings."
type: project
created: 2026-12-07
updated: 2026-12-07
depth: brief
sources:
  - url: https://allenai.org/papers/dr-tulu2
    retrieved: 2026-12-07
  - url: https://allenai.org/blog/dr-tulu2
    retrieved: 2026-12-07
  - url: https://github.com/allenai/dr-tulu2
    retrieved: 2026-12-07
---

# DR Tulu 2

## Mechanism and evidence

DR-Anything builds research questions, grading criteria, and local search environments from document collections. The agent trains by searching those environments rather than exercising paid web search during each training interaction. The [paper](https://allenai.org/papers/dr-tulu2) and [implementation](https://github.com/allenai/dr-tulu2) describe the released project.

In the [matched live-search comparison](https://allenai.org/blog/dr-tulu2) at 200 updates, simulation-trained agents averaged 38.2 versus 35.4 for live-search-trained agents across three live-web benchmarks. The authors used the same training questions in the comparison. That is evidence of transfer under those settings, not a guarantee for unrestricted search, long-form reports, different retrievers, or new domains. No independent replication is claimed here.

[[techniques/evaluation-and-simulation]] distinguishes transfer tests from simulated-only evaluation; [[topics/verification-and-evaluation]] situates this as a reading on experimental controls.
