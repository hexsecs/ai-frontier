---
uid: e0572de7-9eaf-4892-af2e-6437a08518ad
title: "Pretraining loss and agent capability"
summary: "Lab code-loss curves track next-token prediction, not a common cross-lab scale or a replacement for downstream task evaluation."
type: evaluation
created: 2026-12-08
updated: 2026-12-08
depth: full
sources:
  - url: https://www.anthropic.com/research/measuring-capabilities-pacing-frontier
    retrieved: 2026-12-08
  - url: https://openai.com/index/perplexity-and-intelligence/
    retrieved: 2026-12-08
  - url: https://metr.org/blog/2026-11-24-interpreting-a-recent-acceleration-in-pretraining-loss/
    retrieved: 2026-12-08
---

# Pretraining loss and agent capability

## What the curves can establish

[OpenAI's report](https://openai.com/index/perplexity-and-intelligence/) uses held-out internal code and [Anthropic's December 4 comparison](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier) adds Anthropic's own codebase curve. Log loss is an average penalty on the probability assigned to the observed next token. Lower loss is useful for comparing predictions under a fixed corpus and scoring protocol; it is not a common ruler across these two panels.

## Counterexample: similar loss, different benchmark scores

Anthropic reports that GPT-4o and o1 occupy one point near 0.904 in the OpenAI loss plot but reach 127 and 142.5 on Anthropic's aggregate capability index. GPT-4.5 also has lower loss than o3 (about 0.876 versus 0.902) but a lower score on that index (137 versus 149). Anthropic uses its internal aggregate index, not a universal standard. Post-training and inference-time behavior can contribute to capability differences that a base-model metric misses.

[METR's analysis](https://metr.org/blog/2026-11-24-interpreting-a-recent-acceleration-in-pretraining-loss/) estimates a 4–10-fold change in the rate of decline for the OpenAI loss series since early 2026, depending on fit. It does not observe a comparable acceleration on the aggregate capability series it examined. The slope is not an effect estimate for AI assistance; stronger attribution would need cross-domain held-out evaluations, training dates and resource histories.

## Practical comparison

Treat log loss as a diagnostic. For coding-agent selection, pin the harness and serving configuration, and compare task acceptance, cost and failure modes at deployment budgets. [[projects/step-limit-leaderboards]] offers a complementary counterexample: even a downstream benchmark can reverse a preference when the scoring rule changes. See [[concepts/protocol-relative-scores]] for which comparison conditions to record.
