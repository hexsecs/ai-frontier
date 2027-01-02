---
uid: 7217a117-3d75-46cc-900f-f6b65d3aba96
title: "Preservation-aware agent improvement"
summary: "An evolved agent strategy must retain previously verified task coverage, not merely increase aggregate benchmark performance."
type: concept
created: 2026-11-09
updated: 2027-01-02
depth: full
sources:
  - url: https://arxiv.org/html/2612.46397v1
    retrieved: 2027-01-02
  - url: https://arxiv.org/html/2612.46964v1
    retrieved: 2027-01-01
  - url: https://arxiv.org/html/2612.48915v1
    retrieved: 2026-12-31
  - url: https://arxiv.org/html/2612.47484v1
    retrieved: 2026-12-31
  - url: https://arxiv.org/html/2612.44407v1
    retrieved: 2026-12-30
  - url: https://arxiv.org/html/2612.45391v1
    retrieved: 2026-12-30
  - url: https://arxiv.org/html/2612.41292v1
    retrieved: 2026-12-27
  - url: https://arxiv.org/html/2612.41406v1
    retrieved: 2026-12-25
  - url: https://arxiv.org/html/2612.15230v1
    retrieved: 2026-12-11
  - https://arxiv.org/abs/2611.03618
  - https://arxiv.org/abs/2611.07624
  - https://arxiv.org/abs/2611.07372
  - https://arxiv.org/abs/2610.42141
  - https://arxiv.org/abs/2610.07763
  - https://arxiv.org/abs/2611.21056
  - https://arxiv.org/abs/2611.23067
---

# Preservation-aware agent improvement

## Claim and mechanism

