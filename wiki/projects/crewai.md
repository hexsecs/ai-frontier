---
uid: 87e33e66-f034-4015-800f-abaf4ef66436
title: "CrewAI"
summary: "Agent framework with release-level improvements to approval-aware resume and deferred tool-result handling."
type: project
created: 2026-12-27
updated: 2026-12-27
depth: full
sources:
  - url: https://github.com/crewAIInc/crewAI/releases/tag/1.15.55
    retrieved: 2026-12-27
  - url: https://github.com/crewAIInc/crewAI/blob/1.15.55/lib/crewai/tests/agents/test_tool_approval.py
    retrieved: 2026-12-27
  - url: https://github.com/crewAIInc/crewAI/blob/1.15.55/lib/crewai/src/crewai/tools/agent_tools/deferred_tool_result_reader.py
    retrieved: 2026-12-27
  - url: https://github.com/crewAIInc/crewAI/blob/1.15.55/lib/crewai/src/crewai/utilities/tool_result_artifacts.py
    retrieved: 2026-12-27
---

# CrewAI

## Mechanism and evidence

[CrewAI 1.15.55](https://github.com/crewAIInc/crewAI/releases/tag/1.15.55) (December 26) groups several recovery and context-management changes: preserve tool calls before approval pauses, resume without repeating the approved action, restore approval settings, and send outlines of old tool outputs that can be reread. Tagged [approval regression tests](https://github.com/crewAIInc/crewAI/blob/1.15.55/lib/crewai/tests/agents/test_tool_approval.py) exercise both approval and rejection with recorded earlier lookup calls, check that subsequent same-batch calls beyond a pause are not retained as completed, and reject a previously approved call when its tool is missing or no longer listed for approval at resume. The separate [deferred-result reader](https://github.com/crewAIInc/crewAI/blob/1.15.55/lib/crewai/src/crewai/tools/agent_tools/deferred_tool_result_reader.py) resolves exact execution-local aliases rather than arbitrary paths; it supports complete or line-range reads. The [artifact store](https://github.com/crewAIInc/crewAI/blob/1.15.55/lib/crewai/src/crewai/utilities/tool_result_artifacts.py) previews up to ten lines and 2,000 characters and stores full results in temporary isolated directories with cleanup at execution end. A recoverable outline is therefore not a durable result after restart or cleanup. These are maintainer release claims and inspected test/source fixtures, not tests executed here or evidence of exactly-once effects across network failures.

## Engineering implications

The approval pause is a boundary between already-observed actions and a pending proposed action. Compare [[projects/openai-agents-sdk]]'s checkpoint delivery and [[concepts/replay-idempotency-and-effect-semantics]]' uncertain-effect interval. Deferred-result availability has a different lifetime from an approval checkpoint: if information is required after a durable restart, preserve an authorized version-bound artifact instead of assuming an old pointer remains readable. This distinction also applies to [[projects/last-place-memory]]'s reliance on executable evidence.

**Proposed test:** In a disposable approval simulation, execute a read followed by a mock mutation requiring approval. Restart the flow, approve or reject, and compare recorded effects with the resumed transcript; remove the tool before approving as a negative control. Separately check old output aliases during and after cleanup, then inject a crash after a mock remote commit but before result persistence to measure duplicate effects independently.
