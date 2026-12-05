---
uid: b37480be-4c3b-4047-9204-d5001dc32291
title: "MuddleBench"
summary: "Matched request variants distinguish ambiguity resolved by context from missing information that changes the right action."
type: benchmark
created: 2026-12-05
updated: 2026-12-05
depth: brief
sources:
  - url: https://arxiv.org/html/2612.05041v1
    retrieved: 2026-12-05
---

# MuddleBench

Sections 2–4 cross two separate edits on one shared request: add context-resolvable ambiguity and remove a value needed for an action. The benchmark checks that an omitted argument can have two legal values yielding different correct tool calls. A clear request can therefore require a question, while awkward wording may be actionable without one.

The authors distinguish whether the first decision is to ask or act from whether the task eventually succeeds. Scope is controlled matched requests, not all real-world ambiguity. Use [[techniques/evaluation-and-simulation]] to preserve the separation between a correct decision and a correct external result.
