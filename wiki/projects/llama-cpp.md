---
uid: b90944ec-f888-44bb-ad0c-b3f7d8c88129
title: "llama.cpp"
summary: "llama-server v1.1.1 gives local shell work a conversation-scoped lifecycle separate from the active chat request."
type: project
created: 2026-12-06
updated: 2026-12-06
depth: brief
sources:
  - url: https://github.com/ggml-org/llama.cpp/releases/tag/v1.1.1
    retrieved: 2026-12-06
  - url: https://github.com/ggml-org/llama.cpp/pull/33391
    retrieved: 2026-12-06
---

# llama.cpp

## Detachment and retention

[llama.cpp v1.1.1](https://github.com/ggml-org/llama.cpp/releases/tag/v1.1.1) adds background work for its local shell tool and a task list in Llama Chat. The [server change](https://github.com/ggml-org/llama.cpp/pull/33391) describes attaching a task to its originating conversation. The user can read output and stop the process after detachment. This may preserve a long-running local job across a chat refresh, but server exit ends its detached tasks. It is not a persistent work queue.

The maintainer reports tests on Linux, Windows and macOS. This is not evidence of server failover, multi-tenant isolation, or safe deployment with untrusted inputs. Separate process lifetime from evidence for downstream effects as in [[techniques/durable-agent-execution]] and [[topics/agent-execution-and-recovery]].
