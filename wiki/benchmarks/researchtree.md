---
uid: 16c6f1e1-b08b-4f6a-8ca9-14203fa019d0
title: "ResearchTree"
summary: "A reference-derivation tree benchmark comparing independently solved paper-scale problems with smaller subproblems."
type: benchmark
created: 2026-12-24
updated: 2026-12-24
depth: full
sources:
  - url: https://arxiv.org/html/2612.39702v1
    retrieved: 2026-12-24
---

# ResearchTree

## Protocol and scope

The December 23 paper derives 2,065 problems from 40 recent theoretical papers. Models answer every node independently with no paper or tree supplied; a Python sandbox is available. An LLM judge scores coverage of reference leaf derivations in each ancestor response (§2). Horizon is fitted problem size at mean score 0.5; it is not elapsed time.

## Results and validity

The reported best whole-paper mean is 0.60 for Opus 5.5, compared with 0.97 when atomic steps are posed individually; fitted half-score horizon 32.2 steps (95% paper-bootstrap interval 23.1–47.6; Table 1). This is a score, not the share of papers solved. Decomposition provides explicit premises and answer room. Primary scoring follows the paper’s own derivation, so alternative correct routes may not be fully credited. Authors rated 20 trees; Appendix C tests alternate builders, judges and alternate-route scoring on subsets. Model families run in distinct harnesses; the data do not isolate a model-only effect. Forty theoretical papers cannot measure original scientific discovery or the whole research lifecycle.

## Application

[[concepts/contracts-and-compositional-correctness]] distinguishes individually solved parts from integrated acceptance. Compare [[benchmarks/deepswe-pro]], where interaction checks reveal some code failures not covered by constituent tests. A proposed evaluation holds evidence and budget constant and grades integrated results via any valid route. No independent replication is asserted.
