---
uid: 7335509d-6aa4-4e3f-849a-28d4810f67c9
title: "ScreenPlay"
summary: "Paired game tasks compare computer-use agents across screenshot controls and textual state with symbolic actions."
type: benchmark
created: 2026-12-16
updated: 2026-12-16
depth: full
sources:
  - url: https://arxiv.org/html/2612.22981v1
    retrieved: 2026-12-16
---

# ScreenPlay

## Instrument

[Si and colleagues](https://arxiv.org/html/2612.22981v1) evaluate 90 tasks drawn from six native open-source game projects. A paired subset of 45 uses the same scenarios, mechanics and native outcome verifier, contrasting screenshot observations and keyboard/mouse actions with textual observations and bounded symbolic actions. The action and observation surfaces both change, so it is not a perception-only ablation.

## Results and limits

Across five evaluated models on the paired tasks (Table 4), GPT-6 Sol leads the GUI arm at 38/45, succeeds on 39/45 in text and ranks last in text. DeepSeek V4.1 Flash reaches 43/45 in text versus 34/45 in GUI. The pairing reveals reversals: two GPT-6 Sol successes in GUI are failures in text. Net improves for all models, while Fifteen worsens for four (§6.4). These are author-reported results for bounded game tasks, not an estimate of productivity for other interfaces or domains.

## Engineering use

[[techniques/evaluation-and-simulation]] separates what an instrument controls from what its score can stand for. When comparing interfaces, record replayable start conditions and preserve the outcome verifier; reveal the paired disagreement counts and report task-family scores as well as the mean. Use interaction traces for diagnosis rather than as a replacement for verifying the final outcome.
