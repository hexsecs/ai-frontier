---
uid: 8610088d-6dab-46b1-88e7-23009611e5b5
depth: full
title: "Best Open Source Coding Models 2026: Pick by RAM"
summary: "DevHives' student guide to picking open-weight coding models by RAM: a 0.55-byte-per-parameter rule, five models, and a benchmark-literacy check."
type: evaluation
created: 2026-12-07
updated: 2026-12-07
related: [projects/qwen4-35b-a3b-deep-dive, concepts/protocol-relative-scores, concepts/evaluator-circularity, projects/cyber-model-arena]
sources:
  - url: https://devhives.in/blog/technology/best-open-source-coding-models-students/
    retrieved: 2026-12-07
---

# Best Open Source Coding Models 2026: Pick by RAM

**Source:** DevHives, a web-development education site. **Published:** December 6, 2026. **Primary source:** the guide ["Best Open Source Coding Models 2026: Pick by RAM"](https://devhives.in/blog/technology/best-open-source-coding-models-students/). **Status:** a secondary synthesis written for students. The guide reports no firsthand measurements of its own — its author states plainly that they have not timed the headline model on their own machine — so every figure below is attributed to the source the guide itself cites: vendor pages, OpenRouter's model list, Unsloth's measured files, or VDF's local-models guide. Nothing in the guide is an independent replication, and this record does not present its recommendations as the wiki's own.

## What it is

The guide covers five open-weight coding models — Qwen4-35B-A3B, Amazon Ergo and MiniMax M4 from December 2026, plus the older Devstral Small 2 and Qwen3-Coder-Next — and orders the choice by the reader's machine rather than by benchmark rank. Its headline conclusions: for most students, Qwen4-35B-A3B is the best open model to run locally, and Amazon Ergo is the one to use through an API. Pick by RAM and budget, the guide argues, not by the leaderboard.

## The method: memory before benchmarks

The planning rule comes from [VDF's guide to local coding models](https://vdf.ai), as cited by DevHives: a model's 4-bit footprint is roughly its total parameters × 0.55 bytes. For mixture-of-experts models the two parameter counts do different work — active parameters set speed, because only a few experts run per token, while total parameters set memory, because every expert must reside in memory even while idle. The guide adds a headroom warning aimed at agent use: agent tools send long inputs, and long inputs need working memory beyond the file itself, so a model that barely fits for chat can fail during agent work.

Applied to the guide's own examples: Qwen4 at 35B total gives about 19 GB by the rule, before the operating system and editor; Ergo at 1.1T gives about 605 GB, which is why a 16 GB laptop struggles with the first and cannot touch the second.

## The five models, as the guide reports them

| Model | Total / active | License | Context | Released | Memory at 4-bit | DeepSWE (source differs) |
| --- | --- | --- | --- | --- | --- | --- |
| Qwen4-35B-A3B | 35B / 3B (OpenRouter) | Apache-2.0 | 1M | Dec 4, 2026 | 24 GB machine (Unsloth, measured files) | 61.8 on v1.1 (OpenRouter) |
| Amazon Ergo | 1.1T / 55B (Amazon) | Amazon Ergo Open-Weights License (custom) | 1M | Dec 1, 2026 | ~605 GB by the 0.55 rule | 74.2 (Amazon; version unnamed) |
| MiniMax M4 | 2.74T / 66B (OpenRouter) | Open-weight | 1M | — | ~1.5 TB by the 0.55 rule | Not listed |
| Devstral Small 2 | 24B dense (VDF) | Apache-2.0 | — | Earlier | Fits an RTX 4090 or a 32 GB Mac | Not listed |
| Qwen3-Coder-Next | 80B / 3B (VDF) | Apache-2.0 | — | Earlier | ~44 GB at 4-bit | Not listed |

The guide treats Ergo and MiniMax M4 as API-only in practice for students: both are far beyond any laptop, and M4's reasoning on every request makes simple questions cost more than they should. Devstral Small 2, being dense, is slower per token than an MoE model of similar size but is the easiest of the five to fit on a workstation; Qwen3-Coder-Next answers fast because few parameters are active, but few students own a machine with the memory for it.

### The unresolved Qwen4 size discrepancy

The guide flags a disagreement it could not resolve, and this record preserves it as unresolved. OpenRouter and Unsloth list Qwen4-35B-A3B at 35B total and 3B active, and the guide's table follows them. The Hugging Face model card lists about 3.8B active plus about 20.5B parameters it labels PLE (per-layer embeddings — large lookup tables stored beside the main layers, counted separately from the active parameters) for about 56B total; the guide's author could not confirm from the card how those figures add up to 56B. The distinction is not academic: by the 0.55 rule, 35B gives about 19 GB and 56B gives about 31 GB, and 31 GB would not fit a 24 GB machine. The guide's 24 GB advice therefore rests on Unsloth's measured file sizes, not on the rule, and it tells readers to check Unsloth's file list before downloading.

[[projects/qwen4-35b-a3b-deep-dive]] records the same accounting from the model-card side — a 35B MoE decoder joined by a roughly 20B embedding table and a 2B prediction head, 56.8B in total. The two records agree on the discrepancy itself: the headline "35B" name and the card's full parameter accounting are different numbers, and which one a sizing rule should use depends on what actually ships in the file.

## The decision tree

The guide's selection procedure, by machine memory (on a Mac, unified memory; on a PC, the graphics card's VRAM):

- **16 GB — go to an API.** Qwen4 at 3-bit needs about 18 GB per Unsloth, so it will not fit with an editor open. The guide could not verify a good local coding model under 24 GB from its sources, so it routes these readers to an API such as Qwen4 on OpenRouter.
- **24 GB — run Qwen4-35B-A3B** at 4-bit, using Unsloth's file.
- **32 GB or more — the older mid-size models.** Devstral Small 2 fits, and Qwen3-Coder-Next fits once the machine reaches its 44 GB mark (per VDF).
- **API budget only — OpenRouter.** The guide's worked student example: about a million input tokens and a million output tokens a month on Ergo at Bedrock's listed prices ($1 per million input, $3 per million output, per Amazon) comes to about $4 for the month. It cautions that agent usage grows faster than chat, because agents resend files on every step.

## Ergo, as Amazon reports it

The Ergo figures are Amazon's own, from its launch page, and the guide labels them as such. Amazon reports Ergo placed second on DeepSWE and second on AutomationBench-AA with 70.0, and cites 65.4 on FMR-Bench AI SWE — Amazon's internal test, which nobody outside Amazon can rerun. Amazon further claims Ergo is about 50% faster and about 10% cheaper than Kimi K3.1 Pro; that is Amazon's comparison, not an independent one. Ergo's custom open-weights license is not Apache-2.0, and the guide tells readers to read its terms before using Ergo in a paid product.

## Reading the scores: the guide's benchmark-literacy section

The guide's most transferable content is its warning about its own table. The scores it quotes come from vendor pages and OpenRouter, not from one shared run. Test names and versions are not interchangeable: Amazon lists Ergo at 21.3 on Terminal-Bench Science 0.1 while OpenRouter lists Qwen4 at 21.2 on Terminal-Bench 4.1 — the numbers look equal, but they are different tests, so the pair says nothing. The two DeepSWE scores in the table likewise come from different sources, and only Qwen4's names a version (v1.1), so the guide instructs readers not to compare them directly. Vendor-run scores come from the company selling the model, which picks the settings, the prompt and sometimes the task set.

Before repeating any headline score, the guide gives four questions to ask: what task does the test use; who ran it, the vendor or an independent group; which version of the test is it; and can anyone outside the company rerun it? This is [[concepts/protocol-relative-scores]] applied at the level of a buying decision — a score is a property of the task, the runner and the protocol version, not of the model alone — and the internal-test case (FMR-Bench) is the limiting form of [[concepts/evaluator-circularity]], where the evaluated system's owner also owns the grading path and no outside check is possible. [[projects/cyber-model-arena]] shows the contrasting design: a single operator running every agent under one fixed protocol, which is what makes its internal comparisons meaningful even though its numbers remain operator-reported.

## Limits of this record

The guide is a secondary synthesis of vendor and community sources, assembled days after the December 2026 launches; its author reports no firsthand timing of Qwen4 on their own machine, so it contains no independent speed or quality measurements. Its local-fit advice for Qwen4 depends on Unsloth's measured file sizes and on the unresolved 35B-versus-56B accounting above. Prices, file sizes and model listings are as of the guide's December 6, 2026 publication and will move.
