---
uid: ca083961-dbb6-4a62-b5cb-657e0e19f1c9
title: "CodingDINO"
summary: "A visual coding agent writes, renders, inspects, and revises executable representations; ablations separate training from feedback."
type: project
created: 2026-12-07
updated: 2026-12-07
depth: brief
sources:
  - url: https://arxiv.org/html/2611.40817v1
    retrieved: 2026-12-07
  - url: https://github.com/Skywalker-yqz/CodingDINO
    retrieved: 2026-12-07
---

# CodingDINO

## Separate trained capability from inference-time feedback

The [preprint](https://arxiv.org/html/2611.40817v1) uses render feedback and execution diagnostics to train a model to reconstruct visual inputs as editable programs. The [project repository](https://github.com/Skywalker-yqz/CodingDINO) is linked by the authors. Its experimental design compares unmodified weights inside the harness, trained weights in a single pass, and trained weights with a render-and-revise loop.

On AnimWeb-Bench the authors report a motion velocity score of 0.241 for the trained single-pass mode and 0.371 for multi-turn revision. Inspect static appearance and motion separately; neither directly proves editability or semantic fidelity on unseen tasks. [[techniques/evaluation-and-simulation]] explains why controlling the model separately from its active feedback loop matters. [[topics/verification-and-evaluation]] provides the reading path.
