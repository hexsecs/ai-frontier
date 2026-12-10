---
uid: 8da13cc1-44ef-4922-9204-955a6166bef7
title: "puq code: measuring coding-harness cost"
summary: "A production harness team separates context-carry cost, cache integrity and call count in controlled coding sessions."
type: case-study
created: 2026-12-10
updated: 2026-12-10
depth: deep
sources:
  - url: https://arxiv.org/html/2612.11850v1
    retrieved: 2026-12-10
---

# puq code: measuring coding-harness cost

[Torun and Yılmaz’s December 7, 2026 preprint, §§3–7 and Table 5](https://arxiv.org/html/2612.11850v1) records token categories and prices them on a fixed table. Their cumulative harness changes included deterministic test-output summaries, a stable session prefix, uncached-tail repairs, and batching to remove redundant calls. The decision model used for tool choice and search remained present; it did not switch the main model or effort in this comparison.

The reported mean cost for twelve turns fell from $6.70 to $3.28 for Opus and $2.22 to $1.59 for Sonnet, with every turn passing its study checks. Most individual steps were not statistically resolved and each arm had two or three sessions per model and state. These are developer-reported results, not typical customer invoices or independent parity testing. A useful comparator is [[projects/sqz-context-compression]]: shorter tool output is a diagnostic until a separate criterion establishes that the retained evidence supports accepted work.
