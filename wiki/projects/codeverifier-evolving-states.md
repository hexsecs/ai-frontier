---
uid: bd91802a-1aa3-4862-aec4-8729714d2ea4
title: "CodeVerifier for evolving code states"
summary: "A generative verifier scores evolving code and proposes repair regions while keeping verdict and localization metrics separate."
type: project
created: 2026-12-18
updated: 2026-12-18
depth: full
sources:
  - url: https://arxiv.org/html/2612.29253v1
    retrieved: 2026-12-18
---

# CodeVerifier for evolving code states

## Mechanism

The [CodeVerifier study](https://arxiv.org/html/2612.29253v1) trains a verifier to assess code before completion and identify candidate repair regions. The training procedure separates supervision for the verdict from feedback on the repair region. The output is diagnostic evidence rather than a terminal acceptance decision.

## Evidence and limits

In Table 1's joint evaluation, the full 9B model reports exact-verdict accuracy of 0.825 and failed-instance repair-region IoU of 0.461. The latter measures region overlap, not the share of patches repaired; the two values have different denominators and meanings. Neither is an estimate of safe deployment on new repositories.

## Engineering use

Pair verifier hints with actual tests. Compare [[techniques/verification-and-evidence]]: short feedback loops can help a proposed repair, but independent acceptance verifies the final artifact under a separate contract.
