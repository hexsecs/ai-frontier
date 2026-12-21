---
uid: bdd2eba0-0205-4027-a286-0a7f67d4fcc3
title: "Tool use under documentation ambiguity"
summary: "Removing critical tool documentation creates a performance ceiling that frontier models approach but do not exceed."
type: evaluation
created: 2026-12-21
updated: 2026-12-21
depth: brief
sources:
  - url: https://arxiv.org/html/2612.03203v1
    retrieved: 2026-12-21
---

# Tool use under documentation ambiguity

## What the study measured

[The tool-ambiguity study](https://arxiv.org/html/2612.03203v1) removes critical information from tool documentation in data-retrieval tasks and computes expected performance ceilings. Frontier models perform near the ceiling at different ambiguity levels. Two results cut against a pure missing-information account: more complex functions impair performance even when documented, and models sometimes ignore documented parameter constraints. Documentation exploration recovers missing information only with high reasoning effort.

## Interpretation

Simple retrieval settings bound the claim. The ceiling construction separates "the information was not there" from "the model failed to use it," which a raw success rate cannot. Production tools add state and side effects the setting does not cover.

## Practical test

Delete one documented constraint from an internal tool description and check whether agent failures concentrate on that constraint or spread across unrelated parameters.
