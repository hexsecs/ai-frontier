---
uid: 3d130fc5-6bfe-4e7b-99d5-09f032ca91a3
title: "Coding-agent convergence as a correctness signal"
summary: "Measures within- and cross-model patch agreement and its failures under a shared SWE-agent evaluation."
type: evaluation
created: 2026-12-24
updated: 2026-12-24
depth: full
sources:
  - url: https://arxiv.org/html/2612.38770v1
    retrieved: 2026-12-24
---

# Coding-agent convergence as a correctness signal

## Protocol

Garg, Cabot and Degiovanni use a common SWE-agent scaffold with nine models on 500 SWE-bench Verified issues, six independent runs each (§§III–IV). Syntactic similarity compares normalized patches; semantic similarity compares fail-to-pass and pass-to-pass test outcome sets. Agreement does not prove equivalence on untested inputs.

## Evidence

Full semantic convergence of the GPT-5/Claude Opus 4.7 pair is associated with 174 resolved instances out of 208 converged issues (83.6%). For within-model full semantic convergence in the large tier, incorrect proportions are 91/245 and 85/358 (respectively), averaging 30.4% (§V). This conditional ratio excludes nonconverging issues; it is not the success rate of a deployment selecting patches by consensus. The grouping signal relies on evaluation test outcomes, so a prospective predictor requires separate evidence. The authors identify difficulty as a potential confounder and give examples of distinct patches that all resolve the issue and identical patches that fail.

## Use

[[techniques/verification-and-evidence]] treats agreement as supporting, not accepting, evidence. Evaluate on separate development and hidden test sets, compare agreement coverage by difficulty and report correct divergent patches, failed agreement and cost. The paper's results are author-reported.
