---
uid: 35d189dc-f929-4eae-bf8c-24930ff9dbcb
title: "Vercel AI SDK"
summary: "AI SDK 7.1 lets operators correlate model and tool spans across processes in a single durable workflow run."
type: project
created: 2026-12-06
updated: 2026-12-06
depth: brief
sources:
  - url: https://vercel.com/blog/ai-sdk-7-1
    retrieved: 2026-12-06
---

# Vercel AI SDK

## Durable workflow observability

[Vercel AI SDK 7.1](https://vercel.com/blog/ai-sdk-7-1) adds a durable OpenTelemetry bridge for `WorkflowAgent`. A workflow may suspend and resume in another process; the bridge joins model and tool spans into one run trace using their original timestamps. A non-streaming `generate()` method uses the same durable loop as the streaming method, making a completed-result interface available without consuming a response stream.

These are maintainer claims about tracing and interfaces, not independent measurements of completeness, overhead or reliability. Comparing trace timestamps with independently recorded run events can reveal omitted or misordered spans. Acceptance of external effects remains a separate check; see [[techniques/durable-agent-execution]] and [[topics/agent-execution-and-recovery]].
