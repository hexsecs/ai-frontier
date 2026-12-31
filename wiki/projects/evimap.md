---
uid: 56aee9ef-5a8b-4ecc-a59e-8be947898bfa
title: "EviMap: evidence memory for harness improvement"
summary: "Retains versioned task outcomes and compares repeated parent and candidate behavior before crediting a harness edit."
type: project
created: 2026-12-31
updated: 2026-12-31
depth: full
sources:
  - url: https://arxiv.org/html/2612.48915v1
    retrieved: 2026-12-31
---

# EviMap: evidence memory for harness improvement

## Mechanism and evidence

Zhan et al.'s [December 30 paper](https://arxiv.org/html/2612.48915v1) holds a 27B executor fixed and changes its prompts and control code. It stores task histories with version, outcome and trace; samples observed stable successes, failures and mixed cases; and pairs divergent traces for proposals. Candidate gain is measured against a smoothed estimate from the current version and up to two ancestors; the leading edit receives another evaluation. Attributing an individual correction requires two or more previously consistent outcomes and two reversed outcomes, unlike the aggregate admission decision (§3). A subsequent selection set and final comparison select a harness before testing on unseen questions.

On OfficeQA the authors retest 63 apparent corrections, running parent and edit six times each (Table 4). In 23 cases with entirely failed prior histories, mean parent success is 31.9% and edited success 50%, with 12 strict wins. Across all 63, only 30 strictly favor the edit. Test accuracy across three searches (three final tests each) averages 64.8% for EviMap versus 54.9% No Search and 62.9% GEPA on OfficeQA. On BrowseComp-Plus, EviMap reaches 41.7% versus 39.6% Edit ledger, with overlapping search ranges. On AppWorld Normal it trails the original 96.2% at 93.9%, despite improvement on Challenge (Table 1). With evaluation rules held fixed, map plus proposal guidance reaches 64.8% against diary 62.6% on OfficeQA (Fig. 3). OfficeQA search uses 2,935 mean executor episodes versus 2,662 Meta-Harness (Table 3); this is not equal-token optimization.

## Engineering implications

[[concepts/preservation-aware-agent-improvement]] requires tracking gains and losses relative to repeated unchanged behavior. Mixed-history improvements may matter even though the strict individual credit rule excludes them. Pooling ancestor versions can misestimate the current parent, and paired traces and proposal direction are jointly varied, not isolated causes. [[evaluations/coding-agent-run-to-run-variance]] independently measures why simple repeated outcomes should not be interpreted as deterministic capability.

**Proposed test:** Freeze a repository task set and several previously passing fixtures. Compare edit diaries, per-version outcome logs and the evidence-map policy at equal total budget. Retest the unchanged parent and admitted edits; report candidate selection accuracy and individually attributable changes separately.
