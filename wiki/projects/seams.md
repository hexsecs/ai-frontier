---
uid: 493a0ffc-28dd-4ab8-80c4-d18be075d1d0
title: "SEAMS"
summary: "Evolves a fixed-weight harness using adaptive atomic edit scopes, paired task feedback and crash rollback."
type: project
created: 2026-12-30
updated: 2026-12-30
depth: full
sources:
  - url: https://arxiv.org/html/2612.44407v1
    retrieved: 2026-12-30
---

# SEAMS

## Mechanism and evidence

[SEAMS](https://arxiv.org/html/2612.44407v1) (Weng, Ji and Li, December 28) decomposes a harness into editable components, probes a starting scope, then checks proposed diffs against that scope. Paired benchmark batches inform future freezes; a read-only reviewer proposes reopening components. Runnable negative-gain edits can remain in the evolving research harness, whereas execution crashes are rolled back (§3.3). On the 89 Terminal-Bench 2.1 tasks used for evolution and checkpoint selection, authors report Qwen3.5 32.58% and DeepSeek-V4-Flash 69.66% Pass@1 versus fixed initial scope 30.34% and 64.04% respectively (Tables 1 and 3). Immediately reverting negative-gain edits scores 29.21% and 66.29%; these are within-search trade-offs, not a reason to ship regressions. A separate 30-task held-out split reports 3.33 and 6.67 point leads over the strongest evaluated baselines (Fig. 7). Transfer to SWE-bench Verified without adaptation is modest against the seed for DeepSeek (88.2 to 88.6%) and Qwen (59.4 to 60.0%); Muse rises from 44.6 to 48.4% (Table 2). The main benchmark is repeatedly used for selection, paired gains credit sets of edits rather than individual causal effects, and probe/evaluation cost is substantial. The scope controller is an experimental modification boundary, not independently established security enforcement.

## Engineering implications

[[benchmarks/rsibench]] uses a fixed set of editable harness components and untouched evaluation cases. SEAMS adds changing access to specific components during search. [[concepts/preservation-aware-agent-improvement]] explains why retaining a negative intermediate candidate is distinct from admitting it to the production incumbent.

**Proposed test:** In a disposable harness repository, hold evaluator and deployment policy outside the edit surface. Compare fixed, random and feedback-controlled edit scopes with matched total search cost and separate untouched tasks. Permit exploratory regressions only inside the isolated search lane; report crashes, selected artifact regressions and per-component credit uncertainty.
