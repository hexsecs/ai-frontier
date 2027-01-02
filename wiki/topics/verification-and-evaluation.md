---
type: index
title: "Verification and evaluation"
summary: "Establish success and compare evidence under explicit measurement conditions."
---

# Verification and evaluation

What establishes task success, how reliable is the grader, and when can scores be compared?

[[projects/sqz-context-compression]] offers a useful negative-control question: does compressing observed tool output preserve enough information to pass independent task acceptance? [[techniques/evaluation-and-simulation]] specifies separate token, diagnostic and outcome measurements. [[case-studies/puq-code-harness-cost]] illustrates why token categories and acceptance must both be logged: changing the harness can lower estimated cost while passing the same bounded workload, but this does not establish production-quality parity on other tasks.

[[projects/academic-literature-skill]] makes reference identities checkable without proving the claims, and [[benchmarks/frontiercutbench]] checks that videos decode before scoring their editing. [[projects/swelsp-symbol-navigation]] measures API cost and accepted patches separately while varying code navigation.

## Start here

[[concepts/contracts-and-compositional-correctness]] distinguishes local checks from integrated obligations. [[projects/alphaproof-code]] supplies a formal-checking example bounded by specification trust in [[concepts/scoped-assurance]].

1. [[concepts/verified-completion-vs-apparent-success]] — Ask what outcome was independently checked.
2. [[concepts/scoped-assurance]] — Bound the result by the scope exercised.
3. [[concepts/protocol-relative-scores]] — Match feedback, attempts, budgets and scoring rules.
4. [[techniques/verification-and-evidence]] — Select concrete checking mechanisms.

## Choose the right evidence question

| Question | Reading |
|---|---|
| Is the judge inside the system being graded? | [[concepts/evaluator-circularity]] |
| Is the reference itself reliable? | [[concepts/ground-truth-fallibility]] |
| Was the comparator faithfully constructed? | [[concepts/comparator-construction-shapes-margins]] |
| Does the framing exceed the evidence tier? | [[concepts/validation-tier-gap]] |
| Can the output be traced to its origins? | [[techniques/artifact-and-claim-provenance]] |
| What should happen when evidence is insufficient? | [[concepts/abstention-as-first-class-verdict]] |

[[projects/editrl]] separates type and behavioral checks when training on historical edits; [[evaluations/coding-agent-convergence]] shows agreement can reproduce failures and requires independent acceptance. [[benchmarks/researchtree]] tests reconstruction at atomic and whole-paper scales; supplied premises and reference-route grading limit the inference.

## Instruments, counterexamples and tests

[[evaluations/pretraining-loss-and-agent-capability]] separates lower next-token loss from acceptance of a downstream task. [[projects/step-limit-leaderboards]] goes a step further: on the same capped coding runs, grading the available worktree rather than the submission can change the preferred model. [[projects/repo2reproduce]] separates successful execution from whether the specified scientific claim matched. Match the evidence to the decision before choosing a score. [[benchmarks/agentic-science-playground]] treats the amount of interactive feedback as an experimental variable; [[case-studies/coding-agents-social-science-field-trial]] shows why local task activity and end-to-end output need separate endpoints.

[[projects/duoarchitect]] shows a separation between local diagnostic proxies and the official simulator, while [[projects/frostbite]] illustrates how a pre-silicon estimate is bounded by workload and baseline construction.

[[benchmarks/index]] groups instruments by what they measure. [[projects/assuring-ai-written-software]] provides a field case about the gap between declared and executed safeguards; it is not a population estimate. [[experiments/independent-acceptance-regression-ingestion]] specifies a proposed blind acceptance test. [[topics/coordination-and-orchestration]] explains additional controls needed when evaluating teams.

[[benchmarks/muddlebench]] compares underspecified requests where the agent can infer the missing detail with requests that require clarification before acting. [[benchmarks/pingparty]] compares simulated workflows with paused and live clocks to separate planning errors from deadline misses. [[evaluations/agentic-benchmark-construction]] explains how to check the grader itself before interpreting either result.

