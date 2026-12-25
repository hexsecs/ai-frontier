---
uid: 1e77b9bb-83ef-45f9-be76-6a52f0b66b70
title: "Audit starvation"
summary: "Compares aggregate oversight recall and worst-violation-type recall when auditing budgets are limited."
type: evaluation
created: 2026-12-25
updated: 2026-12-25
depth: full
sources:
  - url: https://arxiv.org/html/2612.41276v1
    retrieved: 2026-12-25
---

# Audit starvation

## Mechanism and evidence

Aymen Fakhreddine's December 24 [study](https://arxiv.org/html/2612.41276v1) evaluates two monitors over 10,800 labeled choices from synthetic hotel, restaurant and multi-step errands tasks, using two 7–8B workers. At a 10% audit budget, fitted suspicion-ranked audits yield overall recall of 20–22%, yet catch only 3.4%, 1.9% and 7.5% of vague-requirement violations respectively (Figure 2). The judge lacks the principal's original precise requirement; supplying it improves that blind spot but can shift neglect to another type. A robust allocation beats the best ranking/random mixture at every tested budget in hotel and restaurant, but not significantly in errands (Table 2); three prospective held-out seeds also show no significant margin. All labels are deterministic given the original requirements and the audit is assumed correct. This is controlled synthetic oversight, not a deployment measurement or adaptive-adversary test.

## Engineering implications

Compare [[projects/codeverifier-evolving-states]], where a correct verdict need not locate a repair. Even when a monitor discriminates some failures, ranking its scores allocates the scarce subsequent audit; monitor quality and audit coverage are distinct. A mixed random/ranked comparator is stronger than random-only auditing. See [[techniques/verification-and-evidence]].

**Proposed test:** Hold the audit budget fixed, stratify by independent failure classes and include a randomized reserve. Compare aggregate and worst-class recall, calibration-label cost and intervals on a shifted class mix. Keep true requirements accessible to the evaluator.
