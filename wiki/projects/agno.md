---
uid: d7b16ded-fdf2-4d87-8ebc-c379b0ca4f2b
title: "Agno / AgentOS"
summary: "Agent framework providing durable queued runs, revision-aware documentation retrieval and reusable evaluation suites."
type: project
created: 2026-12-28
updated: 2026-12-28
depth: full
sources:
  - url: https://github.com/agno-agi/agno/releases/tag/v3.3.6
    retrieved: 2026-12-28
  - url: https://github.com/agno-agi/agno/blob/v3.3.6/cookbook/05_agent_os/background_tasks/edit_queued_run.py
    retrieved: 2026-12-28
  - url: https://github.com/agno-agi/agno/blob/v3.3.6/cookbook/09_evals/suite/compare_agents.py
    retrieved: 2026-12-28
  - url: https://github.com/agno-agi/agno/blob/v3.3.6/cookbook/07_knowledge/06_docs_knowledge/10_page_context.py
    retrieved: 2026-12-28
---

# Agno / AgentOS

## Mechanism and evidence

[Agno v3.3.6](https://github.com/agno-agi/agno/releases/tag/v3.3.6) (December 23) introduces a broader AgentOS release covering revision-pinned documentation reads, editable queued runs, per-turn context, typed tool results and reusable evaluation suites. The [tagged queue cookbook](https://github.com/agno-agi/agno/blob/v3.3.6/cookbook/05_agent_os/background_tasks/edit_queued_run.py) uses one durable queue per session: a pending input can be changed without replacing its run ID or moving its position; an edit returns 409 once work has started. Canceling while pending records a pre-execution cancellation and excludes the canceled input from model history. A [tagged documentation example](https://github.com/agno-agi/agno/blob/v3.3.6/cookbook/07_knowledge/06_docs_knowledge/10_page_context.py) shares search between a callable tool and turn-local context; the release describes follow-up page reads pinned to the published revision and transient context kept out of saved history and compaction. The [tagged EvalSuite example](https://github.com/agno-agi/agno/blob/v3.3.6/cookbook/09_evals/suite/compare_agents.py) compares two agent prompts using the same cases and scorers; release notes describe background/scheduled suite runs, per-case progress and retry retaining completed cases. These are maintainer-documented features, not independently tested behavior or performance. The queue example uses Postgres; the release also lists in-memory and Redis support, not evidence of identical crash behavior.

## Engineering implications

Unlike [[projects/crewai]]'s recovery of the executed prefix after an approval pause, queued edits are explicitly limited to work not yet claimed. [[concepts/agent-state-and-lifecycle]] separates stable run identity from mutable input and effects. Revision-pinned reads complement [[projects/vibe-it]]'s revision-bound decisions: following a stable URL is not evidence of unchanged contents. Direct tool invocation and typed results also do not establish caller authority; observe the actual effect separately.

**Proposed test:** Use a disposable session with a mock long-running operation and one pending request. Race edit versus worker claim and verify that exactly the admitted input is executed; separately test cancellation before claim and exclude it from reconstructed history. Make a documentation revision change between search and read; track which revision the citation actually supports. Run the same frozen suite before and after the change.
