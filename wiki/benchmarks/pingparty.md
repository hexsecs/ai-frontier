---
uid: 0b60cb5a-10fb-479b-80df-e159e5d8bfd4
title: "PingParty"
summary: "Cooperative simulations compare paused and live execution to measure the cost of inference and communication latency."
type: benchmark
created: 2026-12-05
updated: 2026-12-05
depth: brief
sources:
  - url: https://arxiv.org/html/2612.04935v1
    retrieved: 2026-12-05
---

# PingParty

PingParty compares agents in the same cooperative tasks with a paused environment and with continuous elapsed time. The paused condition measures what the policy can do if the simulation waits; the live condition measures how often that capability can be exercised by the deadline. The paper compares text communication with a fixed-vocabulary scoring interface, using task-specific actions.

The reported loss under live conditions belongs to the evaluated game mechanics and serving setup, not physical robot teams. Treat action latency and success as separate measurements in [[techniques/evaluation-and-simulation]].
