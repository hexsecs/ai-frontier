---
uid: 8888d44a-ff0e-4d0e-a7ce-85047eb7957c
title: "Second-look checks before tool execution"
summary: "Separates intervention timing from information supplied, including checks at premature replies and dry-run error evidence."
type: evaluation
created: 2026-12-31
updated: 2026-12-31
depth: full
sources:
  - url: https://arxiv.org/html/2612.48948v1
    retrieved: 2026-12-31
---

# Second-look checks before tool execution

## Mechanism and evidence

Liu et al.'s [December 30 study](https://arxiv.org/html/2612.48948v1) randomizes reconsideration at different action positions and varies the evidence available to the reviser. On BFCL, a check before a would-be first error helps five open-weight models more than a check after the first error, although the scoring rule penalizes all subsequent turns. Current-turn rescoring still shows a smaller late effect (Table 5). Oracle timing and oracle correction differ: on 320 held-out BFCL entries, a plain look at exactly wrong calls adds 3.0 points for Qwen3-8B, while substituting gold calls at those positions adds 38.9 points (§4.2).

On 311 matched wrong-call states for Qwen3-8B, dry-run error information improves rejected-call success by 8.1 points over a plain look (97.5% interval 2.0–18.1). At wrong calls that execute without errors, the same cue adds only 1.1 points; no tested deployable cue helps consistently across models (§5.1). Stopping is another decision: reconsidering the first reply of a turn improves task success, often avoiding unnecessary hand-back. Combining a stop check, call checks and cloned-environment error evidence raises Qwen3-8B from 18.1% to 39.3% at 0.5k versus 5.1k tokens per entry (Table 7). The policy was shaped by analysis of these entries; no untouched BFCL split remains. Transfer to ToolSandbox and tau2 telecom/airline uses one agent and simulated users; retail's interval includes zero (Table 8). Checks have not been validated for external side effects.

## Engineering implications

[[techniques/verification-and-evidence]] distinguishes structural acceptance from fulfillment of intent. A real preview needs an isolated or read-only mechanism; executing a write as a trial is not a safe dry run. Checking a reply does not authorize skipping a genuine confirmation requirement. [[projects/skillmonitor]] isolates timing of procedural guidance in a different evaluated harness.

**Proposed test:** Use a sandbox with stale state, malformed requests, structurally accepted but wrong-scope calls, premature replies and genuine confirmation boundaries. Compare checking every proposal, equally budgeted sampled checks, preview diagnostics and stop checks. Score independent intent satisfaction and side-effect preservation separately.
