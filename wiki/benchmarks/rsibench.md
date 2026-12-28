---
uid: a70f829a-0f06-428e-b05a-18247c911236
title: "RSIBench"
summary: "Measures held-out gains and regressions when fixed-weight agents edit designated components of their own Pi harnesses."
type: benchmark
created: 2026-12-28
updated: 2026-12-28
depth: full
sources:
  - url: https://arxiv.org/html/2612.41450v1
    retrieved: 2026-12-28
---

# RSIBench

## Mechanism and evidence

[RSIBench](https://arxiv.org/html/2612.41450v1) (Zhang et al., December 24) splits 100 verifier-backed tasks across Terminal, Environment Learning, Software Engineering and Science into 50 training and 50 held-out tasks (§3). A fixed-weight model can edit 18 designated Pi harness components, using training trajectories and scores to select revisions while held-out tasks and verifiers stay outside that loop. After five rounds, baseline and selected harnesses execute the same held-out tasks under matched evaluation budgets; the overall score pools four separately evolved domain harnesses, not a single general-purpose harness. Table 2 reports Claude Opus 5 improving from 36.42 to 44.75 (+8.33 points), Kimi K3 +7.05 points and GPT-5.5 only +0.55 overall with −8.33 on Science. Search plus evaluation costs per held-out task are reported as $294.30 for Opus 5 and $57.74 for Kimi K3. Seven models show positive overall point estimates, but each of the 28 model–domain cells is one search trajectory and domain test sizes are only 8–15. Section 6 explicitly notes that no fixed-initial-harness proposer control isolates the value of recursion from nonrecursive search, and baseline variability is substantial. Thus matched final-run budgets do not make search cost equal or establish repeatable recursive gains.

## Engineering implications

This differs from [[projects/rsi-galaxy]]'s task-specific selected rerun and separate distillation study: RSIBench holds out different task instances and evaluates a frozen evolved artifact. The result bears on [[concepts/improvement-lives-in-external-state]], not production-wide transfer or a self-improvement rate. Pairing with [[projects/clinevolve]] motivates removing accumulated task states and comparing the procedure on fresh tasks.

**Proposed test:** Take two small sets of code-maintenance tasks, freeze their independent acceptance tests and split them before evolution. Compare a fixed proposer and a self-modifying proposer at the same full search budget, then run both artifacts on the same held-out tasks with matched limits. Repeat searches; report per-case gains/losses and total cost including rejected candidates.
