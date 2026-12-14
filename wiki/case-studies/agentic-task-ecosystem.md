---
uid: c26e213a-19b5-4f77-a26d-050836ca078c
title: "Agentic Task Ecosystem"
summary: "An observational MCP catalog study distinguishes published tool supply from task-level automation."
type: case-study
created: 2026-12-14
updated: 2026-12-14
depth: full
sources:
  - url: https://arxiv.org/html/2612.17438v1
    retrieved: 2026-12-14
---

# Agentic Task Ecosystem

## What is observed

[Munyikwa and colleagues](https://arxiv.org/html/2612.17438v1) build a tagged corpus of 694,411 deduplicated tools drawn from 123,069 public MCP server listings. For the top-down crosswalk they embed tool descriptions and software-performable O\*NET task statements, send the nearest task per tool to a model judge, and count only judged full matches. A preparatory step or mere information retrieval for a broader task does not qualify. A bottom-up taxonomy also finds components, bundles and agent-management work that the occupational crosswalk can miss.

## Evidence and limits

The judge classified 18,058 tools as full matches (2.6%). A stratified human check of 120 positive matches estimated 76.7% precision. That number concerns sampled positive classifications, not coverage of missed matches. Public directory representation, wording, embedding retrieval and judging all affect the estimate. The study observes advertised functionality rather than deployment, authorization, workflow completion or labor displacement.

## Application

An engineering team can use the taxonomy distinction without importing the occupational rate into its deployment. Inventory callable tools beside the deliverables that need them. For each deliverable, record prerequisite data, the necessary authority, the sequence or dependency structure, and an independent acceptance check. [[concepts/verified-completion-vs-apparent-success]] distinguishes a reported intermediate result from accepted completion. [[evaluations/reusable-partial-order-skills]] offers a separate example of measuring a composed executor, not a replication of the catalog result.
