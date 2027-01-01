---
uid: de339715-fc29-47c4-bfe4-5519679d6f8c
title: "MCP SDK and protocol migration"
summary: "Measures dependency adoption, served protocol revision and feature implementation as separate migration outcomes."
type: case-study
created: 2027-01-01
updated: 2027-01-01
depth: full
sources:
  - url: https://arxiv.org/html/2612.46586v1
    retrieved: 2027-01-01
---

# MCP SDK and protocol migration

Ogenrwot, Kim and Businge ([December 29 preprint](https://arxiv.org/html/2612.46586v1), §§III–VI) examine 32,939 GitHub repositories around the July 28, 2026 MCP revision and SDK v2 transition. Module imports and dependency ceilings are detection signals, not deployment evidence. The authors reconstruct dependency changes and inspect source entry points; revision-related search terms over-represent responding projects.

## Evidence

Of 1,042 classifiable TypeScript v2 servers, manual review confirms 90 (8.6%) only serve the legacy protocol in the inspected code; 167 additional servers have unresolved entry points. Positive support labels are verified only in samples. The 1,961 Python v2 servers are assigned support based on SDK design rather than runtime negotiation. Feature markers are weaker still: manual review confirms implemented features in just 17 of 30 marker-positive repositories (§IV-B). Neither a package dependency nor a source-inferred entry point proves that a live endpoint negotiates a revision.

Among the Python version-ceiling cases, 32 of 37 inspected post-release ceilings follow a reported issue, dependency update or resolution failure. In the primary 30-day comparison of 987 pinned repositories and 4,935 matched control entries from 1,952 repositories, adoption signals are 32.1% vs 31.0% (difference 1.1 points, 95% CI -2.8 to 5.0). Broader controls or excluding same-day events change the comparison; no causal effect or equivalence is established (§IV-A). Reconstruction ignores merge-only changes and the validation sample detects imperfect signal precision.

## Application

[[case-studies/agentic-task-ecosystem]] differentiates advertised tools from executable task coverage; this study distinguishes SDK version from protocol support even before task execution. [[concepts/validation-tier-gap]] describes the escalation in evidence needed to claim actual runtime compatibility.

**Proposed test:** For an authorized disposable MCP fixture, compare lockfile version, server entry point, negotiated protocol and an independent feature-specific integration test. Log unsupported and unobserved results distinctly; don't infer capability from dependency metadata.
