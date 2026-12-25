---
uid: d37798a4-b78e-4de9-aa36-73ec2775582d
title: "Budgeted policy leases"
summary: "Models conditional offline authorization using enforced, expiring policy commitments rather than stale cached verdicts."
type: project
created: 2026-12-25
updated: 2026-12-25
depth: full
sources:
  - url: https://arxiv.org/html/2612.41317v1
    retrieved: 2026-12-25
---

# Budgeted policy leases

## Mechanism and evidence

Kurni and Krishnamaneni's December 24 [preprint](https://arxiv.org/html/2612.41317v1) selects expiring predicate commitments under a budget and a flexibility floor, then certifies ALLOW or DENY only when the result is invariant across compatible policy states. Unknown requests abstain. In three scripted episodes (240 proposals each), enforced leases give 92 allows, 183 denials and 445 abstentions with no false allow or deny (§X, Table X); stale-cache authorization makes 136 false allows on paired attempted updates, or 118 on the matched lease-enforced states. The authority rejects 13 of 78 update attempts; the deny-weighted episode certifies zero allows despite optimizing the weighted objective. The rule requires actual authority enforcement and expiry; no LLM, production runtime, real effects or physical devices were evaluated. The counts are simulated authorization decisions, not task success or security incident rates.

## Engineering implications

Compare [[projects/active-sec-harness]]: an external reference monitor locates the enforcement boundary, while leases constrain the authority's future state. A cache carries information but does not impose such a commitment. Policy-certified eligibility cannot guarantee safe sequencing or effect-side authorization. See [[concepts/delegated-authority-and-revocation]].

**Proposed test:** Use a mock authorization service with a logical clock and finite predicates. Replay the same requests and attempted policy changes under fail-closed, cache and enforced-lease policies; measure correct allows, abstentions, blocked updates, expiry and explicitly excluded emergency-revocable rights.
