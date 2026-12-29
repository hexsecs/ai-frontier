---
uid: 64752900-90b7-4acd-b0c4-dbdfcf87923a
title: "TriggerDSL"
summary: "A restricted continuation contract with source-completeness checks, durable wake occurrences and prepared sleep."
type: project
created: 2026-12-29
updated: 2026-12-29
depth: full
sources:
  - url: https://arxiv.org/html/2612.45175v1
    retrieved: 2026-12-29
---

# TriggerDSL

## Mechanism and evidence

[Real Work Takes Time / TriggerDSL](https://arxiv.org/html/2612.45175v1) (Singh, December 28) proposes bounded reasoning episodes separated by a conventional supervisor that maintains checkpoint and trigger state. Distinct occurrences carry source cursor and trigger version; suppression does not collapse two occurrences of the same reason. An absence predicate needs source activation before the interval and a watermark covering its end; otherwise its result is unknown. An episode commits the checkpoint and outbox atomically, and the supervisor arms the trigger before dormancy. The author reports 7,000 generated differential traces and 14,000 restart/irrelevance checks, plus exact matching on 96 synthetic persistence traces (12 Kubernetes Mixin development rules, 72 required events; Table 1). These are not independently collected policies or PromQL execution. Nine deterministic single-host SQLite stress runs across 96 forced process terminations finish with one armed trigger and no pending outbox (Appendix B). A supervisor outage still produces a temporary coverage gap. In the bounded effect model a ledger alone duplicates in two of twelve schedules; ledger plus a sink honoring stable idempotency keys duplicates in none. Model-generated triggers, long-run task completion, distributed faults and authority refresh are untested; implementation artifacts are not public.

## Engineering implications

[[projects/agno]] documents editable queued intent before execution, while [[projects/triggerdsl]] concerns the conditions for future continuation. A retained objective is not equivalent to an armed wake, and a stable wake is not evidence a destination effect occurred. Compare [[concepts/replay-idempotency-and-effect-semantics]] and [[techniques/durable-agent-execution]].

**Proposed test:** In a disposable scheduler, inject missing source initialization, duplicate events, two occurrences during cooldown, and process failure between checkpoint and arm. Measure false/missed occurrences and time without coverage, not just final recovery. Use a mock sink with operation IDs and compare ledger-only with destination deduplication.
