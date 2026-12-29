---
uid: c036d611-8d14-49b2-b230-4f1acf1b582a
depth: deep
title: "Evaluation and simulation"
summary: "How this corpus evaluates agents — benchmark construction, trajectory scoring, adversarial testing, instrument audits — and the lenses that discount its scores."
type: technique
created: 2026-11-02
updated: 2026-12-29
related: [projects/seq-k, projects/webanything, projects/codespecweave, projects/intent-loss-in-smart-contract-synthesis, projects/angler, projects/pre-crime-for-agents, projects/vericua, projects/envos, concepts/evaluator-circularity, concepts/ground-truth-fallibility, concepts/protocol-relative-scores, concepts/comparator-construction-shapes-margins, concepts/validation-tier-gap]
sources:
  - url: https://arxiv.org/html/2612.44534v1
    retrieved: 2026-12-29
  - url: https://arxiv.org/html/2612.40707v1
    retrieved: 2026-12-28
  - url: https://arxiv.org/html/2612.40894v1
    retrieved: 2026-12-26
  - url: https://arxiv.org/html/2612.29124v1
    retrieved: 2026-12-20
  - url: https://arxiv.org/html/2612.29424v1
    retrieved: 2026-12-20
  - url: https://arxiv.org/html/2612.27331v1
    retrieved: 2026-12-19
  - url: https://sakana.ai/sakana-code-release/
    retrieved: 2026-12-17
  - https://arxiv.org/html/2612.22981v1
  - https://arxiv.org/html/2612.16826v1
  - url: https://architectlabs.com/blog/frostbite
    retrieved: 2026-12-03
  - url: https://arxiv.org/html/2611.37957v1
    retrieved: 2026-12-03
  - url: https://arxiv.org/abs/2610.37859
    retrieved: 2026-11-02
  - url: https://arxiv.org/abs/2610.37786
    retrieved: 2026-11-02
  - url: https://arxiv.org/abs/2610.40256
    retrieved: 2026-11-02
  - url: https://arxiv.org/abs/2610.37830
    retrieved: 2026-11-02
  - url: https://arxiv.org/abs/2610.41272
    retrieved: 2026-11-02
  - url: https://arxiv.org/html/2612.05041v1
    retrieved: 2026-12-05
  - url: https://arxiv.org/html/2612.04935v1
    retrieved: 2026-12-05
  - url: https://arxiv.org/html/2612.05127v1
    retrieved: 2026-12-05
  - url: https://allenai.org/papers/dr-tulu2
    retrieved: 2026-12-07
  - url: https://arxiv.org/html/2611.40817v1
    retrieved: 2026-12-07
---

# Evaluation and simulation

