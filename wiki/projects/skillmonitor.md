---
uid: b547f7a3-bc2f-4103-8e0c-7bdabe0619da
title: "SkillMonitor"
summary: "Uses a trained applicability monitor and a second judge to inject reusable procedure guidance at relevant execution steps."
type: project
created: 2026-12-29
updated: 2026-12-29
depth: full
sources:
  - url: https://arxiv.org/html/2612.44826v1
    retrieved: 2026-12-29
---

# SkillMonitor

## Mechanism and evidence

[SkillMonitor](https://arxiv.org/html/2612.44826v1) (Wang et al., December 28) extracts skills from failure trajectories and trains a 0.6B cross-encoder on skill/context applicability labels, with task splits made before synthesis. At execution, a threshold routes candidates to an LLM judge before injection. Table 2 reports macro-averaged gains over progressive disclosure of 5.42 points for Qwen3.5-9B (62.94 final, 9.4% relative) and 2.37 for DeepSeek-V4-Flash (78.90 final, 3.1% relative) across AppWorld, GAIA, BFCL-V3 and tau-squared bench. AppWorld ablations keep actor, library, splits and seeds fixed (Table 3): the full system scores 55.08 with .93 injections and 3.04 judge calls per task; shuffling delivery steps at .85 injections lowers score to 43.77, close to no-skill 43.60; omitting the judge gives 52.10 at .98 injections. A high-budget embedding gate scores 44.96 despite 2.98 injections and 23.4 judge calls. Cost comparisons on three benchmark groups with Qwen exclude AppWorld instrumentation, and report inference-time token/time savings, not amortized offline training costs. The learned gate is a model assessment, not enforced policy or universal skill transfer.

## Engineering implications

[[projects/skillrefiner]] addresses reusable skill quality while [[techniques/gated-admission-and-revalidation]] asks when otherwise valid guidance applies. The timing ablation adds evidence beyond description similarity, but it does not establish that a skill has authority or that a triggered procedure is safe. Compare [[concepts/delegated-authority-and-revocation]].

**Proposed test:** For a set of isolated workflow tasks, freeze the skill library and model. Compare global disclosure, step-triggered guidance, and shuffled delivery; match or explicitly record intervention costs and use independent acceptance tests. Keep authorization out of the learned applicability gate.
