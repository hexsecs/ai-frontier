---
uid: 4c9d623d-9aa1-4852-a441-2280ff52def1
title: "HarnessCheck: interrupted tool-call reporting"
summary: "Tests resumed tool accounts against observed effects and measures retry behavior under ambiguous and truthful reporting."
type: project
created: 2026-12-30
updated: 2026-12-30
depth: full
sources:
  - url: https://arxiv.org/html/2612.46686v1
    retrieved: 2026-12-30
---

# HarnessCheck: interrupted tool-call reporting

## Mechanism and evidence

[Tell Only What You Know / HarnessCheck](https://arxiv.org/html/2612.46686v1) (Xie et al., December 29) compares the account delivered on resumed model requests with filesystem, process and simulated-server evidence. The main sample is 15 terminal coding harnesses (16 versions, November releases with a December retest), not a random population. The authors find departures from their reporting rubric in 56/61 interrupted-call user-stop positions, 29/30 crash positions and 26/28 remote MCP positions (§4.1). In 21 controlled conditions across five harnesses and five model families, truthful incomplete-outcome messaging and related changes reduce repeated calls from 203/315 to 11/314 (Table 8); one harness also changes call retention, another adds a warning about untracked commands, and the closed-source test rewrites retained accounts rather than repairing persistence. This is a simulated effect test, not proof of safe generic retries. In the still-running remote-write case, truthful wording alone without status yields 21/29 repeats; with a server operation-status tool it yields 0/15 whether named or not, versus 12/14 with the original cancellation wording and available but unnamed status (Table 9). An absent file before a delayed write cannot distinguish unfinished from unexecuted work. The study's sampled harnesses, revised labeling rubric, Linux containers, mock services and limited open-weight families bound the findings (§8.2).

## Engineering implications

[[concepts/replay-idempotency-and-effect-semantics]] separates operation identity from attempt identity. [[projects/triggerdsl]] addresses durable wake and effect bookkeeping. HarnessCheck adds a concrete reporting test: the next model must not infer absence of effects from failure to observe a response, and truthful messages cannot provide the missing server state. The combination can support recovery decisions but is not an atomic exactly-once guarantee.

**Proposed test:** Use a local mock operation that can complete before an interruption, remain running, or never start. Compare ambiguous and truthful resume accounts with or without authoritative operation status. Check that finished siblings survive, unknown operations are queried before retry, and absent effects still get completed; add stable request IDs and destination deduplication separately.
