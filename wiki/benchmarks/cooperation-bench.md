---
uid: bf100425-2d38-4d60-995c-88c7a861721f
title: "Cooperation Bench"
summary: "A simulated workplace benchmark tests whether agents ask, wait for authorization, and notify the right people."
type: benchmark
created: 2026-12-10
updated: 2026-12-10
depth: deep
sources:
  - url: https://arxiv.org/html/2612.15271v1
    retrieved: 2026-12-10
---

# Cooperation Bench

[Dumitru and colleagues’ December 9, 2026 technical report, §§3–6](https://arxiv.org/html/2612.15271v1) grades artifact and coordination outcomes in one simulated organization. Colleagues can answer messages and decision or information cues can arrive on a clock. Correct tool use cannot substitute for acquiring a missing fact, waiting for the decision or updating the affected person.

Not asking was the leading family among the three studied coordination failures for 69 of 75 tasks; among failed runs, 87% missed at least one inquiry criterion. The study relies on a simulated workplace, a single session and model-assisted scoring. It releases 25 tasks publicly, which is not the full scored set. Compare [[benchmarks/muddlebench]]: in both cases a missing fact can matter, but here its owner can be a colleague other than the requester, and the decision-maker can be somebody else again. For workflows requiring approval, grade evidence acquisition and authorization separately.
