---
uid: 704aa417-a0ce-4516-8cb4-60909213503e
title: "KVM-based lab instrument agents"
summary: "Evaluates external screen-and-input control of offline legacy instrument software without connected physical equipment."
type: project
created: 2026-12-26
updated: 2026-12-26
depth: full
sources:
  - url: https://arxiv.org/html/2612.40874v1
    retrieved: 2026-12-26
---

# KVM-based lab instrument agents

## Mechanism and evidence

[KVM-based instrument operation](https://arxiv.org/html/2612.40874v1) (Hanai et al., December 24) operates offline instrument PCs using external keyboard, video and mouse interfaces without adding software to the PCs. An LLM derives basic tasks and screen-observable success criteria from manuals; judges inspect recordings, not agent completion claims. Across 459 documented single-operation tasks in Gatan Microscopy Suite, PPMS MultiVu and Micro-Manager, the authors report Claude Opus 5.5 success of 94.2–96.8% by application and GLM-5.3-Flash 64.6–84.9% (Table 1, Claude judge). Three judges differ by up to 6.1 percentage points; Claude generated tasks and also served as executor and one judge. A median Claude run takes a few minutes and about 30 actions, around a million tokens. Hardware-involving tasks were excluded and no live instrument was attached. The authors describe an unintended configuration overwrite in a run and explicitly identify external safety enforcement as an open problem. These results concern UI-visible software outcomes, not precise measurement, physical operation or safety.

## Engineering implications

[[benchmarks/swe-sweep-gui]] illustrates that a black-box observer sees only the exposed interface, while [[projects/the-harness]] describes bounded reactive execution. Neither is evidence that a generic keyboard-and-mouse gate can enforce instrument-specific safety. See [[techniques/embodied-and-scientific-agents]].

**Proposed test:** In an isolated offline mock application, test only reversible non-actuating operations. Compare screen-based grading to independent state assertions, audit unseen mutations and measure time and action count. Do not extend to connected hardware without a separately validated external safety boundary.
