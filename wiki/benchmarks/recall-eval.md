---
uid: 2caec95a-b731-4534-b1b0-b65d10c6213e
title: "recall-eval"
summary: "Message-linked evidence retrieval tests for agent transcripts, with context size reported beside recall."
type: benchmark
created: 2026-12-11
updated: 2026-12-11
depth: full
sources:
  - url: https://huggingface.co/blog/recall-eval
    retrieved: 2026-12-11
---

# recall-eval

## What is measured
The [December 9 Hugging Face release](https://huggingface.co/blog/recall-eval) reports 676 questions across six sets in three languages, including coding-agent traces and chat controls. Scores are tied to annotated message identities. Found@8 asks whether any of the first eight results actually exposes a tagged message; the report also tracks result order and reply size. It does not grade the next agent's reasoning or work product.

## What fails before reranking
For the single-message BM25 baseline, the authors report that 19–33% of questions in the coding-agent sets had no answer message even among the top 30 candidates. Reranking that same pool cannot recover an absent message. Surrounding exchanges can expose relevant context, but larger returns also spend more context; report those costs rather than treating any recall gain as free. The publisher tuned its own funes memory tool on these data, so the reported comparison is not an out-of-sample product ranking.

[[benchmarks/dejavubench]] measures a later stage: a new agent has to turn preserved state into useful behavior. The two checks can fail independently. See [[techniques/agent-skills-and-memory]].

**Proposed test:** In cleared coding transcripts, annotate evidence for decisions and test outcomes, then report candidate-pool coverage, top-k evidence recall, response tokens and held-out task acceptance separately.
