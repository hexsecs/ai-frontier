---
uid: 1a8194e5-3fe1-4655-83e4-caca9ba40303
title: "DClar-Bench"
summary: "Separates stakeholder choice clarification from patch realization under ambiguous coding requirements."
type: benchmark
created: 2027-01-01
updated: 2027-01-01
depth: full
sources:
  - url: https://arxiv.org/html/2612.46079v1
    retrieved: 2027-01-01
---

# DClar-Bench

Li et al. ([December 29 preprint](https://arxiv.org/html/2612.46079v1), §§3–5) construct 50 source feature tasks and 95 stakeholder decisions in 11 repositories. A paired requirement either exposes an unresolved behavioral facet without its assignment or leaves the facet latent. Annotators distinguish whether repository evidence uniquely specifies a choice, whether it aligns with the stakeholder assignment, and the consequence of choosing incorrectly. Three models use OpenHands in a controlled up-front clarification protocol.

## Evidence

Table 3 reports source-macro target recovery under visible vs latent facets of 34.7% vs 12.7% (GPT-5.5), 37.7% vs 20.0% (DeepSeek-V4-Flash), and 61.7% vs 33.3% (GLM-5.3-Flash). More questions need not mean more relevant choices raised. The paper finds sensitivity to missing repository evidence but no statistically reliable severity gradient (§§5.2, 6).

For the two models evaluated on downstream patches, asked decisions realize the intended assignment at 98.1% and 94.2%, versus 66.4% and 60.6% for unasked ones (§5.3, Figure 3). When a silent decision is grounded in conflicting precedent, 11 of 15 concrete alternatives across both models follow that precedent rather than stakeholder intent. Only 12 and 8 unasked conflicting observations per model limit subgroup inference. The independent patch evaluator is a model blinded to earlier clarification; scores do not measure whole-task test acceptance. Asked/unasked choices are agent-selected rather than randomized, and a sampled human annotation audit finds one eligibility error among 32 targets.

## Application

[[benchmarks/muddlebench]] distinguishes context-resolvable ambiguity from missing action-determining information at request formation; DClar-Bench isolates behavioral choices within a repository feature. A locally conventional default may be inappropriate even when evidence is strong. [[concepts/delegated-authority-and-revocation]] separates technical confidence from authority.

**Proposed test:** Create matched disposable feature tasks with aligned or conflicting repository conventions and fixed low/high consequence. Randomize whether the stakeholder assignment is furnished; grade clarification targeting, patch behavior and user time separately.