[[projects/dr-tulu2]] shows how to measure transfer from simulated research training to live search. [[projects/codingdino]] separates inference feedback from training in visual reconstruction, and [[projects/tensorlean]] distinguishes supported inputs from complete proofs. Those are three different kinds of boundaries, not interchangeable scores.

## Execution behavior and real-world acceptance

[[projects/coding-agent-behavioral-trajectories]] makes normalized agent actions observable without treating them as proof of success; compare [[projects/procgrep]] for a distinct fingerprinting method. [[projects/abc-bench-backend-coding]] moves acceptance to deployed services and external API tests, while [[projects/agenticdatabench]] evaluates coverage across data-workflow skill combinations. These are different measurement constructs, not comparable leaderboard scores.

[[projects/agl-skill]] exposes the risk of rewarding evaluation-specific shortcuts, while [[projects/agentic-harness-engineering-beta]] separates requirement-based selection from measurement on held-out tasks.

## When should a coding agent stop?

[[projects/done-but-still-working]] measures intermediate patches against hidden tests; its twice-green self-test stop policy saved cost but did not establish non-inferior patch quality. See [[concepts/verified-completion-vs-apparent-success]] for why a local green check cannot certify final acceptance.

[[benchmarks/search-engine-bench]] keeps public development queries separate from a fresh private verification run; validity and compliance gate a continuous search-utility score. By contrast, [[benchmarks/spec2repo]] distinguishes individual test passes from complete delivery. [[benchmarks/deepswe-pro]] tests selected interacting code requirements, where constituent checks can pass even when a joint obligation fails. [[evaluations/gui-pixel-memory]] asks whether the injected memory representation was actually necessary before interpreting a screenshot gain.

[[evaluations/harnesstax]] pairs same-model task acceptance with cost across different harnesses, complementing the within-harness interventions in [[case-studies/puq-code-harness-cost]]. An unresolved success difference is not equivalent performance.

[[evaluations/harness-leaderboard]] distinguishes reliable repeated wins from one-off success and documents exclusions that change the ranking without a harness update. [[benchmarks/mini-frontier-lab]] asks a different question: whether a deliverable remains useful when it becomes the next research stage’s actual input. Pin the measurement instrument for time comparisons and grade the full handoff separately from isolated stages.

## Physical-control acceptance

[[projects/forceharness]] reports contact-rich real-arm and simulation outcomes under a frozen multimodal model, with fast force regulation inside local tools. Its evidence is task-specific and author-reported; see [[techniques/embodied-and-scientific-agents]] for distinctions between physical and simulated evaluation tiers.


[[benchmarks/vthinker-vtbench-dataset-correction]] illustrates why public dataset versions must match reported evaluation artifacts before claiming reproducibility. See [[techniques/evaluation-and-simulation]].

[[projects/the-agentic-scientist]] coordinates staged research with rubric checks; evaluate the scientific conclusions independently of workflow compliance.

## Engineering and structured-output acceptance

[[projects/engineagent]] distinguishes device execution and reference-output agreement from successful code generation. [[projects/dr-rtl]] illustrates timing and area acceptance, which does not substitute for functional or security validation. [[projects/tiga]] motivates measuring structural and semantic taxonomy quality separately. Compare these acceptance boundaries in [[briefings/2026/11/2026-11-15]].

[[projects/coding-agents-for-automatic-algorithm-design]] separates solver feasibility, performance on common cases and coverage over the full held-out workload. [[projects/lightspeed-kernel-optimizer]] adds unchanged-code controls, paired GPU timing and numerical acceptance checks. Check the coverage, measurement instrument and search budget before comparing optimization workflows.

[[projects/autospec]] illustrates a bounded example of [[concepts/scoped-assurance]]. The translator can also be part of the assurance boundary. AutoSpec's floating-point retargeting preserves computational structure while replacing the selected operations' semantics. A verified Lean theorem is therefore bounded by the retargeted numerical model, not the corresponding Rust machine execution. Specify the semantic bridge separately before promoting that proof to a machine-level assurance claim.

