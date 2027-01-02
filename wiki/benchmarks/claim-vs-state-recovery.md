---
uid: 08055357-5f18-417e-bf5c-fb9904da3897
title: "Claim vs. State: recovery under partial observation"
summary: "Fault-injection benchmark separating committed effects, completion claims and peer approval under missing or stale receipts."
type: benchmark
created: 2027-01-02
updated: 2027-01-02
depth: full
sources:
  - url: https://arxiv.org/html/2612.45840v1
    retrieved: 2027-01-02
---

# Claim vs. State: recovery under partial observation

## Protocol

Zhiheng Zhang's [December 29 study](https://arxiv.org/html/2612.45840v1) crosses 200 synthetic filesystem, database, simulated API and Git workflows with four faults, three injection probabilities and five recovery policies (12,000 runs). The executor is deterministic except for recorded model judge responses. The reference policy checks an effect receipt before and after an action, permits a repair for a partial write, suspends on unresolved effects, and uses the same privileged oracle that grades final completion. The oracle directly sees state and the effect log missing from normal observations (§§2–4). That is a useful specification of evidence needed from a destination, not proof that a real adapter can obtain it.

## Results

Table 1 reports 2,333 true completions in 2,400 receipt-policy runs, versus 2,232 for the never-replay always-claim baseline. The 67 remaining receipt-policy runs suspend after repeated partial writes; zero false claims follow from the shared final oracle. The baseline has no repeated effect keys but 168 false completion claims. A repeated key can be a repeated fragment, not an actual duplicate external ticket. In a deliberately asymmetric stale-observation diagnostic, reviewed replay repeats a previously completed target in 165 of 600 runs, and the DeepSeek trace judge approves 111 of the invalid claims. This diagnostic adds replay rather than isolating the effect of adding a reviewer. Table 3 matches 200 medium-severity tasks (54 invalid and 146 valid claims): DeepSeek, Google and Qwen approve 36, zero and 38 invalid claims, respectively; Google rejects all 146 valid claims. The synthetic judge cannot see the effect log. Endpoint labels do not certify immutable model versions; task-seeded rows are dependent.

The separate modeled dispatch gate blocks all 41 conflicts defined by its own predicate, with 41 suspensions and 19 safe commits (Table 2). The cost comparison uses projected calls on a shared completed recovery path; it is not a measured optimization of real verification calls (Table 4).

## Engineering implications

[[projects/harnesscheck-interrupted-tool-calls]] observes ambiguity when a remote call remains running, while this fixture establishes the difference between recovery based on richer state and consensus over a stale snapshot. [[concepts/replay-idempotency-and-effect-semantics]] requires a destination-supported effect identity and reconciliation, not just a second model. This experiment's privileged oracle and synthetic faults are not distributed exactly-once guarantees.

**Proposed test:** In a disposable local service, separate receipt visibility from the grader's state, inject lost reply and partial-effect cases, and give the reviewer either fresh independent evidence or the executor's stale view. Measure true completion, duplicate committed effects, false claims, valid claim rejection and suspended work separately.
