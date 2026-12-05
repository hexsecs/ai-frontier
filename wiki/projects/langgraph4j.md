---
uid: fbf29c23-2025-4983-936f-9d6c92a46215
title: "LangGraph4j"
summary: "A Java graph runtime with keyed state channels and regression coverage for serializable checkpoints."
type: project
created: 2026-12-05
updated: 2026-12-05
depth: brief
sources:
  - url: https://github.com/langgraph4j/langgraph4j/releases/tag/v1.9.12
    retrieved: 2026-12-05
  - url: https://github.com/langgraph4j/langgraph4j/commit/b03ca7171204106
    retrieved: 2026-12-05
---

# LangGraph4j

LangGraph4j is a Java graph runtime. Its [v1.9.12 release](https://github.com/langgraph4j/langgraph4j/releases/tag/v1.9.12) fixes a boundary between an appender-channel update command and stored state: when no list exists, removal identifiers are filtered rather than stored as values. A remove-only update preserves the previous state. The [patch and maintainer regression tests](https://github.com/langgraph4j/langgraph4j/commit/b03ca7171204106) show where this check is applied; the maintainers link the previous behavior to a serialization exception. This is a scoped state-representation fix, not a guarantee about external effects or every serializer.

For [[techniques/durable-agent-execution]], test reducer outputs for absent and empty state before checkpointing, then round-trip the result and inspect state types. Use mixed remove/add updates as a control. No independent execution is reported.
