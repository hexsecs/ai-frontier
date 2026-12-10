---
uid: 2e6bbc8a-d0ae-4514-8421-9c72cd50ebe2
title: "HER-Bench"
summary: "A benchmark measures whether agent-built research harnesses improve on tasks from papers withheld from the builder."
type: benchmark
created: 2026-12-10
updated: 2026-12-10
depth: deep
sources:
  - url: https://arxiv.org/html/2612.09903v1
    retrieved: 2026-12-10
---

# HER-Bench

[Li, Han and You’s December 6, 2026 preprint, §§3–4, Table 2 and §6](https://arxiv.org/html/2612.09903v1) separates a builder that edits the executor harness from an executor that performs research tasks. It constructs 164 tasks from 37 ICLR 2025 papers, grouped by paper for the development and withheld split. The builder iterates using scored development artifacts and selects a candidate; the reported evaluation uses deterministic checks and a model judge.

For seven builder configurations the authors report a mean held-out score rising from 0.54 to 2.08 on a 0–4 rubric. Some initial harnesses scored zero, so this is evidence of improvement over the builders’ own first versions, not superiority over mature alternatives. In Table 2, the selected Opus version’s proposal-generation score moved from 2.73 to 2.67 even while overall performance improved. Compare [[concepts/preservation-aware-agent-improvement]]: report preservation and loss as well as average improvement, with a test split not available during selection. Do not interpret the bounded artifact scores as independently demonstrated scientific novelty.
