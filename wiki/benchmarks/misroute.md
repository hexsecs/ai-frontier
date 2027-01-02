---
uid: d14e5ce4-85c2-462b-ae4a-e293d3b2da2a
title: "MISROUTE: calibrated tool-route evaluation"
summary: "Tests outcome equivalence alongside tool-route changes exceeding ordinary matched-repeat variation."
type: benchmark
created: 2027-01-02
updated: 2027-01-02
depth: full
sources:
  - url: https://arxiv.org/html/2612.45866v1
    retrieved: 2027-01-02
---

# MISROUTE: calibrated tool-route evaluation

## Protocol

Qin et al.'s [December 29 preprint](https://arxiv.org/html/2612.45866v1) holds model, task, initial environment, tools, policy and simulator facts fixed while varying message rendering. It compares official binary reward with paired equivalence tests and route excess: normalized edit distance between treatment and neutral trajectories minus the distance between independent neutral repeats in the same matched context. Route representations cover tool names, canonical argument tokens and functional stages. Task-level averaging and task-cluster bootstrap avoid treating all cross-pairs as independent (§3).

## Evidence

The prespecified primary study uses 36 airline/retail tasks, three open-weight models, five wording conditions, five seeds and 2,680 valid episodes. Appendix F Table 13 reports pooled task-balanced reward 0.250 neutral versus 0.265 first-turn urgency, a difference of 0.015 (90% CI −0.015 to 0.046; TOST p=0.039) within a declared ±0.05 margin. At ±0.03 and ±0.04 equivalence is inconclusive; no individual primary model or domain meets the ±0.05 test (Tables 14, 16). Route distances nevertheless reach 1.36–1.40 times neutral drift across representations. Neutral repeats account for 72–74% of raw distance. For identical final-state hashes, tool+argument excess is 0.150 (95% CI 0.092–0.210), Table 17. Among divergent pairs containing a write, 91.5% first separate at or before that write. The analysis does not determine which route is better.

Only 11 tasks contribute jointly successful pairs; most equal-reward pairs jointly fail. Context-limit changes, 20 trajectory-length-related overflows, and the whole interaction-rendering treatment limit causal attribution. Content-neutral rewording also changes routes in a supplementary matched study (§7, App Q). Canonical arguments need not collapse semantically equivalent aliases. These comparisons do not establish policy violations or operational harm.

## Engineering implications

Compare [[evaluations/coding-agent-run-to-run-variance]], which quantifies stochastic outcome variation, and [[concepts/protocol-relative-scores]], which distinguishes final reward and trace properties. Use neutral repeats as a calibration denominator before flagging wording-dependent changes. Inspect the earliest changed action and independently score authorization, safety, latency and state correctness instead of treating route distance as a defect.

**Proposed test:** Replay a local account lookup and sandbox update task with two neutral paraphrases and urgency language while preserving the same authority. Predeclare an acceptable reward difference, repeat independently, calculate task-level route excess, and inspect any differences before the write against a separate policy oracle.
