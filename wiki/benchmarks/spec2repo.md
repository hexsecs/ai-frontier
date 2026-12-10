---
uid: 8334cf0c-21a6-4e09-ad17-8f5617be20e1
title: "Spec2Repo"
summary: "Behavior-only repository specifications are scored at the test-case, complete-capability and complete-task levels."
type: benchmark
created: 2026-12-10
updated: 2026-12-10
depth: deep
sources:
  - url: https://arxiv.org/html/2612.13254v2
    retrieved: 2026-12-10
---

# Spec2Repo

[December 9, 2026 Spec2Repo revision, §§3–4 and Table 3](https://arxiv.org/html/2612.13254v2) evaluates repository generation from empty workspaces on 150 tasks across five languages. Public-interface tests correspond to required observable behavior, so a submission need not reproduce the reference’s internal layout. The construction checks that a reference passes and an interface-only stub fails the selected tests. That supports satisfiability and nontriviality, not complete coverage of every design.

The highest functional-completion configuration, Opus 5 with mini-swe-agent, passed 91.9% of test cases and completed 73.2% of capabilities; it resolved 13 of 150 tasks. For integration failures whose constituent unit tests were identified, 60.0% occurred despite those unit tests passing. This supports the distinction in [[concepts/contracts-and-compositional-correctness]]: implemented features need checks at the seam. An independently authored check should derive from the specification, not merely mirror the generated implementation. These are author-reported benchmark outcomes, not field reliability estimates.
