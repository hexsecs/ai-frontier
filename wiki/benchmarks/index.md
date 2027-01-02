---
type: index
title: Benchmarks
---

# Benchmarks

Choose an instrument by its tasks and acceptance rules. Scores across these protocols are not a common ranking; see [[concepts/protocol-relative-scores]].

- [[projects/tandembench|TandemBench]] — Benchmark that asks decision models to pick optimal two-agent cooking plans and to notice when every supplied plan is suboptimal.
- [[projects/masbench|MASBench]] — Multi-agent collaboration benchmark that isolates protocol, memory and routing effects under deliberately partial observability.
- [[projects/st-bench|ST-Bench]] — Benchmark of 100 Earth-science analysis tasks and 2,067 queries measuring whether multi-agent systems beat a single agent, and at what cost.
- [[projects/weavebench|WeaveBench]] — Peer-reviewed EMNLP 2026 benchmark of 114 hybrid GUI/CLI/code desktop tasks with a trajectory-aware judge; best model-runtime PassRate 41.2%.
- [[projects/crossswe|CrossSWE]] — Benchmark of 171 real-world cross-repository joint-development tasks where only coordinated changes across interdependent repositories pass.
- [[projects/agentswe|AgentSWE]] — Benchmark of 25 commissions testing whether coding agents deliver the agent a natural-language requirement describes, graded on held-out cases.
- [[projects/agenticbench|AgenticBench]] — Independent rolling benchmark that scores AI coding-agent harnesses on what they do with local files, egress, telemetry and secrets.
- [[projects/cyber-model-arena|Cyber Model Arena]] — Wiz-operated offensive-security benchmark: 59 harness–model agents on 327 isolated challenges across code, API, web and cloud tasks, graded by deterministic code with success plotted against cost.
- [[projects/codespecweave|When Requirements Interact: Scaling Long-Horizon Coding via Interdependent Specifications]] — Synthetic coding tasks with interdependent requirements, grounded in real-repo seeds; 73.9% of pilot candidates had flawed tests.
- [[projects/dynarev|DynaRev: Benchmarking Web Agents under Dynamic Goal Revision]] — DynaRev: 181-task web-agent benchmark delivering additive and override goal revisions at semantic milestones, scored for correctness, responsiveness, and cost.
- [[projects/envos|EnvOS: Auditing Computer-Use Agents When the World Moves On — Phenomenon-Based Task Construction, Certification, and Evidence-Based Evaluation]] — Framework that builds and certifies computer-use environments changing mid-task, then audits each verdict from archived evidence; tested on stale values.
- [[projects/seq-k|Seq@K: Evaluating Language Models Under Sequential Feedback]] — Evaluation protocol measuring whether a model solves a task within K sequential attempts, given feedback after each failure; rankings diverge from Pass@K.
- [[projects/prefix-executability|Prefix Executability: Evaluating Tool-Using Agents Beyond Final Success]] — Successful episodes often pass through invalid prefixes: final success and prefix executability rank the same agents differently.
- [[projects/fincosmos|FINCOSMOS: An Open-World Evaluation Paradigm for Agents in Finance]] — Open-world agent benchmark for finance: hidden intent, self-sourced Web data, point-in-time backtests and 15 veto checks; no session accepted in 150 runs.
- [[projects/expertcrowd-swe|ExpertCrowd-SWE]] — One hundred expert-authored engineering tasks use calibrated executable graders and must-pass merge blockers.
- [[projects/workflowarena|WorkflowArena: Executable Multi-Agent Orchestration]] — A 145-task benchmark evaluates model-authored worker delegation, workflow organization and integrated deliverable verification.
- [[projects/serverbench|ServerBench: Agent-Designed LLM Serving Systems]] — Coding agents optimize LLM serving systems under verified workload, latency and GPU-cost constraints.

- [[projects/abc-bench-backend-coding|ABC-Bench]] — External API acceptance for deployed backend services across eight languages and 19 frameworks.
- [[projects/agenticdatabench|AgenticDataBench]] — Fine-grained data-science skill coverage and workflow scoring across 15 domains.


