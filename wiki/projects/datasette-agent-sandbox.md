---
uid: cebe58ad-0120-4fc1-b085-c7634c1a139b
title: "Datasette Agent Sandbox"
summary: "A pluggable agent sandbox separates execution, transfer approvals and session-specific runtime state."
type: project
created: 2026-12-19
updated: 2026-12-19
depth: full
sources:
  - url: https://simonwillison.net/2026/Dec/15/datasette-agent-sandbox-sprites/
    retrieved: 2026-12-19
  - url: https://github.com/datasette/datasette-agent-sandbox-sprites/tree/0.1a0
    retrieved: 2026-12-19
---

# Datasette Agent Sandbox

## Mechanism

The [initial alpha announcement](https://simonwillison.net/2026/Dec/15/datasette-agent-sandbox-sprites/) describes a shared tool and approval layer with a Fly Sprites backend. The [backend documentation](https://github.com/datasette/datasette-agent-sandbox-sprites/tree/0.1a0) describes a Sprite per conversation, offline startup, copying selected tables into the sandbox, and retrieving generated files. The interface also distinguishes queries for live rows from work on local copies.

## Limits and engineering use

These are documented boundaries, not an independent test of isolation, permission enforcement or retention under failure. [[techniques/secure-agent-operations]] separates sandbox access from authority to disclose data. Start with synthetic rows and test session separation, narrow input copies and reviewed output retrieval independently.
