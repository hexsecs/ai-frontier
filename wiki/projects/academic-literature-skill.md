---
uid: 0a7c9e0f-bc2b-4031-a473-fb931a57f330
title: "Academic-Literature survey skill"
summary: "A search ledger constrains citation identities in agent-written surveys, while separate checks assess whether the claims are supported."
type: project
created: 2026-12-20
updated: 2026-12-20
depth: full
sources:
  - url: https://arxiv.org/html/2612.29140v1
    retrieved: 2026-12-20
---

# Academic-Literature survey skill

## Mechanism

[Ju et al.](https://arxiv.org/html/2612.29140v1) keep retrieved references in an append-only ledger. The agent writes keys, and the bibliography renderer rejects keys without backing records. Reader agents write source-specific evidence files for numeric checking. An integrity guarantee for the reference key is narrower than [[techniques/verification-and-evidence|support for the sentence]].

## Evidence and limits

Across the survey study, the authors separate reference integrity, content and outline quality. In an exploratory audit, 1.4% of the skill's references were defective against 5.4% from the agent without the skill. A single pass constrained by the same source records achieved similar reference integrity. In a separate sample, 12% of numeric sentences used a cited number with the wrong meaning. The paper does not show a broad improvement in survey quality from adding the entire workflow.

The authors later used SkillRefiner to diagnose existing traces and applied edits by hand (§6). Their held-out outline gains are evidence for the resulting edits, not for autonomous skill refinement in isolation: the principal issues were already visible in aggregate scores and the design does not isolate the extra value of traces.
