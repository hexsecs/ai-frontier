---
uid: 00a108f9-501c-41f5-acd2-46d953ee8747
title: "RSI-Galaxy"
summary: "Evolves task-specific harness modules and distills passing traces into a separate general agent checkpoint."
type: project
created: 2026-12-26
updated: 2026-12-26
depth: full
sources:
  - url: https://arxiv.org/html/2612.41368v1
    retrieved: 2026-12-26
---

# RSI-Galaxy

## Mechanism and evidence

[RSI-Galaxy](https://arxiv.org/html/2612.41368v1) (Li et al., December 24) fixes the main execution loop while evolving prompt, plan, tool, memory and compaction modules from traces. A separate scoring sandbox returns scalar feedback without exposing private graders (§3.1.3). The authors evaluate 814 tasks across AutomationBench, MCPMark Verified and SkillsBench with the same DeepSeek-V4.1-Flash-1017 executor in ReAct and Codex. After at most five task-specific revisions, the selected harness is frozen and re-executed once in a fresh sandbox. Relative to the unmodified ReAct, reported gains are 6.33, 5.51 and 4.79 percentage points respectively (Figure 5; SkillsBench uses mean reward rather than full-pass rate). Cross-model transfer on the same AutomationBench tasks shows 76 gained and 50 lost solves with GLM-5.3-Flash (Figure 6). Fresh execution and transfer to a new model are not held-out task transfer, and the extra search budget is not matched by the single-run baseline. In a separate training experiment, the authors exclude benchmark tasks and near-duplicate workflows from training, distill selected traces into Qwen3.6-27B and remove collection harnesses for evaluation. Full task-by-harness collection scores 64.93 versus 56.55 for Static Pass@4, a macro-average of three different benchmark scores (Table 2); strongest checkpoints are selected at different steps. The reported 40→24-turn median covers first passing trajectories of common solved training tasks and excludes failed attempts and search overhead (Table 1), not total collection cost.

## Engineering implications

Compare [[projects/agentic-harness-engineering]], where inspectable harness edits are the improvement object. RSI-Galaxy deliberately changes that locus in a later phase by training the student; neither outcome establishes preservation of all solved cases. [[concepts/preservation-aware-agent-improvement]] calls for a paired regression ledger. See [[concepts/improvement-lives-in-external-state]].

**Proposed test:** Run fixed-budget static retries and module evolution on matched development tasks, then freeze the module and test unseen tasks separately. Keep gains, losses, total cost and successful-trace cost distinct; compare trained checkpoints at matched steps and on untouched tasks.
