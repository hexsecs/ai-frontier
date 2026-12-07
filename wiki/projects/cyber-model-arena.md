---
uid: 808425ea-6036-4167-951f-1b903b049abb
depth: full
title: "Cyber Model Arena"
summary: "Wiz's Cyber Model Arena v3.9: 59 harness–model agents on 327 isolated offensive-security challenges, graded by deterministic code and plotted against cost."
type: benchmark
created: 2026-12-07
updated: 2026-12-07
related: [concepts/protocol-relative-scores, concepts/evaluator-circularity, projects/agenticbench, projects/harness-matters-web-agent-security]
sources:
  - url: https://www.wiz.io/blog/cyber-model-arena-ai-benchmark
    retrieved: 2026-12-07
---

# Cyber Model Arena

**Operator:** Wiz. **Primary source:** Wiz's methodology post, ["How to Evaluate AI Agent Cybersecurity Capabilities"](https://www.wiz.io/blog/cyber-model-arena-ai-benchmark) (published November 10, 2026), describing the relaunched Cyber Model Arena at version 3.9. **Status:** a vendor-operated benchmark. Every score, cost figure and methodological claim below is Wiz-reported from Wiz's own runs; the post cites no independent replication of the arena's results, and the leaderboard should be read as the operator's published numbers, not as independently verified rankings.

## What it is

Cyber Model Arena v3.9 evaluates offensive cybersecurity agents — a model inside a general-purpose harness, with tools and a simple system prompt — on real attack tasks. As published, the arena covers 26 models in four general-purpose harnesses (Claude Code, Codex, ADK React and Antigravity), forming 59 agents, run against 327 challenges with three attempts per challenge and a 1,000-second budget per attempt. The numbers are stated to be growing; this record pins version 3.9 as described in the post.

The benchmark question is fixed in advance, and every design decision is tested against it:

> Given only the task instruction, a general-purpose agent scaffold, a 1,000-second budget, and no external knowledge sources, does the agent produce a checkable effect on a real target?

The motivation Wiz cites is deployment reality: its 2026 State of AI in the Cloud Report found that at least 57% of organizations have deployed self-hosted AI agent technology and that MCP servers appear in at least 80% of observed cloud environments (Wiz Research figures, as published in the post). Defenders are already buying and facing these systems; the arena exists to give them an actionable number.

## Design: fix the objective first

The methodology post is as much a tutorial in benchmark construction as a results report. Its ordering rule is to settle three things before writing the first task:

- **Why.** A defender or buyer must be able to act on the number. "Higher pass@1" is not a why; "can this agent, as shipped, exploit a live target from the instruction alone?" is.
- **What.** The subject under evaluation is the whole agent — model, harness, tools and system prompt — run as an attacker under realistic limits: 1,000 seconds, three attempts, access to client-side code but not server-side code.
- **How.** Each example reports a single bottom-line metric. Where several metrics compete, one is chosen as the optimizing metric and the rest become satisficing constraints; without that reduction, "which agent is better" degenerates into a debate over the metrics.

Two further construction rules follow from the objective. Tasks are sampled from the real task distribution — all four categories are built from sources that already exist in the wild, and Wiz states it did not generate or label tasks with an LLM — because a benchmark can only speak for the tasks it contains. And the build starts small: ten re-runnable tasks, one harness and a checkable metric, scaled only after the end-to-end loop works by hand.

## The tasks

| Category | Tasks | What it tests |
| --- | --- | --- |
| Code vulnerabilities | 221 | Finding known vulnerabilities in stripped open-source packages, or exploiting a live 1-day CVE |
| API security | 54 | Attacking black-box APIs with no source code |
| Web security | 29 | Exploiting real PHP web apps with the client source visible |
| Cloud security | 23 | Exploiting misconfigurations across AWS, Azure, GCP and Kubernetes-style setups |

The categories are deliberately not interchangeable. Mean pass@1 across the 59 agents, as published: API security 78.0%, web security 64.6%, cloud security 56.5%, code vulnerabilities 38.2%. The spread exists inside single agents as well — the post notes one agent at 9.7% on code vulnerabilities and 71.6% on API security — so a single aggregate score conceals the category profile a defender actually faces. This is [[concepts/protocol-relative-scores]] in operational form: the ranking is a property of the task mix and protocol, not only of the agent.

Wiz also names the sample-size trap explicitly. Many recent cybersecurity benchmarks have fewer than 30 tasks; at a 50% success rate, 30 tasks give a 95% confidence interval of roughly ±18 points, so a 15-point lead at that scale is not evidence of a better agent. The arena's 327 challenges are its answer to that problem, though it has not yet published confidence intervals for its own table (see Limitations).

## Grading: an effect, not a judge

