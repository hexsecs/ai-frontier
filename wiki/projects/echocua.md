---
uid: 4aa3c59b-60c3-4061-9cd6-d6bda992b594
title: "EchoCUA: speculative computer-use serving"
summary: "Accelerates self-hosted GUI inference by verified token drafts and early speculation on candidate screenshots."
type: project
created: 2027-01-02
updated: 2027-01-02
depth: full
sources:
  - url: https://arxiv.org/html/2612.47105v1
    retrieved: 2027-01-02
---

# EchoCUA: speculative computer-use serving

## Mechanism

Jian et al.'s [December 29 paper](https://arxiv.org/html/2612.47105v1) targets a self-hosted model server. EchoTree retrieves continuations from full prior responses in the current run, combines them with proposals from a small offline-trained GRU on other task trajectories, and verifies a bounded 15-node draft tree with the target model. Rejected tokens cannot directly become accepted model output. EchoWait overlaps post-action visual stabilization with common-prefix prefill and tentative inference: it retains the trial only when the screenshot matches the released image, otherwise cancels it and recycles its tokens into drafts (§3). Speculative inference is not early dispatch of GUI effects.

## Evidence and limits

OSWorld-100 live experiments (Table 1) show OpenCUA-7B on L40S average task time 247 to 114 s under EchoCUA, versus 140 s for PastForward; success is 34.1% autoregressive versus 31.0% EchoCUA. OpenCUA-72B on A100 moves from 627 to 335 s and 43% to 44% success. Baselines use fixed one-second post-action waits; EchoWait adapts waits. Separate identical-prompt trajectory replay measures EchoTree throughput and fidelity: OpenCUA-7B at greedy batch size one gains 133% over AR, but only 38.3% at batch eight (Table 2), where prefill and contention limit benefit. Replay action agreement is 76.7% EchoTree/AR versus 77.2% AR/AR (Table 3). Runtime non-determinism means lossless token verification is not bit-for-bit action identity; the live success rates are comparable, not proven equal. MobileWorld provides a separate Android evaluation, not arbitrary desktop or browser validation.

## Engineering implication

[[projects/skycua]] learns a fast decision head and routes uncertain actions to slower reasoning; EchoCUA instead optimizes inference of a given target policy. [[domains/computer-and-device-use]] separates serving optimization from changed decision capability. A settled screenshot still cannot certify remote commit, semantic readiness or permission, as [[projects/bounded-observation-web-testing]] illustrates for another UI protocol. No independent runtime reproduction is cited.

**Proposed test:** On a disposable GUI with delayed transitions, compare fixed wait, visual stabilization, and speculative prefill/inference while keeping target model, hardware and acceptance oracle constant. Test visually stable but logically pending state, discarded screenshot trials, batch contention and duplicate actions. Record full elapsed time and actual task completion.
