---
uid: 57f39993-4899-4d13-bad1-738ad1f873dc
title: "Pydantic AI"
summary: "Agent framework with explicit message-origin ceilings, tool-availability deltas and selective preservation across compaction."
type: project
created: 2026-12-27
updated: 2026-12-27
depth: full
sources:
  - url: https://github.com/pydantic/pydantic-ai/releases/tag/v2.84.0
    retrieved: 2026-12-27
  - url: https://github.com/pydantic/pydantic-ai/blob/v2.84.0/docs/authority.md
    retrieved: 2026-12-27
  - url: https://github.com/pydantic/pydantic-ai/blob/v2.84.0/docs/tools-advanced.md#mid-run-tool-removals
    retrieved: 2026-12-27
  - url: https://github.com/pydantic/pydantic-ai/blob/v2.84.0/docs/capabilities/compaction.md
    retrieved: 2026-12-27
---

# Pydantic AI

## Mechanism and evidence

[Pydantic AI v2.84.0](https://github.com/pydantic/pydantic-ai/releases/tag/v2.84.0) (December 22) extends dynamic tool availability, history authority and compaction control. The [tagged tools documentation](https://github.com/pydantic/pydantic-ai/blob/v2.84.0/docs/tools-advanced.md#mid-run-tool-removals) explains that previously exposed tools that leave a run receive a recorded withdrawal, model-visible notice, and refusal if subsequently called. A legitimate re-addition can restore a tool. Client-held history is sanitized; a client-reported reveal cannot lift a withdrawal. The [authority guide](https://github.com/pydantic/pydantic-ai/blob/v2.84.0/docs/authority.md) also describes lowering system messages from external histories to framed user-level data and offering lower-authority capability tool definitions through framework-owned gate tools while approval hooks still see the real call. The guide explicitly warns that message framing is not enforced behavior or a substitute for sandboxing, tool approval or caller identity. [Compaction documentation](https://github.com/pydantic/pydantic-ai/blob/v2.84.0/docs/capabilities/compaction.md) describes reinserting latest keyed capability parts when dropped; release notes describe retaining withdrawals for unloaded capabilities. The tools guide documents an important exception: tools moved behind Code Mode or Tool Bridge do not record the same removal because their exposure changes without necessarily leaving the run; unknown tools are refused. A general withdrawal record can also be summarized away by compaction. This is release-specific, maintainer-documented behavior, not runtime testing or a global revocation proof.

## Engineering implications

Compare [[projects/budgeted-policy-leases]] for actual revocation commitments and [[projects/openai-agents-sdk]] for persisted-run compatibility. Distinguish text-origin classification, visibility, dispatch and authorization; [[concepts/delegated-authority-and-revocation]] provides the enforcement vocabulary. An ordinary client-history ceiling is not an identity or credential policy.

**Proposed test:** Use mock tools without external effects. Withdraw a previously exposed tool, compact/reload history, and test dispatch as well as the model-facing catalog. Repeat with client-held history, legitimate re-addition and brokered tools; log actual invocations, denied calls and latest source/authority independently.
