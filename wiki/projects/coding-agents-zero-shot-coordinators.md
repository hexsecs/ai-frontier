---
uid: 5b15041a-dbea-46c2-b9f4-f1b4e8c17642
title: "Coding Agents Are Zero-Shot Coordinators"
summary: "Coding agents iteratively produce executable policies and are evaluated with partners not used during development."
type: project
created: 2026-12-03
updated: 2026-12-03
depth: full
sources:
  - url: https://arxiv.org/html/2611.37528v1
    retrieved: 2026-12-03
---

# Coding Agents Are Zero-Shot Coordinators

## Mechanism

The coding harness proposes and edits small executable policies using rollout feedback. The evaluation separates self-play from cross-play with other policies; the Hanabi experiment also gives natural-language conventions meant for compatibility with an existing bot. [Coding Agents Are Zero-Shot Coordinators, Introduction and sections on Overcooked V2, Yokai, and Hanabi](https://arxiv.org/html/2611.37528v1)

## Evidence and limits

The authors report strong inter-seed cross-play in Overcooked V2 and Yokai and better compatibility with a convention-following Hanabi bot in the tested settings. The pure generated policies fell short of the strongest Hanabi self-play and some cross-play baselines. A hybrid combines the generated conventions with a self-play-trained policy. Results do not establish coordination with real people or persistent multi-agent workflows. Evidence is author-reported and was not independently reproduced. See [[evaluations/multi-agent-value-and-coordination]] for the broader distinction.

## Proposed experiment

Train or select cooperative policies solely on a development simulator, then test against withheld partner policies and perturbed layouts. Measure cross-play separately from self-play; include one partner that follows a documented convention differently. Proposed, not executed.
