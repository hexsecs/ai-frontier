---
uid: be635fa5-e147-4a74-8c72-2c4249ff3886
title: "Archestra Agent Runtime"
summary: "An opt-in recovery path continues interrupted turns on preserved workspaces under actor, cancellation, and retention constraints."
type: project
created: 2026-12-06
updated: 2026-12-06
depth: brief
sources:
  - url: https://github.com/archestra-ai/archestra/releases/tag/platform-v1.5.0-rc.50
    retrieved: 2026-12-06
  - url: https://github.com/archestra-ai/archestra/commit/2cd122ff13d8b2abc79100f2266174543a041261
    retrieved: 2026-12-06
---

# Archestra Agent Runtime

## Recovery boundary

In [platform 1.5.0-rc.50](https://github.com/archestra-ai/archestra/releases/tag/platform-v1.5.0-rc.50), Archestra can start a continuation in the preserved workspace after Kubernetes pod loss. The old in-flight turn is not resurrected. Workspace files and the agent's on-disk conversation provide context; the continuation instructs the agent to check whether its previous command took effect. The [change and tests](https://github.com/archestra-ai/archestra/commit/2cd122ff13d8b2abc79100f2266174543a041261) show that the workspace must be available with enough retention, the actor must still have access, and canceled runs are not resumed. The implementation rate-limits repeated lost turns.

The authors describe staging behavior and contribute targeted tests. Those observations do not establish how a real downstream system's ambiguous writes are reconciled. [[techniques/durable-agent-execution]] compares fault windows; [[topics/agent-execution-and-recovery]] distinguishes this path from ordinary reconnect.
