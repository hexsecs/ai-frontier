---
uid: 5a9fd218-b7ee-49ee-b6e3-de37624ec362
title: "Vibe-It"
summary: "Tracks evidence-attributed AI code spans and invalidates developer decision reviews when linked revisions change."
type: project
created: 2026-12-24
updated: 2026-12-24
depth: full
sources:
  - url: https://arxiv.org/html/2612.39567v1
    retrieved: 2026-12-24
---

# Vibe-It

## Mechanism

The December 23 report documents VS Code extension v0.9.5. Agent integrations supply operation evidence; observed editor transitions are matched by replay, then surviving character ranges carry attribution through later edits. Correlation-based inference is labeled separately; unmatched text is not automatically credited to a person. An operation journal retains entries even when no resulting text survives (§§3.1–3.3).

VibeGuard links developer decisions to annotations. Checkpoints contain annotation identity, revision and content hash; changed or missing referenced material invalidates the current review. VibeContext selects only active and currently reviewed decisions and records a copy receipt, not agent use. A Git-note capsule binds selected text to a commit; a matching PR can receive a separate summary (§§3.4–4).

## Bounds

The report does not measure precision, recall or effectiveness at preventing reversals. Missing integration events, ambiguous repeated text and concurrent identical changes undermine attribution; refactoring may erase it. Local records are not encrypted and pushing notes may expose earlier capsules. Commit matching establishes text correspondence, not authorship or conformance.

Compare [[projects/tracybot]] and [[techniques/artifact-and-claim-provenance]]: capture origin, retain rationale, revalidate affected decisions and test behavior as distinct stages.
