---
uid: 8c661cc7-ec83-495a-8d47-9c88033544e5
title: "Evidence-Carrying Agent Harness (ECAH)"
summary: "Evaluates coding-agent completion claims separately from patch acceptance, revision effects and execution provenance."
type: project
created: 2026-12-29
updated: 2026-12-29
depth: full
sources:
  - url: https://arxiv.org/html/2612.44815v1
    retrieved: 2026-12-29
---

# Evidence-Carrying Agent Harness (ECAH)

## Mechanism and evidence

[Understanding and Improving the Reliability of Completion Claims in Agentic Program Repair](https://arxiv.org/html/2612.44815v1) (Yan et al., December 28) treats a delivered patch and its endorsement as separate variables. On 864 direct attempts in its 24-issue SWE-bench Verified study, the original signal retains 263 passing patches against 261 expected from uniform selection at the same within-issue/configuration claim counts, with a perfect-selection ceiling of 269 (§1). Only 15 of 288 blocks permit a distinguishing choice. On a purposive 14-issue subset of 504 direct submissions, a new behavioral check replays reporting decisions on fixed patches, withholding 95 unsupported claims while retaining all 209 supported claims: precision 43.5→54.3%, coverage 95.2→76.4%, with 176 false claims remaining (Table 4). The checks were retrospectively developed after observing some original outcomes, and were unseen by agents/gates; this is not prospective independent generalization. Among 75 selected revisions the paired behavioral checks find six gains and six regressions. Auditing 2,341 execution identifiers changes 44 of 622 nonempty labels and leaves five official-gate claims unverified. Suite acceptance remains a bounded proxy; 24 issues in five Python repositories, 18 from pytest/Pylint, and the 14-issue subset limit transfer (§6.4).

## Engineering implications

[[benchmarks/repair-the-repair]] shows why patch edits must preserve already achieved behavior. ECAH isolates a separate choice: keep the artifact fixed and decide what evidence is sufficient to endorse it. [[projects/vibe-it]] binds review to a specific revision; ECAH extends the practical comparison to execution identity and labels. A passing report about a different patch is not admissible evidence. See [[concepts/verified-completion-vs-apparent-success]].

**Proposed test:** On a fixed cohort of archived code changes, record claim, exact patch hash, test environment, run ID, and independently scored result. Compare endorsement policies at matched coverage, then grade revisions separately with both target and regression tests. Report unverified labels instead of converting missing evidence to pass or fail.
