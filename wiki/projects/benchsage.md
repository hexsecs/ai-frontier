---
uid: ab82b2bf-a635-40ae-877b-74cd591bfb6c
title: "BenchSage"
summary: "Builds executable benchmarks with reusable domain construction skills and separate plan and execution-verification feedback loops."
type: project
created: 2026-12-28
updated: 2026-12-28
depth: full
sources:
  - url: https://arxiv.org/html/2612.40707v1
    retrieved: 2026-12-28
---

# BenchSage

## Mechanism and evidence

[BenchSage](https://arxiv.org/html/2612.40707v1) (Tang and Yang, December 24) distills 1,167 benchmark papers and repositories into 269 design/build/verify skills across 15 domains. A planner, plan reviewer, builder and execution verifier refine a benchmark from a natural-language description in two loops. The authors compare five construction methods across three builder harnesses in Coding and Scientific Discovery: 30 benchmarks evaluated by 14 solver models in OpenCode, yielding 8,400 model-task evaluations (§3). For coding, mean item discrimination is 1.44 and split-half reliability .67 with BenchSage, versus .77 and .40 without the skill library (Table 1); scientific discovery values are 1.58/.85 versus .48/.37. The authors' GPT-6 Astra audit of 30 benchmark packages under the Agentic Benchmark Checklist scores average coding validity 83.7% and scientific 77.3% (Table 2), not a human certification; outcome validity is only 77.4% and 67.9% respectively. The baselines were reimplemented on common builder harnesses, not the original systems, and generated tasks differ by construction method. Difficulty discrimination among the sampled solver models does not by itself prove correctness, coverage or general-purpose task validity. New domains without relevant prior examples may need human input, and execution-review loops cost more than single-pass generation.

## Engineering implications

Compare [[benchmarks/evalogy]]'s coverage limitation and [[concepts/ground-truth-fallibility]]: a benchmark may distinguish models while enforcing a flawed contract. BenchSage uses skill-assisted construction and an independent role within the pipeline, then a separate model audit; role separation is not independent human assurance. [[techniques/evaluation-and-simulation]] explains why grader adequacy, discrimination and reliability must be separately measured.

**Proposed test:** Construct a small private benchmark for a familiar engineering workflow using generated and manually authored tasks. Before using the leaderboard, seed alternate valid solutions and wrong-but-plausible submissions; use an independent oracle for those cases, then compare solver discrimination and split-half agreement. Budget builder time, execution checks and subsequent audits separately.
