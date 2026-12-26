---
uid: 9b46130f-9bd5-4fc9-99ce-9beb7b95520e
title: "Digital Tycho"
summary: "Tests active observations in simulated planetary systems and distinguishes numerical agreement from identifying the underlying law."
type: benchmark
created: 2026-12-26
updated: 2026-12-26
depth: full
sources:
  - url: https://arxiv.org/html/2612.40894v1
    retrieved: 2026-12-26
---

# Digital Tycho

## Mechanism and evidence

[Digital Tycho](https://arxiv.org/html/2612.40894v1) (Chen et al., December 22) gives agents simulated telescope observations with controllable time, site, pointing and magnification. The first human-guided study uses five submissions on ten repeated skies, rising from 79 to 97 points; feedback on those same systems is not fresh-task generalization. In the randomized evaluation, 150 systems are reserved for assessment, three draws of ten per configuration, with scores withheld until sealing all draws (§4). The 19 configurations score 17.84–87.45 on average; only three receive any force-family credit (Table 1). A no-image Newtonian control earns an expected 24.15 of 27.92 numerical-force points averaged across the 100 systems requiring a law (§5.1), not a complete score or matched draw. Small perturbations and confounding mass/force parameters allow a familiar law to fit numerically without identifying the true family. Deterministic grading checks force agreement and two-way family matching at finite resolution; the grader can probe geometries inaccessible to observers (§§4.2,6). The ideal camera, fixed stars, different randomized skies and composite metric limit interpretation. This is simulated evidence acquisition, not astronomical discovery or a matched comparison of observing strategies.

## Engineering implications

[[benchmarks/researchtree]] tests reconstruction under supplied premises, whereas Digital Tycho requires selecting additional measurements. Its blind and partially supplied groups draw from different pools and are not matched ablations. [[concepts/protocol-relative-scores]] cautions that good numerical agreement cannot establish symbolic identity. See [[techniques/evaluation-and-simulation]].

**Proposed test:** In a toy system-identification benchmark, plant a small deviation from the familiar model. Require a predeclared distinguishing observation, score fit and model-family identification separately, and compare strategies on identical hidden systems and measurement budgets.
