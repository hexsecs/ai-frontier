---
uid: 1afbf78d-4233-4e98-8602-d394a21c9703
title: "RAVEN: Repository-aware review"
summary: "Organizes code review around task-dependent repository navigation and procedures learned from older review cases."
type: project
created: 2026-12-22
updated: 2026-12-22
depth: full
sources:
  - url: https://arxiv.org/html/2612.34761v1
    retrieved: 2026-12-22
---

# RAVEN: Repository-aware review

## Evidence

[RAVEN](https://arxiv.org/html/2612.34761v1) (December 21) organizes repository exploration around review questions, converts historical review cases into rules and inspection procedures, and gathers new code evidence before consolidating comments. The authors used 144 AACR-Bench PRs before a temporal cutoff for knowledge construction and 56 held-out PRs containing 449 positive and 197 negative examples for evaluation, with additional historical data from ContextCRBench. Across three model backbones, RAVEN reports relative improvements of 44.2% in semantic F1 and 39.3% in line-level F1 over the strongest comparator under the same backbone (§5.1). This is agreement/localization against benchmark annotations, not measured reduction in shipped defects.

## Limits and interpretation

The review route is grounded in the current repository, not just similarity to past feedback. An additional route investigates questions for which no stored procedure is applicable (§3.3). The cutoff reduces direct access to evaluation examples, but does not make the evaluation an unseen-domain or independently replicated study. A conservative comparator may have good precision yet lower recall; the F1 gain does not imply all categories improve. Compare [[evaluations/skill-library-verification-scope]]: the reusable procedure is only useful if the actual checks cover the task.

## Practical experiment

Convert a recurring review issue into a procedure that names files or call relationships to inspect and conditions under which the rule does not apply. Compare that procedure with a plain instruction on later PRs, auditing valid findings and false positives separately.
