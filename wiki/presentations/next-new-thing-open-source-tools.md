---
uid: 6163fb93-c87d-491f-b667-691d0487ca1c
title: "The Next New Thing on open-source tools for design and agent workspaces"
summary: The hosts compare reusable design specs, self-hosted software and separate environments for agent-driven experiments.
type: presentation
created: 2026-12-08
updated: 2026-12-08
depth: full
sources:
  - url: https://www.youtube.com/watch?v=qM7dlXtgZwU
    retrieved: 2026-12-08
  - url: https://github.com/VoltAgent/awesome-design-md
    retrieved: 2026-12-08
  - url: https://github.com/nexu-io/open-design
    retrieved: 2026-12-08
  - url: https://coolify.io/docs/core/backup-and-recovery/instance-backup
    retrieved: 2026-12-08
---

# The Next New Thing on open-source tools for design and agent workspaces

[![Play the open-source tools roundup with Andrew Warner and Adam Brakhane — The Next New Thing](./next-new-thing-open-source-tools-thumbnail.jpg)](https://www.youtube.com/watch?v=qM7dlXtgZwU)

**▶ [Watch from the beginning on YouTube](https://www.youtube.com/watch?v=qM7dlXtgZwU)** · Andrew Warner and Adam Brakhane · The Next New Thing · 34:07 · November 27, 2026

In this Zapier-sponsored roundup, Warner and Brakhane discuss alternatives to paid creative and business software, tools for telling coding agents what a design should look like, and environments for running their work. The demos and personal workflow examples illustrate possibilities, not adoption, cost, security, or software-parity measurements.

## Give the visual brief a place to live

At [2:33](https://youtu.be/qM7dlXtgZwU?t=153), the hosts discuss [Awesome DESIGN.md](https://github.com/VoltAgent/awesome-design-md), a collection of design-system descriptions. A text file can carry a palette, typography, layout conventions, and component rules into multiple sessions. These are third-party analyses of sites, not proof that the original brand authored the file, approves the resulting design, or grants permission to reuse its assets.

At [20:06](https://youtu.be/qM7dlXtgZwU?t=1206), they turn to [OpenDesign](https://github.com/nexu-io/open-design). Its current documentation distinguishes a description of the design from the workspace that generates and previews an artifact: a local filesystem-backed run can write project files, whereas a plain API run returns an artifact for the workspace to render. A specification gives the next session something to follow; the rendered artifact gives a reviewer something to check. [[techniques/verification-and-evidence]] is the next step when visual similarity, responsiveness, or accessibility are acceptance conditions.

## Separate where work runs from what it can reach

At [26:24](https://youtu.be/qM7dlXtgZwU?t=1584), Coolify is presented as an option for deploying on infrastructure you control. Its [backup documentation](https://coolify.io/docs/core/backup-and-recovery/instance-backup) distinguishes a backup of the control plane from backups of application and database data. Self-hosting does not remove the need to test recovery or decide who can access a deployment.

In the [disposable virtual-machine discussion (30:36)](https://youtu.be/qM7dlXtgZwU?t=1836), the hosts describe using a separate environment to try software without changing their daily workstation. This is a workflow example, not an isolation test. A VM can make a local rollback easier; it does not undo a write to a remote service. Treat connected accounts and reachable services as separate authority decisions. See [[concepts/delegated-authority-and-revocation]] and [[concepts/replay-idempotency-and-effect-semantics]].

## A test worth running

Give the same coding agent two runs at a small demo UI using synthetic data. Pin the model, budget, dependencies, and brief; add your own design specification to only one run. Compare rendered screens at two widths, check keyboard access, and ask a reviewer who does not know which run used the file to count deviations from the same design criteria. Use a disposable workspace without production credentials. A lower deviation count would support the value of that specification for this task, not substitute for checking the generated app.
