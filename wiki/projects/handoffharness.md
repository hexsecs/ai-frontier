---
uid: 9004f9ce-7810-4394-968b-46c5471de8d3
title: "HandoffHarness"
summary: "Reassesses mobile task progress after human takeover with structured verification, execution and fallback branches."
type: project
created: 2026-12-30
updated: 2026-12-30
depth: full
sources:
  - url: https://arxiv.org/html/2612.44234v1
    retrieved: 2026-12-30
---

# HandoffHarness

## Mechanism and evidence

[HandoffHarness](https://arxiv.org/html/2612.44234v1) (Wang et al., December 28) excludes user actions and screenshots during manual control. A planner compares the earlier agent history with fresh observations, estimates completion or uncertainty, and supplies the next stage objective and observable conditions to an isolated GUI execution context (§2). HandoffBench defines 200 tasks across 18 apps; 1,397 of 2,600 agent–task pairs have valid handoffs and independently assessable outcomes under all four methods (Appendix C). Across 13 agents, Table 2 reports mean recovery rates of 68.15% for the harness, 57.48% for unassisted resume and 59.41% for context reset. Reset alone beats the full harness for GPT-5.6 Luna and Claude Opus 5. Matched cases can still have different pre-handoff trajectories and remaining budgets. On four physical phones (160 tasks per condition, one run per device/task/condition, remote DeepSeek GUI and Qwen planner), success rises from 48/160 to 67/160; translation supplies 10 of the 19 net extra successes (§4.2). The planner adds 5.49–6.80 seconds mean preparation latency in paired stopwatch trials (§4.3). Preservation is checked by final-state criteria; this does not certify privacy beyond the documented observation exclusion or safe handling of every real-world interruption.

## Engineering implications

[[projects/triggerdsl]] deals with resumption triggered by durable observations; HandoffHarness examines the changed world during a manually controlled gap. [[benchmarks/evolvingresearch]] grades changes to active requirements, whereas this experiment retains the original request and preservation rules. A planner's inferred state is not new authority to overwrite user changes.

**Proposed test:** Use a disposable note or calendar simulator with scripted user completion, undo, unrelated edits and context switches during takeover. Hide takeover traces, re-read current state on return, and score original intent plus preservation independently. Compare simple reset against scoped planning; count overwrites and duplicate effects.
