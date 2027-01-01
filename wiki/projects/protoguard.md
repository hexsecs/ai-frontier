---
uid: ea2ddb69-6a19-4812-b904-f2ca0adc03a2
title: "ProtoGuard"
summary: "Projects checked multiparty protocols into deterministic message gates and enabled-role scheduling."
type: project
created: 2027-01-01
updated: 2027-01-01
depth: full
sources:
  - url: https://arxiv.org/html/2612.48936v1
    retrieved: 2027-01-01
---

# ProtoGuard

Chen et al. ([December 30 preprint](https://arxiv.org/html/2612.48936v1), §§3–4) use multiparty session types to validate an LLM-drafted global interaction protocol and derive local role contracts. A deterministic monitor checks sender, peer, message label, payload and state. The gate tests tentative state before committing a delivery. Refinement predicates bind decisions to evidence from the current review round; an enabled-transition scheduler avoids calling waiting roles. The structural protocol is not a proof that its value predicates correctly express the user's policy.

## Evidence

Across four coordination-intensive tasks and four models (§5, 30 repeats per model/configuration per scenario subject to missing React cells), macro-average goal completion is 4.1% with role instructions alone, 82.6% with global protocol context, 76.7% with local context, 98.0% with local context plus enforcement and 98.9% with scheduling added. No delivered violations are recorded in the two enforced conditions; average per-cell median runtime falls from 145.6 to 47.6 seconds with scheduling. Construction cost is excluded, and benchmark-specific goal criteria differ.

The original React trial uses reported test results rather than executable code. Appendix I separately uses GPT-5.4 on a real migration with 12 hidden tests and warnings checks, 30 runs per condition. Local instructions without enforcement and both enforced conditions produce 30/30 successful trials, but the former reaches protocol termination only 14/30 times versus 30/30 with enforcement. Tokens per success decrease from 968,708 with enforcement alone to 251,593 with scheduling. Appendix J grades original transaction and release traces rather than real external payments or deployments. One C5 release-gate run has acceptable completion but a wrong revision decision because of an erroneous reviewer objection.

## Engineering implication

[[concepts/contracts-and-compositional-correctness]] separates a checked protocol from independently accepted output. Compare [[projects/dittany]]: its contracts support repair of contributions, while ProtoGuard binds the permitted message order and values. Use [[techniques/multi-agent-orchestration]] to evaluate cost and coordination together, and [[concepts/delegated-authority-and-revocation]] for separate external action authority.

**Proposed test:** On a local release simulator, permute review arrival, supply stale verdicts, and change a reviewed artifact. Test message rejection, permitted decisions, liveness, and actual artifact acceptance independently. Include correct messages carrying incorrect assessments; no production credentials or effects are required.
