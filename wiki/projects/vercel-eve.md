---
uid: 48ee0e4a-e4b5-47e5-ba6c-1d7d5dc201af
title: "Vercel Eve"
summary: "Agent framework release separates caller-specific MCP instructions and tool exposure from invocation policy and session replacement."
type: project
created: 2026-12-23
updated: 2026-12-23
depth: full
sources:
  - url: https://github.com/vercel/eve/releases/tag/eve%401.23.0
    retrieved: 2026-12-23
---

# Vercel Eve

## Mechanism

Eve v1.23.0 (December 21 release notes; GitHub release December 22) documents channel- and authenticated-caller-specific MCP instructions, static and caller-based list/call filters, and display titles and annotations. These metadata fields do not alter invocation or approval decisions. The release also introduces SessionStore snapshot replacement without integration teardown and durable refresh for Slack visibility.

## Evidence and use

Release notes are maintainer documentation, not a runtime enforcement or failover evaluation. [[projects/dify-agent-workflows]] provides a related example of separate tool exposure and execution policy. In a synthetic test, hold prompts constant and vary caller, tool list and authorization independently; inspect actual calls rather than infer authority from listed tools. During session replacement, separately observe visible progress, saved state, and permitted calls. Filters cannot by themselves establish the underlying service's authority boundary.
