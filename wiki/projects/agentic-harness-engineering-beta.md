---
uid: 19dd30b3-8993-4a3b-9723-8836b2551e72
title: "Agentic Harness Engineering Beta"
summary: "Interaction-derived requirements guide reviewed harness changes, with held-out scores used to assess the resulting system."
type: project
created: 2026-12-03
updated: 2026-12-03
depth: full
sources:
  - url: https://arxiv.org/html/2611.24924v1
    retrieved: 2026-12-03
---

# Agentic Harness Engineering Beta

Lin and colleagues collect interaction traces with simulated users, turn unmet needs into issues, consolidate issues into requirements and have an agent team propose general fixes. A proposed change must address a verified requirement and pass review before selection. Benchmark scores are reserved for evaluation rather than used to select changes during evolution. See the [preprint](https://arxiv.org/html/2611.24924v1).

## Results and limits

On 38 held-out coding tasks, the authors report pass@1 rising from 21.9% to 33.3% versus their base harness, with 40.8% fewer tokens. Their blind A/B study used six coding tasks and produced 48 valid pairs, of which 31 favored AHE-Beta. These are author-reported results in a bounded evaluation, not independent replication or evidence of similar gains on production workflows. The simulated-user setup and multiple simultaneous changes also limit what can be attributed to the review mechanism alone.

The study notes that some verifier-passing sessions did not deliver a completed reply, an instance of [[concepts/verified-completion-vs-apparent-success]]. Compare [[projects/agl-skill]]: both let agents change a harness, but their admission signals differ. A benchmark score is feedback for the AGL-SKILL optimizer; an evidenced requirement and a review are admission conditions in AHE-Beta.

## Proposed experiment

Run a fixed set of repository tasks with mid-run corrections. Keep the underlying model and tool permissions fixed. Compare score-guided candidate selection with requirement-guided selection, using a separate reviewer and hidden tests. Score both the independently verified artifact and delivery of an accurate final reply, including explicit failure when work is incomplete. Proposed, not executed.
