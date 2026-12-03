---
uid: 57f569f7-3a21-498d-b2ce-30a06826f8f9
title: "ActiveSecHarness"
summary: "A reference-monitor design separates an agent’s model reasoning from its authority to invoke tools and affect resources."
type: project
created: 2026-12-03
updated: 2026-12-03
depth: brief
sources:
  - url: https://arxiv.org/html/2611.13960v2
    retrieved: 2026-12-03
---

# ActiveSecHarness

[Hegelich et al., v2, November 24, 2026](https://arxiv.org/html/2611.13960v2), §§3 and 7.1. **Evidence:** author-reported prototype evaluation.

## Authority boundary

The model proposes actions without granting itself permissions. Scoped capabilities and information-flow rules are enforced at tool, process and resource boundaries. The design also records policy decisions so attempted actions can be distinguished from accepted operations. These are authorization properties, not evidence that the agent understood the task.

## Evidence and applicability

The deterministic layer classified the authors’ tested fixtures without errors; that finding applies to the fixture set and the modeled interception points. It does not establish robust deployment coverage or the absence of uncovered action paths. [[concepts/delegated-authority-and-revocation]] provides the reusable distinction between delegated work and delegated permission. Scope policy to the effective resource, and separately confirm that unprivileged callers cannot produce the effect through the documented interface. See [[briefings/2026/11/2026-11-30]].
