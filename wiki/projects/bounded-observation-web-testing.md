---
uid: 7ecb06be-8bc3-46e8-9be6-d42a3acc2487
title: "Bounded observation for web testing"
summary: "Defines evidence-limited web-test outcomes with bounded causal observations, negative constraints and explicit cleanup."
type: project
created: 2027-01-01
updated: 2027-01-01
depth: full
sources:
  - url: https://arxiv.org/html/2612.46261v1
    retrieved: 2027-01-01
---

# Bounded observation for web testing

Li et al. ([December 29 preprint](https://arxiv.org/html/2612.46261v1), §§3–4) propose an isolated browser testing service in which declared scope, authorized requests and resource budgets precede execution. A pre-action observation establishes a baseline; causal success requires an attributable response or state transition within a bounded window. Negative constraints jointly evaluate rejection, fresh visible feedback and declared invariants. Timeout defaults to inconclusive rather than a failure unless the contract declares a failure outcome. Policy obstruction and incomplete cleanup prevent an otherwise passing result.

## Evidence and limits

Section 5.1 describes a controlled duplicate-name fixture: the current request must be rejected, business feedback must be fresh, and the displayed row-count invariant must hold. A preexisting message is insufficient evidence; an intercepted request is blocked, not evidence of a product rejection. Section 5.2 reports 101 passing local mock-site regressions in about five minutes, covering interaction, scope interception, evidence redaction and cleanup. Table 3 derives excluded failure modes analytically from the rules and Table 4 is qualitative; neither measures comparative defect detection on actual products.

A declared UI invariant cannot establish absence of database mutations. Counting visible feedback can miss transient messages; frames, workers, closed shadow trees, canvas and native dialogs lie outside stated assurance. Request interception constrains a cooperating browser, not a malicious browser or unrelated processes (§6).

## Application

[[concepts/verified-completion-vs-apparent-success]] separates a completed action from its independently observed result. Compare [[projects/vericua]], which measures verifier decisions on online benchmark environments, and [[evaluations/second-look-tool-checks]], where a dry-run error helps with rejected calls but cannot reliably detect accepted wrong-scope calls. These are different evidence tiers, not a quantitative comparison.

**Proposed test:** Use a disposable local application with known stale feedback, delayed change, no-op success and blocked requests. Compare false-pass, false-fail and inconclusive rates against independently logged server state; test cleanup separately.
