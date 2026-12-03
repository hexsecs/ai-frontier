---
uid: 0f51e12c-1f8d-4e64-93a8-c8202799fe4b
title: "Coding Agent Memory Post-Training II (CAMP-II)"
summary: "Coding agents learn to manage persistent workspace files across context resets through asynchronous policy distillation."
type: project
created: 2026-11-13
updated: 2026-12-03
depth: brief
related: [techniques/agent-skills-and-memory]
sources:
  - url: https://arxiv.org/html/2611.14009v2
    retrieved: 2026-12-03
  - https://arxiv.org/abs/2611.14009
---

# Coding Agent Memory Post-Training II (CAMP-II)

**Source:** https://arxiv.org/abs/2611.14009. **Publication:** 2026-11-10; revised 2026-11-12. **Evidence status:** author-reported, no independent replication.

## Mechanism
CAMG-II spans Shop, Coding, AutoResearch, General and Visual long-horizon environments, giving agents ordinary Bash and persistent workspaces. CAMP-II uses asynchronous on-policy distillation from a frozen teacher to learn when to write, revise, search and reuse files across context replacements.

**Technique:** Train memory operations through familiar filesystem tools, rather than introducing an unfamiliar memory API.

## Evidence and limits
Authors report 2.97× the gain of the strongest on-policy-distillation baseline on CAMG-II, with improvements on Terminal-Bench 2.1 and SWE-Bench Pro V2. This is an author-reported relative gain, not 2.97× task success.

[Version 2, §6.2 and Table 2](https://arxiv.org/html/2611.14009v2) report the 4B policy rising from 23.1% to 30.0% on Terminal-Bench 2.1 and from 11.2% to 18.1% on SWE-Bench Pro V2 against its starting model. This comparison does not isolate the effect of merely adding persistent files: the policy was also trained to use them. The experiments do not establish production deployment.

## Comparison and relation
Substantive new training approach to file-based long-horizon memory. Contrasts with [[projects/just-in-time-agent-memory|JAM]]'s query-time retrieval and [[projects/lifelong-materials-agent-memory|materials-memory]]'s reusable guards: CAMP-II changes the policy's learned file-operation behavior.

Related: [[techniques/agent-skills-and-memory]]. The comparison is analytical, not a demonstrated integration.

## Proposed experiment
On 20 interrupted coding tasks, compare raw transcript compaction, file-based memory with explicit prompts, and learned/file-operation policies. Measure task success, memory read/write count, context resets, token cost, and negative transfer.

## Provenance
[[briefings/2026/11/2026-11-13]]


## Related reading

[[concepts/capability-locus]] separates learned policy contributions from external artifacts. CAMP-II is a boundary case for [[concepts/improvement-lives-in-external-state]] because it trains memory-operation behavior rather than holding all weights frozen.