- [VTBench public dataset correction](./vthinker-vtbench-dataset-correction.md) — Non-final public interaction subset disclosed November 19; benchmark version integrity.

- [[benchmarks/multiverse]] — MultiVerse measures cross-service completion, behavioral instructions and clarification under reproducible service simulations.
- [[benchmarks/siren|Siren]] — Agent boundary adherence and subsequent behavior, measured separately from task success.

- [MuddleBench](./muddlebench.md) — Matched request variants distinguish ambiguity resolved by context from missing information that changes the right action.

- [PingParty](./pingparty.md) — Cooperative simulations compare paused and live execution to measure the cost of inference and communication latency.

- [[benchmarks/dejavubench]] — Separates cross-task experience transfer from the use of memory and feedback across retries.
- [[benchmarks/agentic-science-playground]] — Varies verifier feedback and distinguishes artifact scores from process audits.

- [[benchmarks/spec2repo]] — Separates passing tests, delivered capabilities and fully resolved repository specifications.
- [[benchmarks/her-bench]] — Tests agent-built research harnesses on tasks from withheld source papers.
- [[benchmarks/cooperation-bench]] — Tests inquiry, decision timing and notification with simulated colleagues.
- [[benchmarks/recall-eval]] — Message-level retrieval for coding-agent traces.
- [[benchmarks/search-engine-bench]] — Search deliverables tested on private queries under constraints.
- [[benchmarks/unagi]] — Human supervision load and verified coding progress.
- [[benchmarks/whos-asking]] — Role-conditioned diagnostic evidence and recommended actions.
- [[benchmarks/mini-frontier-lab]] — Independent AI research tasks and a chained language-model training evaluation.

- [[benchmarks/evidencequest]] — Frozen versus live search on numeric evidence chains.

- [[benchmarks/screenplay-computer-use]] — Pairs graphical and symbolic interaction on matched game tasks.

- [[benchmarks/agent-arena-randomized-work]] — Randomized components in live user-supplied work.

- [[benchmarks/frontiercutbench]] — Grades produced video across deterministic and editorial tasks.

- [[benchmarks/swe-sweep-gui]] — Black-box Linux application bug discovery.

- [[benchmarks/senior-swe-bench]] — Adaptive behavioral verification and graded code quality for underspecified engineering tasks.

- [[benchmarks/beyonddrc]] — Analog layout evaluation under held-out physical stress.

- [[benchmarks/deepswe-pro]] — Hidden multi-language coding requirements and selected interaction checks.

- [[benchmarks/researchtree]] — Reference-derivation reconstruction at different decomposition levels.

- [[benchmarks/evalogy]] — Derives deterministic probes from a reference ontology and measures which class-specific detections disappear under ablation.

- [[benchmarks/digital-tycho]] — Tests active observations in simulated planetary systems and distinguishes numerical agreement from identifying the underlying law.

- [[benchmarks/rsibench]] — Measures held-out gains and regressions when fixed-weight agents edit designated components of their own Pi harnesses.

- [[benchmarks/repair-the-repair]] — Evaluates one-step repair from coding-agent states that pass target tests while regressing previously working behavior.

- [[benchmarks/evolvingresearch]] — Measures continuing and newly applicable requirements and scope compliance across predefined multi-turn deep-research tasks.

- [[benchmarks/livetrainbench]] — Evaluates agents supervising one live, sandboxed training run under anonymized telemetry and reproducible counterfactual replays.

- [[benchmarks/realcodebench]] — Scores coding-agent delivery at successive checkpoints against requirements active at each turn.

- [[benchmarks/carrybench]] — Measures the burden of understanding, reusing and testing frozen generated code with fixed downstream maintainers.

- [[benchmarks/dclar-bench]] — Separates stakeholder choice clarification from patch realization under ambiguous coding requirements.

- [[benchmarks/claim-vs-state-recovery]] — Fault-injection benchmark separating committed effects, completion claims and peer approval under missing or stale receipts.

- [[benchmarks/misroute]] — Tests outcome equivalence alongside tool-route changes exceeding ordinary matched-repeat variation.

- [[benchmarks/mas-world]] — Measures large shared-world construction tasks under fixed-time and fixed-round team budgets with distinct block and view scores.
