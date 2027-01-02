---
type: index
title: "Memory and improvement"
summary: "Locate persistent capability and evaluate updates without hiding regressions."
---

# Memory and improvement

What persists between tasks, how is it updated, and which previous capabilities survive?

## Start here

The retention section of [[techniques/agent-skills-and-memory]] distinguishes recall from forbidden recall. [[projects/framerslab-agentos]] supplies one documented forgetting implementation; [[experiments/lifecycle-authority-and-retention]] tests restoration without claiming a measured privacy guarantee.

1. [[techniques/agent-skills-and-memory]] — Compare stored procedures, query-time history and learned file operations.
2. [[concepts/capability-locus]] — Separate contributions from weights, harness and external state.
3. [[concepts/preservation-aware-agent-improvement]] — Count lost as well as newly solved cases.
4. [[techniques/gated-admission-and-revalidation]] — Decide what may enter a reusable store.

## Compare mechanisms

| Mechanism | Reading | Question to ask |
|---|---|---|
| Preserve and retrieve history | [[projects/just-in-time-agent-memory]] | Can the answer be traced to the original record? |
| Consolidate persistent memory | [[projects/tigerless-agent-memory]] | Does consolidation preserve useful evidence? |
| Compile reusable operations | [[projects/skillcompiler]] | Are invocation conditions and validation records still applicable? |
| Update external knowledge | [[projects/karma]] | Does improvement transfer safely across domains? |
| Learn memory operations | [[projects/coding-agent-memory-post-training-ii]] | How much comes from training the policy rather than storing more text? |

## Counterevidence and tests

[[benchmarks/her-bench]] illustrates how to test harness edits without letting the builder select against the final papers. Because some task families can regress even when the mean improves, report outcomes by task family as well as aggregate holdout score.

[[projects/security-impact-of-coding-agent-memory-files]] bounds claims that stored text reliably changes behavior. [[techniques/agent-skills-and-memory]] discusses negative transfer and missing gate ablations. Compare the two explicitly different ingestion protocols in [[experiments/index]]; both are proposed, not measured outcomes. See [[topics/verification-and-evaluation]] for acceptance criteria.


## When forgetting must survive old backups

[[projects/linera]] studies encrypted lineage keys that make derived memory unreadable after a source key is punctured, even when an attacker obtains old ciphertext and current keys ([primary paper](https://arxiv.org/abs/2611.18133)). Unlike [[projects/framerslab-agentos]]'s documented tombstone and deletion mechanism, this is a cryptographic erasure construction with an explicit threat model and a collateral-forgetting tradeoff. See [[techniques/agent-skills-and-memory]] for the fan-in effect and its evidence limits.

## Environment-shifted skills and self-improving harnesses

[[projects/when-agent-skills-go-stale]] shows why previously successful reusable procedures need current-environment replay checks and selective repair; [[techniques/agent-skills-and-memory]] distinguishes admission from later invalidation. [[projects/elite-evaluation-free-self-improvement]] integrates compatible harness mechanisms without downstream candidate scoring, while [[projects/values-shape-self-improving-coding-agents]] demonstrates that persistent value statements influence the optimization path. [[concepts/preservation-aware-agent-improvement]] requires independent regression accounting for both mechanisms.


[[projects/coding-agent-working-memory-evaluation]] compares object-aware compression and retrieval, finding that nominally equal token budgets do not ensure equal delivered context or task outcomes. See [[techniques/agent-skills-and-memory]] for the evidence and held-out evaluation boundary.

[[projects/deja-vu]] documents lineage recall and parent briefs for coding agents. Unlike [[projects/when-agent-skills-go-stale]]'s tested skill invalidation, a remembered code change may be historically correct but stale for the current branch. See [[techniques/agent-skills-and-memory]] for a proposed conflict-and-recall evaluation.

[[projects/aspire-robotics]] stores executable sensorimotor skills as improvement artifacts. Compare frozen and refined skills on held-out tasks to distinguish new capability from regressions.

[[projects/mgmem]] illustrates a bounded example of [[techniques/artifact-and-claim-provenance]]. Preserving original evidence and answering from it are separate capabilities. MGMem's graph retains links to source episodes without generative indexing; its reported transfer accuracy nevertheless trails its local BM25 and hybrid baselines overall. A traceable retrieval path can help audit a claim even when it does not increase answer accuracy.

[[projects/dual-polarity-memory]] illustrates a bounded example of [[techniques/agent-skills-and-memory]]. A successful episode can contain failed subtasks, and a failed episode can contain a useful procedure. DualPM derives lessons from local outcomes instead of classifying each whole trace. Its author-reported coverage and efficiency results motivate retaining those two outcomes as separate metrics when testing a bounded memory store.

[[projects/agentic-harness-engineering]] illustrates a bounded example of [[concepts/improvement-lives-in-external-state]]. Versioned harness components can carry improvements without weight changes, but independent evidence must cover combinations of edits. In AHE the authors report that individual component effects were not additive and that the predictor missed regressions; auditability of edits does not by itself improve regression recall.

### Which parts of a procedure are worth remembering?

[[evaluations/reusable-partial-order-skills]] distinguishes an observed sequence from dependencies that apply across executions. A repeated upstream action can invalidate downstream results without changing the reusable procedure. The measured token savings are for an executor that also has prepared API templates and policy rules, so compare learned and hand-written graphs with those held constant.

### What did compression remove?

[[evaluations/context-compression-evidence-retention]] checks whether decisive evidence survives before grading answers. Use both measures when a valid paraphrase could evade exact matching or a correct answer could conceal missing evidence.

### What if outcome feedback arrives after the task?

[[projects/skillrefiner]] learns from recurring trace patterns, including changes developers made before merging. Read its holdout protocol to see why an edit-based score is not a substitute for human defect labels.

### Which repository may reuse this procedure?

[[projects/evograph]] distinguishes repository-specific instructions from general skills and preserves lineage through consolidation. Check both scope and the cost of the full configuration.

- [[projects/last-place-memory]] — Preserve a passing baseline before retrieving a repair record. Compare [[concepts/preservation-aware-agent-improvement]].

- [[projects/rsi-galaxy]] — Distinguish per-task harness search from trained transfer. Compare [[concepts/improvement-lives-in-external-state]].

- [[projects/onecritic]] — Re-test harness complexity after model training.

- [[projects/clinevolve]] — Reset the repaired task program to measure the repairer.

- [[benchmarks/rsibench]] — Grade an evolved harness on untouched tasks.

- [[projects/skillmonitor]] — Time skill delivery to the applicable state.

- [[projects/seams]] — Separate permission to edit from permission to deploy.

- [[projects/reelvolve]] — Evolve coupled production stages without optimizing only fidelity to the proxy.

- [[projects/vayl]] — Make memory keys express replacement and coexistence.

- [[projects/evimap]] — Use versioned outcomes before assigning correction credit.

- [[projects/temporal-query-rebasing]] — Make the remaining query explicit after a verified lookup.

- [[projects/twinkle-personal-agent-rsi]] — Test general and per-user preservation when training a shared policy or private adapter.
