---
uid: a641de0a-bb2c-47be-9dc9-94e3d9ea2a10
title: "Pi coding agent: pending tool namespaces"
summary: "Pi lets code-mode scripts begin before declared tool namespaces finish connecting, while matching calls wait for an explicit outcome."
type: project
created: 2026-12-20
updated: 2026-12-20
depth: full
sources:
  - url: https://github.com/earendil-works/pi/releases/tag/v1.10.0
    retrieved: 2026-12-20
---

# Pi coding agent: pending tool namespaces

## Mechanism

In [Pi v1.10.0](https://github.com/earendil-works/pi/releases/tag/v1.10.0) (December 11), extensions can declare a pending namespace with a readiness signal. This separates starting a script from resolving a dependency: calls into the matching namespace wait until the tools register, the dependency fails, or the wait times out. A discovery operation can indicate that connection is underway rather than treating a missing tool as permanent. The old pre-discovery hook's behavior changes; an extension that depended on it to load tools needs the documented migration.

## Boundary and use

This is a release-reported behavior, not a measured latency or reliability improvement. It is also not permission to call the newly ready tool. For [[techniques/durable-agent-execution]], measure the state of the dependency separately from the lifetime of the work and from the success of a later call. An engineer can test this with a dummy delayed tool, a failed connector, and a script that makes independent progress before either state settles.
