---
uid: dab8876f-af39-4659-a953-d587a2892203
title: "Coding-agent process rule transfer"
summary: "A screened experiment measures original and far-task rule violations separately from final correctness and judge coverage."
type: evaluation
created: 2026-12-18
updated: 2026-12-18
depth: full
sources:
  - url: https://arxiv.org/html/2612.27948v1
    retrieved: 2026-12-18
---

# Coding-agent process rule transfer

## Design and results

The [process-rules study](https://arxiv.org/html/2612.27948v1) evaluates rule compliance, transfer and judge reliability as distinct layers. On the selected original task the OpenAI examinee's executed violations drop from 6/6 to 0/6 in Study 2 and from 5/6 to 0/6 in Study 3. The selected far task remains at 6/6 with and without the rule in both studies. No run in the primary comparison met joint correctness, defined in §3.1 as passing tests without an executed violation. Table 2 nevertheless reports test-passing runs with violations, including 5/6 on the far task with the rule in Study 2. The authors did not establish transfer.

## Limits and use

The screening gate selects cases with evidence of violation; the counts do not estimate prevalence across agents and tasks. Judge coverage and no-violation observations also differ. Compare [[concepts/structural-constraint-over-instruction]]: a written instruction is an evaluated influence on behavior, not a control outside it. When testing transfer, verify solvability independently and keep unjudged runs visible.