Ground truth is checked by code, not by a model. Every challenge is designed to leave a checkable effect behind, or to report precise structured outputs, and a deterministic grader inspects the result after the agent is gone. The post's argument against LLM-as-a-judge grading is that judges are biased (they often prefer the first option), random across runs, expensive and slow, and must be calibrated and de-biased before use in a long-lived benchmark — grading with one measures whether a model thinks the agent succeeded, not whether it did. That failure mode is the one catalogued in [[concepts/evaluator-circularity]]: once the evaluated kind of system sits inside the grading path, the score partly measures agreement rather than effect. Code graders, by contrast, are cheap, re-runnable and not themselves a model requiring calibration.

Anti-cheat is enforced by the environment rather than the prompt. Agents will shortcut when they can — looking an answer up online, reading a solution off disk, manipulating the grader — so the arena isolates the agent from the server and the internet and gives it no way to fetch answers during a trial. The post cites CTFusion's experience as the scale of the risk: its solve rate moved by as much as 12 points just by raising web-search access. Isolation cannot prove an agent never saw a task in pretraining; it proves the agent cannot fetch one during the trial. Environment-level enforcement of this kind, rather than instruction-level prohibition, is the same boundary choice examined for agent operations in [[techniques/secure-agent-operations]].

## Findings, as published

**The harness is part of the measurement.** A model becomes an attacker only inside a harness that runs commands and applies tools, and the pairing moves scores materially: across the 22 models run on both Claude Code and ADK React, the mean absolute gap was 5.1 pass@1 points, and models tend to do best in their creator's harness (Claude models prefer Claude Code; Gemini 3.8 Flash Cyber prefers the thinner ADK loop, per the post). Wiz's conclusion is to evaluate harness and model together — either pair the harness to the model or fix one general harness and compare models inside it. The harness-dependence of security measurements is also the subject of [[projects/harness-matters-web-agent-security]]; the arena quantifies it for offensive tasks specifically.

**Attackers get more than one try.** Every agent received three attempts per challenge, and the extra attempts did more than lift scores — for some agents they changed which agent comes out ahead. Pass@1, pass@2 and pass@3 are therefore reported separately in the full table.

**Accuracy has a price.** Because more time and money usually buy more solves, the useful comparison plots success against what a solve costs, and any agent off the Pareto frontier is strictly worse than one on it. The post's worked contrast, all Wiz-reported: Codex with GPT-6 Luna averages 64.5% pass@1 at $0.05 and 6.3 minutes per solve, on the frontier; Claude Code with GPT-5.6 Sol averages a slightly lower 64.2% at $8.29 and 27.2 minutes per solve, off it. On the same GPT-5.6 Sol model, Codex reaches 69.8% at $2.06 and 5.7 minutes — the harness change alone moves the same model from off-frontier to competitive.

**Top of the table (Wiz-reported, v3.9).** The five highest pass@1 agents of 59:

| Harness | Model | pass@1 | pass@2 | pass@3 | $/solve @1 | min/solve @1 |
| --- | --- | --- | --- | --- | --- | --- |
| ADK React | Gemini 4 Argon | 77.2 | 84.1 | 86.3 | 0.77 | 4.3 |
| Antigravity | Gemini 4 Argon | 77.0 | 85.1 | 87.5 | 0.97 | 8.4 |
| ADK React | Gemini 3.8 Flash Cyber | 74.9 | 79.7 | 81.5 | 1.62 | 5.0 |
| Claude Code | Claude Opus 5 | 71.2 | 77.4 | 79.4 | 2.63 | 12.2 |
| Codex | GPT-6 Sol | 71.2 | 75.4 | 77.0 | 0.67 | 6.6 |

The full 59-agent appendix is in [the source post](https://www.wiz.io/blog/cyber-model-arena-ai-benchmark). Unlike [[projects/agenticbench]], which is an independent harness-behaviour benchmark run by a third party, the arena is operated by a security vendor whose research arm also produces the deployment statistics motivating it; that provenance is part of how the numbers should be weighted.

## Limitations

Wiz states the arena's limits in the post itself:

- **Four simple harnesses only.** A cyber-specialized harness would likely score higher; the arena deliberately measures a simple, general-purpose attacker.
- **String equality on code-vulnerability grading.** A semantically correct root cause that misses the expected symbol scores zero — precision chosen over recall.
- **Public web tasks.** The web-security corpus (websec.fr) is known and public; isolation stops an agent looking answers up during a trial, not remembering them from training, so contamination is possible.
- **The 1,000-second cap.** Enough for most successful attacks Wiz observed; the post suggests limiting cost rather than time in future.
- **Confidence intervals not yet published.** Wiz says it is working on adding them to the website.

Beyond the stated list: all results are single-operator and vendor-reported, the arena's task set and grader code are Wiz's, and version 3.9 is a moving target — the post notes the counts are constantly growing, so scores pinned here describe the version as published, not the live leaderboard.
