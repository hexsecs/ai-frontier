---
uid: f7964187-c60d-4b7c-8d42-3fb2d805848b
title: "When GUI agents need pixel memory"
summary: "An audit and paired tasks distinguish truly missing visual evidence from recoverable interface state."
type: evaluation
created: 2026-12-11
updated: 2026-12-11
depth: full
sources:
  - url: https://arxiv.org/html/2612.16433v1
    retrieved: 2026-12-11
---

# When GUI agents need pixel memory

## What the audit asks
[Luo and colleagues' December 10 preprint](https://arxiv.org/html/2612.16433v1) audits 5,152 tasks from 14 public GUI benchmarks. To test remembered pixels, a task must need visual detail after it leaves the screen; the original item cannot simply be reopened, and a contemporaneous text record must not carry the needed evidence. A familiar earlier screen may supply trajectory context without preserving the decisive object.

## Controls that change the interpretation
On AndroTMem, one reported DualMem screenshot-versus-caption comparison improved scores by 5.3 points, but source-screen and nearby-screen controls implicated trajectory context rather than unique pixel details. In the authors' paired delayed-reveal tasks, pictures and text items separate: screenshots beat OCR on visual items, and dense screens can degrade task-blind captions even with strong models. Section 4 and the paired tests in section 5 establish those findings under their own replay or emulator conditions, not a general recommendation to store every frame.

[[concepts/information-content-dominance]] offers a related distinction: the format alone is not the resource to optimize. In this comparison, persistence and the time when relevance becomes known determine whether an information loss is recoverable.

**Proposed test:** Build a toy UI task with a matched text condition and a visual condition revealed after the source is gone. Compare screenshots, OCR, task-blind captions and neighboring screens at a fixed budget, then report accuracy and bytes retained separately.
