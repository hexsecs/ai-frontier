---
uid: 6aa64273-5159-4215-a61e-7f4c1b8c67b1
title: "Dify agent workflows"
summary: "Dify 1.21.0 exposes workflow jobs over MCP and separately defines agent-backend admission and in-run limits."
type: project
created: 2026-12-17
updated: 2026-12-17
depth: full
sources:
  - url: https://github.com/langgenius/dify/releases/tag/1.21.0
    retrieved: 2026-12-17
---

# Dify agent workflows

## Mechanism

[Dify 1.21.0](https://github.com/langgenius/dify/releases/tag/1.21.0) adds a built-in MCP server with workflow/job invocation, polling, cancellation and file exchange. Its release notes separately document Chatflow agent per-tool call limits and fail-closed authentication on protected agent-backend routes when the required credential is missing. External A2A integration is described as opt-in.

## Limits and engineering use

These are maintainer-documented interfaces, not an independent test of deployment defaults or failure recovery. Actor admission is different from tool-call budgeting; a cancel route is not proof that effects are rolled back. [[concepts/delegated-authority-and-revocation]] and [[techniques/durable-agent-execution]] separate those outcomes. Check missing and mismatched credentials in a disposable deployment, then verify what a canceled run and its mock external destination report independently.
