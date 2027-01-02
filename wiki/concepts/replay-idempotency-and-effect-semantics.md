---
uid: c6ebb2a0-7beb-46e6-9025-7571992588d5
title: Replay, idempotency and effect semantics
summary: Distinguish rebuilding history, retrying an operation and repeating its intended effect safely.
type: concept
created: '2026-11-16'
updated: 2027-01-02
depth: full
sources:
- url: https://arxiv.org/html/2612.45840v1
  retrieved: 2027-01-02
- url: https://arxiv.org/html/2612.47799v1
  retrieved: 2026-12-31
- url: https://arxiv.org/html/2612.46686v1
  retrieved: 2026-12-30
- https://github.com/crewAIInc/crewAI/blob/1.15.55/lib/crewai/tests/agents/test_tool_approval.py
- https://github.com/crewAIInc/crewAI/blob/1.15.55/lib/crewai/src/crewai/utilities/tool_result_artifacts.py
- https://github.com/openai/openai-agents-python/releases/tag/v0.29.0
- https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2
- https://raw.githubusercontent.com/rivet-dev/agents/21c248b1d1d8c3a9d6c1cc7b85531a4a2d0e5c50/docs/content/guides/durable-ai-agents.mdx
- https://github.com/vercel-labs/agent-browser/releases/tag/v0.42.0
- https://raw.githubusercontent.com/agentclientprotocol/agent-client-protocol/4aab69b4e6bcb53965ff5b1141d2f04a62a25c6c/CHANGELOG.md
---

# Replay, idempotency and effect semantics

## Definitions

[[projects/harnesscheck-interrupted-tool-calls]] ([study](https://arxiv.org/html/2612.46686v1), Table 9) directly tests the ambiguity of remote in-flight calls: truthful reporting without server status still produces 21/29 repeated operations, whereas truthful reporting with queryable status produces 0/15 in the simulated setting. Cancellation notification is not proof of remote termination. Preserve a stable operation identifier and expose destination state including still-running or unknown; avoid treating no visible result as an absent effect. Repeated-call avoidance and successful eventual completion both need measuring. These controlled Linux/mock-server results do not establish universal recovery or exactly-once delivery.

**Replay** may mean reconstructing state from recorded events or executing a recorded procedure again. Those operations have different effect boundaries. **Retry** is another attempt at an operation whose earlier attempt failed or is uncertain. **Deduplication** recognizes repeated identities. **Idempotency** concerns the intended effect: [RFC 9110 section 9.2.2](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2) defines an HTTP method as idempotent when multiple identical requests have the same intended server effect as one request.

The RFC explicitly permits other per-request effects such as logging and warns against automatically retrying non-idempotent requests without knowing their semantics or whether the original was applied. HTTP method properties do not automatically establish the semantics of every agent tool.

## Three kinds of replay in this corpus

| Mechanism | Example | What it does not establish |
|---|---|---|
| Reconstruct client/session history | [[projects/agent-client-protocol]] documents a replay-complete event. | That an outstanding tool mutation completed or should run again. |
| Resume a persisted call | [[projects/rivet-agents]] distinguishes replay-safe reads, mutations using a persisted idempotency key honored by the destination, and calls not automatically rerun. | Exactly-once effects when the destination ignores the key or the tool's effect declaration is wrong. |
| Execute a saved workflow | [[projects/agent-browser]] tries direct HTTP, in-page requests and recorded browser commands. | Equivalent state, authorization or outcomes under a stale session. |

Sources: [ACP changelog](https://raw.githubusercontent.com/agentclientprotocol/agent-client-protocol/4aab69b4e6bcb53965ff5b1141d2f04a62a25c6c/CHANGELOG.md), [Rivet guide](https://raw.githubusercontent.com/rivet-dev/agents/21c248b1d1d8c3a9d6c1cc7b85531a4a2d0e5c50/docs/content/guides/durable-ai-agents.mdx), [agent-browser v0.42 release](https://github.com/vercel-labs/agent-browser/releases/tag/v0.42.0). The comparison is architectural, not a shared performance result.

## The uncertain-effect interval

Cross-tool fallback changes deduplication scope. [[projects/atos-k0]] ([paper](https://arxiv.org/html/2612.47799v1), §§3–6) derives recovery plans conditional on explicit cross-history guards and closed execution, not endpoint request keys alone. In the 120 constrained task families, exact synthesis completes 103 versus 93 for guard-aware sequential reconciliation without duplicates under the supplied model; unrestricted per-item status makes their recovery rates equal on the factorial grid. An inaccurate guard, stale observation or missing effect invalidates the proof (Table 4). Treat fencing of abandoned workers, sink-level identity and complete effect contracts as prerequisites, and do not treat an impossibility certificate in a bounded model as impossibility under all services.

[[projects/crewai]] 1.15.55 ([tagged approval tests](https://github.com/crewAIInc/crewAI/blob/1.15.55/lib/crewai/tests/agents/test_tool_approval.py)) illustrates the narrower problem of preserving the already-executed prefix through a human-approval pause. Its fixtures retain earlier calls on approval or rejection, and exclude calls after a pause that never ran. A previously approved call fails when the named approval tool is missing or no longer listed at resume. That is a recorded-prefix and revalidation mechanism, not exactly-once remote commit semantics. Temporary result pointers have their own expiration, as the [artifact store](https://github.com/crewAIInc/crewAI/blob/1.15.55/lib/crewai/src/crewai/utilities/tool_result_artifacts.py) shows: recoverability within one execution does not imply durable access after cleanup.

An operation can commit remotely before the caller records its result. A missing result therefore does not distinguish never-started, still-running and already-applied work. Stable operation identity can support deduplication; observing the resulting state can support reconciliation. Neither a persisted transcript nor a deterministic local procedure alone settles the remote outcome.

A separate judge may share the executor's evidence gap. [[benchmarks/claim-vs-state-recovery]] ([Tables 1 and 3](https://arxiv.org/html/2612.45840v1)) reports 2,333/2,400 completions using a privileged receipt policy and 2,232/2,400 for always claiming without replay; the latter produces 168 false claims. Zero false claims under the privileged policy follow from its use of the scoring oracle. In 200 matched synthetic stale-view cases one judge rejects every invalid claim but also every valid one. Distinguish a second opinion from an independent destination observation; when state is unavailable, suspend rather than allowing a consensus verdict to replace a receipt. The simulator is not a proof about real remote effects.

[[projects/openai-agents-sdk]] v0.29.0 documents cancellation acknowledgment before potential cleanup completion and checkpoint-schema compatibility requirements for some new persisted runs ([release notes](https://github.com/openai/openai-agents-python/releases/tag/v0.29.0)). The transport response is not proof that effects have settled; recovery must check whether the selected worker can parse the persisted state as well as observing the destination effect.

[[projects/builderio-agent-native]] supplies an adjacent record about observed-write classification; [[concepts/verified-completion-vs-apparent-success]] explains the evidence requirement. Use [[techniques/durable-agent-execution]] for recovery orchestration and [[techniques/deterministic-workflow-reuse]] for reusable procedure design.

## Limits and proposed test

Do not generalize HTTP idempotency into a guarantee about all mutations, irreversible actions or composed workflows. Compare replay mechanisms against a disposable endpoint with explicit operation IDs. Inject failures before mutation, after mutation and before result persistence; vary destination deduplication support and session freshness. Count duplicate effects, lost effects, unresolved outcomes and authorization violations separately. This is a proposed experiment; no measured reliability is introduced.