[[benchmarks/multiverse]] illustrates a bounded example of [[techniques/evaluation-and-simulation]]. A reproducible service simulator can separate a successful write from an agent claim of completion while keeping provider outages out of the same error bucket. MultiVerse combines state assertions with steering and clarification tests; those scores apply to its implemented endpoints and should not be read as accuracy on live services.

### Does the tool catalog cover the job?

[[case-studies/agentic-task-ecosystem]] distinguishes a published tool, an intermediate operation, and a tool that claims to cover a complete occupational task. The study measures catalog supply, not execution. For a deployment, check whether the authorized tools can be composed into the requested result and grade that result independently.

### Did the agent fail, or did its search backend?

[[benchmarks/evidencequest]] pairs frozen retrieval with a live run. Use its design to distinguish a stable capability estimate from the complete service outcome.

### Will the ranking survive a new interface?

[[benchmarks/screenplay-computer-use]] preserves matched game goals and outcome checks but changes both observation and action. Inspect paired disagreements before extrapolating from a text or GUI ranking.

### Is the comparison measuring the harness?

[[projects/sakana-code]] varies the harness at matched model and effort settings. Compare results by suite and check that network isolation is identical before interpreting the mean.

### Does early feedback predict final acceptance?

[[projects/codeverifier-evolving-states]] separates verdict accuracy from repair localization; [[evaluations/coding-agent-process-rule-transfer]] separates process violations from task correctness. Test both against a separate final outcome.

### What changes when work is supplied by users?

[[benchmarks/agent-arena-randomized-work]] randomizes configuration rather than fixing the work. Compare the sampling and acceptance tradeoffs with [[projects/sakana-code]].

- [[evaluations/skill-library-verification-scope]], [[case-studies/cfd-port-bitwise-validation]], and [[benchmarks/swe-sweep-gui]] — Decide whether a gap is in the verification procedure, test conditions, or what the observer can see.

- [[benchmarks/senior-swe-bench]], [[projects/raven-review]], [[evaluations/verification-loop-placement]], and [[benchmarks/beyonddrc]] — Test adaptive graders, learned review procedures, repair interference, and hidden physical checks.

- [[evaluations/audit-starvation]] — Check which violation types an oversight budget neglects. Compare [[techniques/verification-and-evidence]].

- [[benchmarks/evalogy]] — Measure what an evaluation cannot see. Compare [[techniques/verification-and-evidence]].

- [[benchmarks/digital-tycho]] — Grade discovery separately from fitting a familiar model. Compare [[techniques/evaluation-and-simulation]].

- [[projects/ccv]] — Check agreement across representations, not just votes.

- [[projects/benchsage]] — Evaluate the generated benchmark, not just the agents it grades.

- [[benchmarks/evolvingresearch]] — Version the active requirements as the user changes direction.

- [[projects/evidence-carrying-agent-harness]] — Measure what a completion claim tells the developer.

- [[evaluations/synthetic-benchmark-behavioral-fidelity]] — Test validator selection against measured behavior.

- [[benchmarks/livetrainbench]] — Measure the effect of intervening during a live training run.

- [[projects/swe-xplorer]] — Reuse search evidence without equating repository state with environment state.

- [[projects/flashcodereview]] — Gather shared review evidence before parallel diagnosis.

- [[evaluations/coding-agent-run-to-run-variance]] — Separate oracle candidate coverage from practical selection.

- [[evaluations/second-look-tool-checks]] — Evaluate timing and evidence content as separate interventions.

- [[benchmarks/realcodebench]] — Scores coding-agent delivery at successive checkpoints against requirements active at each turn.

- [[benchmarks/carrybench]] — Measures the burden of understanding, reusing and testing frozen generated code with fixed downstream maintainers.

- [[projects/bounded-observation-web-testing]] — Defines evidence-limited web-test outcomes with bounded causal observations, negative constraints and explicit cleanup.

- [[benchmarks/misroute]] — Calibrate route change against neutral repeat variation and outcome equivalence.
