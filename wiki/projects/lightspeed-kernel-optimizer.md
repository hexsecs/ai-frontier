---
uid: 9761fa57-1865-4a20-9579-1b4e670fa62e
title: "Lightspeed CUDA kernel optimizer"
summary: "Agent-guided CUDA optimization with controlled measurement, reference checks and explicit device-state boundaries."
type: project
created: 2026-12-23
updated: 2026-12-23
depth: full
sources:
  - url: https://arxiv.org/html/2612.37458v1
    retrieved: 2026-12-23
---

# Lightspeed CUDA kernel optimizer

## Mechanism

The December 22 preprint describes optimizing CUDA kernels with a search controller, interleaved measurements against a reference, controlled clocks, a float64 numerical oracle and state restoration. Candidate generation can be parallel while GPU measurement is serialized.

## Evidence and limits

On the reported RTX 5090 VAE ResNet workload (20 shapes), fifteen unchanged-code comparisons were rejected as improvements; the 2.14× result relative to the author's fastest PyTorch reference combines MCTS and manual edits. The later interim 14-problem geometric mean of maximum retained results (4.24×, seeds alone 3.53×) is not a matched comparison of controllers. Two candidates violate stricter precision/device-state rules and two tasks have inconclusive robustness; cost may move outside the measurement window (§§8.1, 8.7). The later batch is not independently recomputed. One GPU and specific workloads delimit the evidence.

## Engineering takeaway

[[techniques/verification-and-evidence]] treats evaluator scope as a constraint. Fix the workload matrix, precision, cost accounting, state restoration and unchanged-code control before promoting a searched candidate. Compare [[case-studies/cfd-port-bitwise-validation]], where a small numerical check missed failures exposed by other execution configurations. Neither study establishes generally autonomous optimization.