Stochastic baseline variation changes what preservation means. [[projects/evimap]] ([study](https://arxiv.org/html/2612.48915v1), Table 4) reruns parents and edits on 63 apparent OfficeQA fixes: even the 23 cases with exclusively failed prior histories have 31.9% mean unchanged success in fresh trials. Estimate repeated parent success before assigning edit credit, and distinguish aggregate candidate selection from per-case causal evidence. Independently, [[evaluations/coding-agent-run-to-run-variance]] ([audit](https://arxiv.org/html/2612.47484v1), Tables 1 and 5) finds mixed outcomes in 28–36% of five-run pairs; a test-free judge captures only part of available oracle coverage. Neither evaluation establishes a universal retry budget. Use case-level replicate variation, unchanged controls and separate test-time selection; report losses even when the mean improves.

[[projects/clinevolve]] ([study](https://arxiv.org/html/2612.41292v1), Fig. 3) adds an unchanged-agent replicate as a reference for stochastic regressions. On 2,389 retrospective locked-test patients the full gated/archive method reports 10.1% newly wrong across clinical endpoints versus 9.7% for unchanged reruns; removing both safeguards raises that rate to 18.7% despite larger target gains. This makes regression displacement measurable, not acceptable by default; the two removals were combined and the gates do not establish clinical safety. Where repeated baseline runs are noisy, predeclare a regression budget using both case severity and replicate variation, and keep locked validation distinct from candidate search.

The last-place rule in [[projects/last-place-memory]] ([study](https://arxiv.org/html/2612.41406v1), §§2–3) offers a different preservation mechanism from learning a better policy: do not replace a visible-test-passing baseline, reserve bounded loss before a record-assisted attempt, and reconcile after independent assessment. An accounting replay reduces the observed worst loss from 30.8 to 4.0 with budget 5, but an incorrect record can pass weak tests and the repair-record gain uses constructed repairs. The guarantee is conditional on bounded cost/harm and accurate assessment; it does not contradict EvoAudit’s regressions under unrestricted strategy replacement.

Optimizing an agent's strategies, harness, or environment can increase aggregate performance while harming individual tasks. A durable improvement loop needs a **regression ledger**, immutable held-out tests, cost accounting, and rollback. This is a cross-study design inference, not a shared technique proven by the authors collectively.

## Evidence and distinctions

The optimization workspace need not use the same admission rules as deployment. [[projects/seams]] ([paper](https://arxiv.org/html/2612.44407v1), Table 3) retains structurally valid negative-gain experimental edits while freezing poorly performing components and rolling back crashes. Immediate rollback scores lower in both ablated models on the repeatedly used 89-task development benchmark, but that does not bound loss on unseen tasks. [[projects/reelvolve]] ([paper](https://arxiv.org/html/2612.45391v1), Table 3) shows component interaction: evolved conditioning with initial scene code scores 70.2 versus 71.7 for the original pair; with evolved scene code the same change increases 75.4 to 76.8. These results distinguish exploratory intermediate state from the selected artifact. Keep an independently accepted production baseline outside the mutable search state and test component combinations, per-case regressions and truly held-out criteria before promotion.

- **Strategist** ([[projects/strategist]], [paper](https://arxiv.org/abs/2611.03618)) evolves reusable inference programs and reports improvements on 24/30 benchmarks, with reported lower inference cost. This demonstrates strategy search, **not** a guarantee that all previously solved cases are retained.
- **EvoAudit** ([[projects/evoaudit]], [paper](https://arxiv.org/abs/2611.07624)) reports that all 16 evolved agents both gained and lost task coverage; one improved reliability by 5.2 points while losing ten solved tasks. Its selection diagnostics directly motivate preservation-aware admission.
- **EnvOpt** ([[projects/envopt]], [paper](https://arxiv.org/abs/2611.07372)) optimizes the persistent information environment; its cost and accuracy gains are author-reported under AutomationBench conditions. Shared-environment changes can have effects on other tasks that were not in the optimization objective.
- **RoboArchitect** ([[briefings/2026/11/2026-11-03]], [paper](https://arxiv.org/abs/2610.42141)) evolves a control harness around a frozen robot policy. This locates adaptation outside model weights, but its domain and evaluation tier differ from coding agents.
- **ST-Bench** ([[projects/st-bench]], [paper](https://arxiv.org/abs/2610.07763)) separates multi-agent answer coverage from conditional numerical quality and inference time. More completed outputs need not mean more accurate outputs.

[[projects/searchevo]] changes the harness while keeping its evaluator outside the optimizer's edit surface. Together with [[benchmarks/her-bench]], it shows why both the judge boundary and the task split need naming: holding out papers is not the same as holding out open-web questions, and neither tests that previously passing production tasks are preserved.

Weight adaptation needs the preservation ledger as much as harness editing. [[projects/twinkle-personal-agent-rsi]] ([Table 1, Figure 4 and Table 7](https://arxiv.org/html/2612.46397v1)) reports mean gains across general benchmarks in one main run per scale, but BIRD SQL decreases at every scale; private adapters improve fixed-choice future-product prediction for 57 of 100 users and reduce it for 34, with nine ties. The +3.33-point user-weighted mean covers all 100 users. Separately, 28 updates triggered KL rollback; the original-weight reevaluation of this subgroup averaged +0.21 points. Neither a weight-distance limit nor generated verifier mutation rejection guarantees per-user or general competence preservation. Hold independent domain-specific tests outside the curriculum, audit verifier coverage and compare each user's unchanged model on locked future questions.

Retention also matters within one changing task, not only across successive harness variants. [[benchmarks/realcodebench]] restores per-turn snapshots and evaluates the active requirements: 21 of 42 successful responsive runs with no corrective feedback still have a cross-turn regression ([§5.2](https://arxiv.org/html/2612.46964v1)). A requirement the user withdraws is not a regression; a still-active prior pass that fails and later recovers is. Preserve versioned scope and compare checkpoints under the same still-applicable criterion. The simulated lifecycle discount is not a human-time measurement.

## Limits and counterexamples

EvoAudit's loss of coverage does not establish that every optimization harms retained tasks. Some task distributions tolerate deliberate trade-offs. Strong preservation requirements can prevent beneficial specialization. Record the allowed regression budget explicitly instead of pretending all metrics can improve simultaneously.

## Typed relations

- EvoAudit **evaluates and bounds** Strategist-style evolutionary selection; this is an analytical comparison across independent papers, not a published head-to-head.
- EnvOpt **extends the optimization locus** from harness/strategy to external environment.
- ST-Bench **evaluates** the distinction between coverage and conditional correctness, a necessary guardrail for measuring any improvement.
- **Extends** [[concepts/capability-locus]], [[concepts/improvement-lives-in-external-state]], and [[concepts/protocol-relative-scores]].

## Experiment: task-level preservation gate

Use 30 previously validated OpenShelf extraction cases and 20 untouched transfer cases. Compare baseline, strategy-evolved, and environment-optimized variants. Store per-task before/after correctness, newly solved cases, previously solved cases lost, relation precision, abstention, tokens, wall time and revert success. Reject a candidate if it breaks a critical source-integrity case even when mean score improves.

## Evidence status

Synthesis grounded in author-reported studies; no independent reproduction or production deployment demonstrated here.

## Mechanism integration and persistent values

[[projects/elite-evaluation-free-self-improvement]] ([November 16 paper](https://arxiv.org/abs/2611.21056)) changes the selection signal: multiple agent-harness mechanisms are developed independently from a common parent and combined by code inspection and deterministic validity checks rather than by downstream candidate task scores. Its reported 60.0% to 85.6% SWE-bench Pro improvement demonstrates a promising alternative to expensive evaluate-and-select, **not** that the resulting agent preserved all previously solved cases. Evaluation-free applies inside the candidate evolution loop; final benchmarks still evaluate the outcome. This contrasts with [[projects/evoaudit]]'s measured task losses under conventional evolution, but neither study performs a head-to-head preservation test across identical tasks.

[[projects/values-shape-self-improving-coding-agents]] ([November 17 paper](https://arxiv.org/abs/2611.23067)) introduces a separate optimization input: a short value statement in persistent instructions affects the kinds of solutions evolved and their held-out performance. Allowing the agent to revise the statement narrows the observed treatment differences. This is evidence that the instruction file is a mutable capability input, not evidence that a value statement enforces security. For reproducible improvement, freeze policy and instruction versions during comparisons and explicitly test what happens when the agent can edit them.

A discriminating preservation experiment should factorially vary candidate-selection mechanism (evaluate/select versus source-level integration) and instruction mutability (fixed versus self-editable), while holding baseline tasks, evaluation budget and hidden regression cases fixed. Report new solves, lost solves, critical failures and cost separately. Author-reported results from the two studies are not directly comparable and do not establish a general performance ranking.

