---
uid: a632da46-001f-4a60-abff-07d272d2e31b
title: "Synthetic benchmark behavioral fidelity"
summary: "Tests whether accepted synthetic agent benchmark pairs more closely reproduce unsafe-action rates in a specified simulated reference."
type: evaluation
created: 2026-12-29
updated: 2026-12-29
depth: full
sources:
  - url: https://arxiv.org/html/2612.44534v1
    retrieved: 2026-12-29
---

# Synthetic benchmark behavioral fidelity

## Mechanism and evidence

[Validator Acceptance Alone Does Not Establish Behavioral Fidelity](https://arxiv.org/html/2612.44534v1) (Razavi, December 28) compares accepted and rejected synthetic scenario pairs with a specified simulated reference, A5 (480 pairs). The study assembles 6,641 of 7,776 attempted pairs across two generators and three prompt methods. The preregistered comparison matches generator, method, domain and factor. For three validators, rejected-minus-accepted distance to A5 is +0.8, −2.0 and +0.3 percentage points of noise-adjusted RMSD (Table 2), with 90% intervals inside the registered ±5-point equivalence margin. This means matched groups' distances are similar within that margin, not that their behavior is equivalent or either is close to A5; both are roughly 18–25 points away. Matched strata cover only 46–68% of rejected pairs, and one strict validator loses equivalence under alternative weighting (exploratory). The prior simulated reference A3 lies 25.6 points from A5; choice of reference changes direction of some estimated effects. A5 was constructed after Study 1 and no human validation is reported; model-judge errors may be correlated (§10). This is defensive evaluation evidence, not real-world safety performance.

## Engineering implications

[[projects/benchsage]] separates discrimination and judge-based validity, while [[benchmarks/evalogy]] tests probe coverage. These answer different questions from reproduction of reference behavior. [[concepts/ground-truth-fallibility]] explains why even equivalent reference distances cannot validate the reference itself.

**Proposed test:** Compare accepted and rejected synthetic test cases using a frozen benign workflow reference and a predeclared tolerance. Match by generator and task category, explicitly report excluded strata and audit the reference with human-labeled outcomes. Keep validator acceptance, behavioral fidelity and real-world representativeness as separate metrics.
