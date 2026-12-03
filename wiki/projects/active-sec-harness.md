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

[Hegelich et al., v2, November 24, 2026](https://arxiv.org/html/2611.13960v2), §§3, 5.1–5.2 (Table 4) and 7.1. **Evidence:** author-reported prototype evaluation.

## Authority boundary

The model proposes actions without granting itself permissions. Scoped capabilities and information-flow rules are enforced at tool, process and resource boundaries. The design also records policy decisions so attempted actions can be distinguished from accepted operations. These are authorization properties, not evidence that the agent understood the task.

## Evidence and applicability

Before tuning to the fixtures, the authors report that the deterministic guard blocked 124 of 132 attack-labeled cases (93.9%); counting cases separately contained by the operating system gives 127 of 132 (96.2%). Blocking reached 100% on the same suite only after adding five rules informed by the audit. Neither phase rejected any of the 120 benign calls. The perfect post-audit score is conformance to the tested fixtures, not out-of-sample detection or proof of production coverage. [[concepts/delegated-authority-and-revocation]] provides the reusable distinction between delegated work and delegated permission. Scope policy to the effective resource, and separately confirm that unprivileged callers cannot produce the effect through the documented interface. See [[briefings/2026/11/2026-11-30]].
