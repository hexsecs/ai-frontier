---
uid: f61787f3-b200-43bf-afdf-58c7bcf05703
title: "Ramulus"
summary: "Carries research across campaigns in an engine-maintained tree of immutable checked claims with explicit closure conditions."
type: project
created: 2026-12-25
updated: 2026-12-25
depth: full
sources:
  - url: https://arxiv.org/html/2612.41435v1
    retrieved: 2026-12-25
---

# Ramulus

## Mechanism and evidence

Mo, Cheng and Ding's December 24 [preprint](https://arxiv.org/html/2612.41435v1) stores research in a file-backed tree. The root states the problem, closure criterion and accepted sources; claims retain proofs, checks and dependencies, and established claims are corrected by new nodes rather than overwritten (§2). Only a deterministic engine writes the tree, and another agent must check a claim before it is established. The authors report two proofs of the exact worst-case stretch factor of planar Delaunay triangulations (approximately 1.5934986), with numerical portions checked using interval arithmetic and the authors taking responsibility for the proofs (§3.4). One proof spans two campaigns; the later campaign starts from earlier claims. People selected accepted sources, wrote or approved problem statements, and chose the research question promoted to a campaign (§6). One long-open problem cannot establish the system's general success rate; neither agent critique nor numerical checks alone verify every proof step. The paper links [code and proofs](https://github.com/MoGuanlin/Ramulus); they were not independently executed here.

## Engineering implications

Unlike [[benchmarks/researchtree]], which measures reconstruction from independently graded problems derived from already-published papers, Ramulus describes open research campaigns and durable claim dependencies. A checked node is an intermediate evidence object, not sufficient alone to establish closure of the root. See [[techniques/embodied-and-scientific-agents]].

**Proposed test:** Choose a bounded mathematical or software-verification question with a precise closure criterion. Interrupt after checked intermediate claims, restart with a separate agent, and test whether it can trace the dependencies, flag a planted faulty premise and satisfy an independently graded final contract.
