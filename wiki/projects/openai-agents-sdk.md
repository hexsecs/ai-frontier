---
uid: b782aa6f-f16d-445d-a7e2-690f61b4c321
title: "OpenAI Agents SDK"
summary: "The SDK exposes agent sessions and tool execution; its alpha releases differ in recovery and instruction semantics."
type: project
created: 2026-11-21
updated: 2026-12-23
depth: full
sources:
  - https://github.com/openai/openai-agents-python/releases/tag/v0.29.0
  - https://github.com/openai/openai-agents-python/releases/tag/v0.24.0-alpha.7
  - url: https://github.com/openai/openai-agents-python/releases/tag/v1.0.0-alpha.4
    retrieved: 2026-12-06
---

# OpenAI Agents SDK

**Primary source:** https://github.com/openai/openai-agents-python/releases/tag/v0.24.0-alpha.7. **Evidence:** inspected maintainer release/README; no independent reproduction.

## Implementation
The November 8, 2026 **pre-release** introduces root Sessions backed by caller-owned CustomStorage, alongside native execution and the retained classic runtime. The release instructs users to reconcile uncertain tool effects before resuming. Newly created Environments default to strict write policy, requiring a compatible executor; migration to legacy behavior is explicit. The SDK README documents sandbox agents that inspect files, run commands and apply patches.

**Instruction composition in the Codex-backed alpha.** The December 4 [v1.0.0-alpha.4 release](https://github.com/openai/openai-agents-python/releases/tag/v1.0.0-alpha.4) changes custom agent instructions from appending to replacing the Codex base prompt by default. Omission keeps the default; explicit Codex mode restores composition. The same release documents final output validation with JSON Schema. Compare prompt behavior and schema validity separately when migrating applications; neither shows that a tool's external effect succeeded.

**Transport and checkpoint compatibility.** [v0.29.0](https://github.com/openai/openai-agents-python/releases/tag/v0.29.0) adds an optional A2A server executor for task progress and finished artifacts, not token streaming. The hosting application retains approval authority; cancellation acknowledgment may precede completed cleanup. The persisted schema 1.28 tracks delivery for particular hosted tool outcomes and arguments, and some new checkpoints require upgraded readers during rollback. Separate transport success, actual effect, and recovery compatibility; the release documents behavior rather than providing independent reliability measurements.

## Mechanism and bounds
Session persistence concerns conversation/execution records; it is not proof of exactly-once effects. A strict write policy constrains filesystem destinations, not every network side effect. [[concepts/replay-idempotency-and-effect-semantics]] explains uncertain writes, [[concepts/agent-state-and-lifecycle]] separates session and workspace state, and [[techniques/durable-agent-execution]] compares recovery contracts. This is a vendor-maintained alpha release, not an independent reliability measurement.

## Proposed experiment
Run 20 disposable file-edit tasks with a mocked remote mutation, interrupt immediately before and after remote commit, restart from CustomStorage, and separately count duplicate effects, missing effects, unresolved outcomes and writes outside allowed roots. Compare strict versus legacy policy only in isolated test environments.
