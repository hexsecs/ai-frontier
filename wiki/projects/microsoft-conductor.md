---
uid: eab59f04-7cea-488c-9ee4-25f1f6dc297c
title: "Microsoft Conductor"
summary: "An agent workflow orchestrator that can launch and resume a verified OCI workflow bundle by manifest identity."
type: project
created: 2026-12-05
updated: 2026-12-05
depth: brief
sources:
  - url: https://github.com/microsoft/conductor/releases/tag/v0.1.49
    retrieved: 2026-12-05
  - url: https://github.com/microsoft/conductor/blob/v0.1.49/docs/cli-reference.md
    retrieved: 2026-12-05
---

# Microsoft Conductor

The [v0.1.49 release](https://github.com/microsoft/conductor/releases/tag/v0.1.49) adds running OCI-distributed workflow bundles. The [versioned CLI reference](https://github.com/microsoft/conductor/blob/v0.1.49/docs/cli-reference.md) distinguishes a mutable tag from a manifest digest: a fresh tagged launch resolves online; a pinned launch uses a verified local receipt when present or obtains the exact manifest. Background workers reopen the resolved pin instead of independently resolving the moving tag. Validation of a tag uses the recorded local mapping rather than refreshing it. These are distinct operations.

Bundle pinning identifies the workflow package. It is not a sandbox, an offline guarantee, or proof that a tool effect can safely be repeated. Providers, external references, and images can have their own lifecycle. This is an executable tool feature documented by its maintainers, not an independently measured recovery guarantee. See [[techniques/durable-agent-execution]].
