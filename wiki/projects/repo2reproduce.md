---
uid: 2980f105-edc3-4b25-bf16-79e778ec340f
title: "Repo2Reproduce"
summary: "A deterministic controller preserves paper-derived experiment settings through execution repair, validation and hardware porting."
type: project
created: 2026-12-08
updated: 2026-12-08
depth: full
sources:
  - url: https://arxiv.org/html/2612.07445v1
    retrieved: 2026-12-08
  - url: https://github.com/AMD-AGI/Repo2Reproduce
    retrieved: 2026-12-08
---

# Repo2Reproduce

## Mechanism

The [AMD preprint](https://arxiv.org/html/2612.07445v1) and [released repository](https://github.com/AMD-AGI/Repo2Reproduce) describe a stage-based reproduction workflow. The agent reconciles the paper's experiment with the corresponding code; a controller validates structured outputs and preserves that experiment across environment setup and bounded repairs. The execution manifest records the scientific configuration and expected outputs. The final grader distinguishes a matching claim from a comparable miss and an incomplete run.

## Evidence

Table 1 reports 21 of 25 matches for Repo2Reproduce and 13 of 25 for the general-purpose Claude Code baseline, both using Claude Opus 4.8. Three baseline tasks were incomplete, versus none for the system. This measures the bundled workflow at the authors' chosen settings. It does not isolate a skill or show reliability across labs. The SageAttention port illustrates why numerical agreement and performance are separate: the authors report that a valid port with subsequent kernel optimization still did not reproduce the paper's speed ratio.

## When to reuse it

For a reproduction agent, lock the target experiment before allowing build, dependency or device adaptation. Ask an independent reviewer or deterministic check to compare workloads and output conditions before looking at headline numbers. Preserve seed and tolerance choices, and report functional parity separately from performance changes. This is a scientific instance of [[concepts/verified-completion-vs-apparent-success]]; compare [[projects/tensorlean]] for the separate question of kernel-level proof obligations.
