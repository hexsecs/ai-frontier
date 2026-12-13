---
uid: 480fc0e1-c35a-4b34-bbe2-781efa032c0b
title: "Intervened partial replay"
summary: "An offline replay study tests localized interventions at diagnosed failure turns against unassisted reruns."
type: evaluation
created: 2026-12-13
updated: 2026-12-13
depth: full
sources:
  - url: https://arxiv.org/html/2612.17271v1
    retrieved: 2026-12-13
---

# Intervened partial replay

[Modasiya et al.](https://arxiv.org/html/2612.17271v1) keep a failed interaction prefix, locate a candidate failure turn retrospectively, and test a localized intervention by replaying only the suffix. This separates diagnosis, the changed instruction and the downstream outcome. The study compares unassisted full and partial rerolls as well as an external intervenor. Section 5 states that the partial rerolls use the same diagnosed failure points but omit the injected instruction; the comparison is not a test of diagnosis.

In Figure 4, with GPT-4o-mini acting as worker and simulated user and GPT-5-mini as the best-of-five intervenor, airline success was 52.0% versus 44.0% for unassisted partial rerolls; retail success was 45.2% versus 49.1%. A single intervention and a best-of-five search have different budgets; the latter also uses evaluation to select a result. These are author-reported, offline results from simulated tasks, not evidence that the same intervention can be identified at the time of failure or that replay is safe after real side effects.

[[techniques/adaptive-recovery]] distinguishes repair timing from repair effectiveness. [[projects/prefix-executability]] judges whether a trajectory prefix remains executable; this paper uses a prefix as a restart boundary when testing an intervention. On an isolated environment, compare budget-matched rerolls at identical diagnosed turns with and without injected advice and use an independent final-state check. Keep irreversible real effects out of the replay unless their state has been reconciled.