For agent-generated hardware, separate candidate search, independent comparison and measurement fidelity. [[projects/duoarchitect]] checks submitted components with a clean simulator and withheld traces; its same-cache result is not equivalent to recovering the full-size baseline. [[projects/frostbite]] separates search from held-out workloads but reports modeled power and performance, not new silicon measurements ([vendor report](https://architectlabs.com/blog/frostbite)). A defensible comparison must preserve the baseline configuration, resource limits and evidence tier next to the performance number.


An evaluation can hold the goal constant and still vary what the agent can know, when it must act, and which evidence the grader accepts. [[benchmarks/muddlebench]] crosses resolvable wording ambiguity with genuinely missing action information, separating first decision from eventual completion. [[benchmarks/pingparty]] compares the same simulated task under paused and live clocks, isolating cost from serving latency and coordination deadlines. [[evaluations/agentic-benchmark-construction]] explains why the scorer itself needs positive examples of alternative valid solutions and negative examples that look plausible. These are three distinct validity controls: information, time and grading. Test them independently before making a general claim about the agent.

## What it is

[[benchmarks/digital-tycho]] ([study](https://arxiv.org/html/2612.40894v1), §§4–6) separates numerical force agreement from identifying the underlying law. The no-image Newtonian control earns much of the numerical-law component on the pool even without observations; the criterion can probe geometries unavailable to the agent. This is a case where acquiring more evidence need not identify a family: design matched-budget measurements to separate competing predictions and explicitly report unresolved observational equivalence.

Agent evaluation tests outcomes under specified tasks, graders, budgets and environments. The cited work includes benchmark construction, trajectory grading, certification and instrument evaluation. These protocols expose [[concepts/evaluator-circularity]], [[concepts/ground-truth-fallibility]] and [[concepts/protocol-relative-scores]].

**Compression needs outcome evaluation.** [[projects/sqz-context-compression]] ([maintainer README](https://github.com/ojuschugh1/sqz)) reports reduced tokens through deterministic command-aware formatting and repeat references. That measurement does not show whether omitted context changes repair decisions. A matched-trace study should report (1) raw versus delivered tokens, (2) preserved diagnostic facts, (3) reference-expansion availability and (4) independently accepted task results, with model and tasks held fixed. This is an analytical test proposal; no cross-system benchmark result is claimed. It operationalizes [[concepts/information-content-dominance]] without assuming that maximum compression is optimal.

Simulation is an evaluation substrate in several studies. Using a simulated environment does not itself demonstrate a transferable simulation method or establish real-world performance.

## Mechanism variants

**Executable verification over judgment.** The corpus's most repeated design move is replacing text matching and LLM judging with checks against state. REEF, [[projects/angler]]'s benchmark, reads success "directly from recorded website states rather than relying on agent self-reports or LLM-as-a-judge scoring," with three programmatic verifiers separating never-successful, transiently successful (recovered), and successful-at-termination attacks. [[projects/intent-loss-in-smart-contract-synthesis]] scores generated contracts by exact transaction replay against the original contract — 60 sequences of 8 transactions, unverified steps scored as incorrect. [[projects/vericua]] synthesises executable *checkers* (read-only getter calls plus a predicate) and arbitrates typed evidence deterministically. [[projects/codespecweave]]'s tasks are valid only if executable test suites say so. The shared bet: a verdict anchored in state survives scrutiny that a judge's impression does not.

**Sequential and trajectory protocols.** [[projects/seq-k]] makes the attempt structure itself the variable: under Seq@K each attempt is conditioned on the history of earlier attempts and their feedback, so the metric measures revision capability rather than one-shot ability plus sampling luck. Its feedback modes form an information ladder — binary verdict, raw verifier diagnostics, LLM critique with or without rubric access — and the ladder is part of the protocol's definition, not a detail. [[projects/pre-crime-for-agents]] labels calls by distance from the act (this call leaks / a leak within a round / the episode ever leaks), turning one detector into three different evaluations with three different answers. [[projects/vericua]] scores a completed trajectory from three views of state — the recorded trajectory, the current surface, and persisted state — because any one view can be gamed or can omit the decisive effect.

**Construction pipelines with quality gates.** Generating test material is itself an evaluation problem, and three projects build gates into the supply line. [[projects/codespecweave]] drafts task, specifications, and tests jointly, then runs multi-model solver trials and trajectory-level review to find tests that pass wrong patches or reject right ones, repairing and revalidating before acceptance. [[projects/webanything]] freezes each reconstructed site — bound to a digest — for examination by a verifier in a separate context that cannot edit the candidate, and routes each discrepancy by evidence sufficiency: local repair where existing evidence establishes the expected outcome, targeted recapture where it does not. [[projects/envos]] runs a three-stage lifecycle — construct, certify, execute — in which certification (intervention validity, observation consistency, feasibility, behavioural discrimination, scorer robustness) happens *before any agent runs*, on the frozen instances rather than the templates.

**Adversarial generation as evaluation.** [[projects/angler]]'s ANGLER treats the attack set as a search problem: an LLM mutates payloads inside a compiler-validated feasible space, a contextual bandit selects among candidates using verifier feedback from prior rollouts, and near-miss seeds — attacks that achieved their effect transiently but not at termination — are prioritised because they locate the remaining bottleneck. The measurement claim is that a fixed attack suite systematically underestimates vulnerability, because the suite cannot adapt to what earlier rollouts revealed.

**Auditing the instruments.** The corpus's most distinctive variant evaluates the evaluators. [[projects/intent-loss-in-smart-contract-synthesis]] plants one-rule mistakes in real contracts, each with an untouched twin, and counts a catch only under strict side-picking — a protocol any proposed judge, analyser, or tester can be subjected to. [[projects/vericua]] submitted its disagreements with official gold labels to an adjudicator from a different model family. [[projects/envos]] challenges its own grader with sealed, rule-only, and externally generated archive sets, and emits every published number from a claim ledger that re-derives it from hashed artifacts. [[projects/pre-crime-for-agents]] designs its metric — AUROC computed within scenario-and-round groups — so that scenario- or round-based shortcuts score exactly 0.5 by construction, and compares its probe against zero-shot monitors, heuristics, and a *trained* text classifier on identical calls.

**Simulation as substrate, not technique.** Four projects evaluate inside simulated venues: [[projects/webanything]]'s reconstructed, resettable local mirrors of real websites; [[projects/angler]]'s nine finite-state-machine-generated site clones; [[projects/envos]]'s synthetic workplace testbed with containerised services; [[projects/vericua]]'s headless emulator for its online arm. One further use is easy to miss: [[projects/intent-loss-in-smart-contract-synthesis]] simulates a *stakeholder* — its elicitation questions are answered by a model reading the original contract — so simulation sits inside the measurement loop, not just under it. None of these four studies tests simulation as a training methodology: no fidelity-versus-cost theory, no sim-to-real transfer measurement, no comparison of simulation against live evaluation as alternatives. Simulation supplies evaluation infrastructure; the cited studies do not establish a shared simulation methodology.

## Evidence and measured effects

[[projects/benchsage]] ([study](https://arxiv.org/html/2612.40707v1), Tables 1–2) provides a construction-side intervention: four-role plan/build feedback plus 269 reusable skills yields coding split-half reliability .67 versus .40 without skills, and scientific .85 versus .37, across generated benchmarks for 14 solvers. Separately, the model-judged outcome-validity figures are 77.4% and 67.9%. Different generated tasks, reimplemented comparators and LLM validity judgments limit the result. A more discriminating benchmark is not necessarily a more correct one; audit alternative solution acceptance and invalid-output rejection independently of leaderboard reliability.

**Separate the effect of the evidence interface from acceptance.** [[projects/swelsp-symbol-navigation]] reports lower estimated API cost within matched model–harness settings, with a pruning comparator that solves more tasks in one setting. [[benchmarks/frontiercutbench]] verifies that the video decodes before quality grading and scores missing artifacts zero. Track cost per accepted output and delivery failures separately rather than letting either stand in for quality.

Everything below is **author-reported** from single-team preprints; the pattern across them is what this page asserts.

**Self-checks and un-audited instruments fail at rates that change conclusions.** Of 219 [[projects/webanything]] candidates that passed the builder's self-checks, independent verification passed only 25.57% and failed 63.47%. [[projects/codespecweave]]'s review found alignment flaws in 73.9% of 3,067 pilot candidate tasks — tests that would have certified wrong patches or condemned right ones — and one construction batch attrited from 14,905 initial tasks to 766 verified ones. [[projects/intent-loss-in-smart-contract-synthesis]]'s planted-mistake audit is harsher still: the static analyser Slither caught 1.5% of guard-removal mutants; an LLM judge caught 65.0% of its mutants but flagged 80% of *untouched* contracts; a black-box LLM tester caught 17.5% at a 40% false-alarm rate. A catch rate quoted without its false-alarm rate, the study shows, is half a measurement.

**The protocol choice is worth points.** [[projects/seq-k]] found that gains from independent resampling and gains from feedback-conditioned revision correlate at Spearman −0.08 — the two protocols measure different capabilities — and that calibrating model selection with Pass@5 picked actors reaching 70.8% and 90.2% held-out Seq@5 where Seq@3 calibration picked actors reaching 96.8% and 98.4%. Within its feedback ladder, rubric-aware critics repaired 73.8% of failed criteria against 34.4% for binary feedback and 36.5% for no-feedback retries: the feedback convention, not the attempt budget, carried the effect. [[projects/intent-loss-in-smart-contract-synthesis]] shows the scoring-rule version of the same phenomenon: the same 500 output sets yield a 19-point gap under a shared-interface metric, 35 under a fixed required interface, 34 under exact replay.

**Adaptivity raises measured vulnerability; engagement metrics overstate it.** ANGLER's adaptive search reached 20.36% average attack success against 15.24% for random selection from the same validated candidate pool, and discovered 30.8% more successful attacks at a fixed 50-rollout budget — the gap widening as verifier feedback accumulated. But its intermediate metric lies in the flattering direction: pop-up injection engaged agents at a 52.4% click-through rate yet converted to only 17.1% final-state success, and the two backbones that almost never engaged with injected page content were still compromised by direct injection at field-comparable rates. Final-state verification, not engagement, is the measurement that survives.

**Rigorous verification works, and its price is known.** [[projects/vericua]] led every compared judge on accuracy and false-positive rate across its online and offline settings while abstaining on 18–30% of episodes — and costs roughly an order of magnitude more calls than a single-call judge (150K–378K tokens per trajectory against 33K–61K for three judges combined). [[projects/envos]]'s audits did concrete work: certification, re-derivation, and the archive challenges surfaced 11 defects, 7 of which had already produced scored verdicts under defective code. And [[projects/pre-crime-for-agents]] supplies the calibration every instrument claim needs: its activation probe scores AUROC 0.98 per leaking call, but a trained bag-of-words text classifier on the same calls scores 0.96 — most of the fancy instrument's lead over a zero-shot monitor comes from *training on labelled calls*, not from activations. Evaluating the evaluator changed what the result was evidence *for*.

[[benchmarks/multiverse]] ([preprint](https://arxiv.org/html/2611.37957v1)): A reproducible service simulator can separate a successful write from an agent claim of completion while keeping provider outages out of the same error bucket. MultiVerse combines state assertions with steering and clarification tests; those scores apply to its implemented endpoints and should not be read as accuracy on live services.

**Testing transfer and isolating feedback.** [[projects/dr-tulu2]] holds training questions fixed across simulated and live search, then compares both on the same live assessments; this supplies a measured transfer case rather than treating a simulation score as live evidence. [[projects/codingdino]] varies access to render feedback and model training in separate comparisons, helping distinguish what a harness supplies from what trained weights retain. Its render metrics do not establish program editability.

**Freeze retrieval to locate environment failure.** [[benchmarks/evidencequest]] uses a frozen snapshot beside live runs; the pooled local/live gap in its paired sample came from runs classified as search-degraded ([§4.3](https://arxiv.org/html/2612.16826v1)). Report live results as well as offline scores: the snapshot removes a service dependency from the measurement, not from production.

## Failure modes and bounds

[[evaluations/synthetic-benchmark-behavioral-fidelity]] ([study](https://arxiv.org/html/2612.44534v1), Table 2) finds matched accepted/rejected groups have distances to a simulated reference equivalent within a preregistered ±5-point margin, while both are far from the reference. Only 46–68% of rejected pairs enter the matched analysis and a different weighting changes one verdict. Equal distance does not imply equal behavior, and neither proves that the simulated reference represents production. Compare [[projects/benchsage]]'s separate discrimination and outcome-validity checks.

The concept layer names five discounts, and every project in this bucket pays at least one.

**[[concepts/evaluator-circularity]] — the contestant inside the grading path.** [[projects/webanything]]'s builder and verifier are same-family models ("their independence is contextual and procedural, not model-diverse"), and the same model judges its downstream benchmark. [[projects/codespecweave]]'s training set and benchmark come from one pipeline with one vendor's models as construction agents, solvers, and trained backbones, so part of its on-benchmark gain may be train/test distribution match. [[projects/intent-loss-in-smart-contract-synthesis]] is self-referential at study level — baseline, prior benchmark, and proposed pipeline are one team's systems — and its cleanest anchor is therefore the gap over plain one-shot generation, not over its own predecessor. [[projects/seq-k]] is the concept's boundary case: frontier-LLM graders from the same families as the actors and critics — family overlap only, recorded to mark where the term stops explaining anything. The bound from inside the evidence: a single circular grader applied to all contenders preserves within-study fairness while shifting every absolute level by an unmeasured amount, so circular numbers are weakest exactly where most quoted — as absolute quality.

**[[concepts/ground-truth-fallibility]] — the standard is an artifact too.** [[projects/vericua]]'s adjudicator confirmed 51 of 81 flagged verdict–gold contradictions: where a strong checker disagrees with official gold, gold was the wrong side roughly two times in three. [[projects/codespecweave]]'s 73.9% is fallibility measured at construction scale, before filtering. [[projects/intent-loss-in-smart-contract-synthesis]] scores against a corpus that is itself noisy — 35.1% of its contracts contain placeholder markers — and counts mistakes no transaction sequence exposes, the best oracle's rate over *all* planted mistakes is 65.2%, not the 87.5% headline over exposed ones. The bound: fallibility is correctable in one direction — adjudication resolved most flagged contradictions — so noisy gold degrades precision rather than voiding measurement; but any score difference smaller than the standard's own error is not interpretable as a system difference.

**[[concepts/protocol-relative-scores]] — the number is a joint property.** Beyond the seq-k and intent-loss cases above: [[projects/webanything]]'s widest fidelity gap sits on a metric whose source side was replayed with JavaScript disabled while the mirror side was captured with it enabled, and its format-relaxed rescoring (Retrieve passes rising from 12.00% to 32.31%) was applied only to the fine-tuned model's outputs, with no relaxed baseline — a convention change that cannot support a comparison. [[projects/angler]]'s click-through rate is the same dial in metric-choice form. The concept's own internal bound matters: in intent-loss, rankings were stable across every scoring rule tried while magnitudes moved by 16 points — magnitudes and pass rates are always protocol-relative; rankings are protocol-relative when the convention changes what is attempted or which outcome dimension headlines, not, on this evidence, when identical outputs are merely re-scored.

**[[concepts/comparator-construction-shapes-margins]] — the opponent was built by one side.** [[projects/angler]]'s sole experimental comparator "selects one of the remaining candidates uniformly at random," a deliberately weak search policy: the +5.12-point headline measures adaptivity against random selection, not against the best alternative attacker, and competing adaptive systems appear only in a feature matrix. [[projects/vericua]]'s baselines are the authors' re-implementations, two of them reduced — one judge's four-stage pipeline collapsed into a single call, another's cut from six milestones to four — and restoring a baseline's budget measurably raised its score. [[projects/codespecweave]] is the benchmark-provenance mode: the margin is partly over a yardstick from the method's own supply chain. No page in the set re-runs an original system in original form beside its re-implementation, so the construction share of any margin is nowhere quantified.

**[[concepts/validation-tier-gap]] — framing above the evidence tier, and the simulation discipline.** Simulation results require explicit transfer limits. [[projects/angler]]'s nine "websites" are synthetic clones, not the real services they are named for, and transfer of the measured rates to real sites or other scaffolds is untested. [[projects/webanything]]'s headline count — 244 artifacts — is an inventory count: quality evidence covers roughly ten sites, and 131 of the 244 received no review beyond an HTTP 200 and a homepage screenshot. [[projects/pre-crime-for-agents]] claims forecasting in its framing while its episode-level prediction sits near chance (AUROC 0.53 and 0.61); the supported claim is last-second detection. [[projects/intent-loss-in-smart-contract-synthesis]]'s elicitation gains are, by the authors' own statement, optimistic estimates, because the simulated client answers by reading the very contract fidelity is scored against. The tier discipline follows: a score earned in a clone, an emulator, a mock, or against a simulated stakeholder is evidence *at that tier*; it does not transfer upward by naming, and a framing that invites the higher tier without populating it has a gap whether or not any number is wrong. [[projects/envos]] is the corpus's counter-example — it refuses to pool its results into a model ranking and scopes its claims to what its conditions actually manipulated.

**The global bound.** Every result synthesised here is author-reported from a single-team preprint, unreplicated, and several of the strongest effects rest on small samples (ten to sixteen paired instances in [[projects/envos]]'s prospective blocks; 100 tasks in [[projects/codespecweave]]'s benchmark; 26–38 leaking calls behind [[projects/pre-crime-for-agents]]'s test headlines). The evaluation craft is real; its numbers should be carried at the weight their own pages assign them.

## Open questions

- The size of the circularity bias is unmeasured everywhere: no page re-grades the same outputs with a fully external grader. What fraction of the reported gains survives external re-grading?
- Is there a mandatory convention checklist — scoring rule, feedback mode, denominators, interface and observation coverage, comparator construction — below which a headline number should be treated as unquotable? The pages agree conventions must be reported; none proposes the list.
- DR Tulu 2 tests transfer for research search, not for arbitrary cloned transactional services. For the latter, compare matched tasks on the real service only with permission and report accuracy and operating cost separately.
- [[projects/envos]] proposes certified non-stationary environments as training grounds; whether training in certified simulated change improves agents is explicitly untested. The evaluation infrastructure's payoff claim is itself an unevaluated claim.
- Verification quality scales with cost ([[projects/vericua]] at roughly 10× a judge's tokens; [[projects/envos]]'s full apparatus). Where is the knee — which of these gates buys the most error detection per unit cost when a pipeline can afford only one?

## Evidence status

Measurements are attributed to their authors or vendors at the point of use. The cross-project comparisons are analyst interpretations, not new experiments or evidence of a shared implementation. No independent replication is cited.

### Normalized trajectories versus executable task acceptance

[[projects/coding-agent-behavioral-trajectories]] ([November 12 paper](https://arxiv.org/abs/2611.17440)) analyzes 143,209 traces from 125 agent configurations with a deterministic parser that maps heterogeneous calls to repository search, file editing and test execution. The authors audit 500 events against a six-model consensus and show that similar solve rates can conceal different behaviors. This complements [[projects/procgrep]], which induces procedural fingerprints from a different corpus and representation; neither study proves that a fingerprint causes superior outcomes. The paper explicitly leaves cross-repository task composition incompletely controlled.

**Acceptance granularity also matters.** [[projects/abc-bench-backend-coding]] ([ACL Findings paper](https://aclanthology.org/2026.findings-acl.1142/)) requires deployed backend services and external API tests for 224 tasks across eight languages and 19 frameworks; patch correctness alone does not imply a running service. [[projects/agenticdatabench]] ([July study](https://arxiv.org/abs/2607.01647)) tests data-agent skill compositions across 15 domains with fine-grained reference labels and some withheld tasks. These instruments differ in task distribution, acceptance oracle and coverage; their scores are not interchangeable. A useful controlled study freezes tasks and harness budgets, then measures trajectory patterns alongside independently verified outputs, separately reporting deployment/setup failures and untested skill combinations.


## Operational boundaries — November 2026

**Public artifact identity is part of the evaluation protocol.** [[benchmarks/vthinker-vtbench-dataset-correction]] records the maintainers' November 19 disclosure that a downloadable VTBench Instruction-Guided Interaction subset was a non-final export different from the one used for experiments ([project notice](https://github.com/We-Math/V-Thinker)). This is a concrete case of [[concepts/ground-truth-fallibility]]: even an executable benchmark cannot support public reproduction if its dataset revision and judge configuration are not the reported ones. It does not prove all VTBench results wrong; it means comparisons using the affected public export should be withheld until a corrected, pinned artifact is available. Record checksums, subset IDs and grader versions before scoring.


### Reproducible evaluation requires artifact and grader identity

The [[benchmarks/vthinker-vtbench-dataset-correction]] disclosure illustrates a mismatch between the public dataset export and the artifact reportedly used for experiments. This is an **artifact-identity** failure; it should not be conflated with wrong reference labels ([[concepts/ground-truth-fallibility]]) or changes in scoring convention ([[concepts/protocol-relative-scores]]). A complete benchmark result identifies: immutable dataset revision and per-subset digest, task inclusion/exclusion rules, grader source/version and configuration, model and harness versions, tool/environment snapshot, seeds and attempt budget, and aggregation script. Where artifacts cannot be pinned, label comparisons provisional.

**Proposed correction-case audit:** Obtain the original and corrected public exports if both become available, hash and diff records, classify label/content/split changes, rerun a fixed baseline under the original grader and a pinned grader, and report score differences by cause. Until corrected artifacts and matching experimental configuration are available, do not infer a numerical effect from the notice alone. This audit has not been run.

### Matched goals do not make interfaces interchangeable

[[benchmarks/screenplay-computer-use]] changes observations and action affordances together while preserving matched goals and native outcome verification ([preprint](https://arxiv.org/html/2612.22981v1), Table 4). Rankings and task-level outcomes move differently. Report paired disagreements before attributing the gap to visual grounding alone.

[[projects/sakana-code]] reports a matched-model harness comparison with a change in relative ordering across effort settings. Its [release table](https://sakana.ai/sakana-code-release/) excludes a suite with inconsistent network isolation. Document those conditions before presenting a cross-harness average.

[[benchmarks/agent-arena-randomized-work]] uses randomized assignment over user-supplied tasks ([preprint](https://arxiv.org/html/2612.27331v1), §4.3). A later slice varies both model and harness; do not attribute a result from the larger mostly single-harness corpus to the harness comparison.
