---
uid: 073e5992-5d2b-43e9-b3e0-3b02f2170ef7
title: "Harness Leaderboard"
summary: "A cross-harness coding evaluation tracks repeated success and records when grader or parser changes make runs incomparable."
type: evaluation
created: 2026-12-13
updated: 2026-12-13
depth: full
sources:
  - url: https://huggingface.co/spaces/harness-hub/harness-leaderboard/blob/4417619/CHANGELOG.md#v0117-2026-12-12
    retrieved: 2026-12-13
  - url: https://huggingface.co/spaces/harness-hub/harness-leaderboard/blob/4417619/README.md
    retrieved: 2026-12-13
---

# Harness Leaderboard

The [December 12 v0.1.17 release](https://huggingface.co/spaces/harness-hub/harness-leaderboard/blob/4417619/CHANGELOG.md#v0117-2026-12-12) adds a model-first view over a common set of 20 coding harnesses. It shows the median result across harnesses, the worst harness outcome and the spread of the middle half. The [method](https://huggingface.co/spaces/harness-hub/harness-leaderboard/blob/4417619/README.md) describes three attempts per task and separates tasks solved every time from those solved at least once. A benchmark score and the chance of repeatedly accepting the same task are not the same statistic.

This release also drops three DeepSWE tasks from scoring (111 to 108) after reported grader-environment problems in no-op checks. Earlier trials on the board’s pinned images passed all three, so these reports do not show that the tasks were impossible in earlier board environments. The board separately removes Ripple-65B-Preview from aggregate ranks because its cells mix different tool-call parsers, preserving the archived results. A change in leaderboard position after these exclusions cannot be attributed to improved model or harness behavior.

Unlike [[evaluations/harnesstax]], whose question is same-model harness cost at a specific benchmark and pricing basis, the board exposes variation and repeated outcomes over many harnesses. Compare only the same model, effort, task manifest and environment when drawing a before-and-after conclusion. For unattended use, track the fraction of tasks accepted on all repeated attempts, median cost and the failure tail; count access or infrastructure failures separately rather than silently recoding them as agent failures.
