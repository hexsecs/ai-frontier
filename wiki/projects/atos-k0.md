---
uid: a59c2650-7e37-4fbb-9b7f-e98399d9ddd4
title: "Atos-K0: contract-conditional cross-tool recovery"
summary: "Synthesizes and verifies recovery plans for partially executed batches under explicit effect contracts and observation limits."
type: project
created: 2026-12-31
updated: 2026-12-31
depth: full
sources:
  - url: https://arxiv.org/html/2612.47799v1
    retrieved: 2026-12-31
---

# Atos-K0: contract-conditional cross-tool recovery

## Mechanism and evidence

Jiapeng Li's [December 30 paper](https://arxiv.org/html/2612.47799v1) studies a closed partial execution followed by a tool switch. An adapter declares effects that append unconditionally and effects that are guarded across all compatible histories, not merely within one endpoint. For a fixed write plan, the intersection and union of the possible completed-effect sets suffice to assess whether the plan can finish without duplication; branching observation still operates over possible histories (§§3–4). The system emits a policy certificate, bounded impossibility result or unknown; a separate implementation verifies the certificate. The reference runtime journals recovery state and requires a fenced previous worker and consistent observations (§5).

In the author's 288-cell factorial grid, 228 are solvable under the model. With cheap unrestricted per-item observations, guarded sequential and exact synthesis both solve 79.2% of all cells. In 120 separate constrained random families, exact synthesis solves 103/120 (all solvable families) versus 93/120 for guard-aware sequential early stopping, both with no duplicates (Table 3). The paired read cost on the 93 commonly solved families is 1.68 versus 2.19. Native Git tests (six partial histories per regime) also show both methods completing all six mixed-protection histories in at most two reads (Table 2). The broader service experiments use local wrappers and fakeredis, not distributed production SaaS.

In assumption-violation trials, silent lag, omitted effects, false guard declarations and premature key eviction can all produce duplicates if the violation is not detected (Table 4). The theorem is conditional on the adapter contracts, closure and a single fenced recovery writer; it excludes ordered or concurrent effects. The search also reaches its time ceiling at 24 targets in the reported scaling test.

## Engineering implications

[[concepts/replay-idempotency-and-effect-semantics]] distinguishes effect and attempt identity. [[projects/harnesscheck-interrupted-tool-calls]] demonstrates the danger of misleading in-flight status. Atos-K0 begins only after the earlier worker is fenced, and its guarantee depends on semantic contracts for the replacement tool. A verified plan cannot make an inaccurate adapter contract true.

**Proposed test:** In a disposable simulator, interrupt a synthetic batch of idempotent and non-idempotent state changes, vary available status views and key scope, and score exact final state, prefix duplicate count, unnecessary disclosure and safe abstentions. Separately inject stale observations to test contract checks.
