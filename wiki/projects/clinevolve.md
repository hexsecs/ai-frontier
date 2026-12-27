---
uid: e87d40fa-2263-40f7-ad53-ca0bfd47a5f8
title: "ClinEvolve"
summary: "Repairs executable clinical-agent programs under measured regression gates and tests self-editing repairers after resetting task programs."
type: project
created: 2026-12-27
updated: 2026-12-27
depth: full
sources:
  - url: https://arxiv.org/html/2612.41292v1
    retrieved: 2026-12-27
---

# ClinEvolve

## Mechanism and evidence

[ClinEvolve](https://arxiv.org/html/2612.41292v1) (Xi et al., December 24) uses sandboxed meta-agents to edit executable task programs with an archive of candidates and prespecified gates on held-out patients. The study characterizes 2,400 retrospective MIMIC-CDM cases; in the 2,389-patient locked sequential-repair test, treatment-guideline failure falls from 32.6% to 23.3% (Figure 3). Newly wrong patients across clinical endpoints are 10.1%, versus 9.7% for rerunning the unchanged agent. Removing both the archive and gates yields larger target gains but 18.7% newly wrong, with laboratory-interpretation deterioration; the combined removal does not isolate each gate's effect. In a separate experiment the authors delete evolved task programs and their histories, confirm byte-identical fresh programs, and compare original and self-modified repairers on 2,391 locked meta-test patients (Figure 4). With ten downstream candidates each, treatment-guideline failure drops 10.5 versus 7.3 percentage points (95% CI for difference 2.2–4.2); source-stage self-modification compute is extra. The benefit persists in the reported cross-backbone comparison. Endpoint gates are deterministic trajectory measures; clinicians assess surviving code changes for plausibility, not actual patient outcomes. All experiments are retrospective, not evidence of safe clinical deployment, and the self-modified repairer's advantage was not established in the external EHR environment.

## Engineering implications

The reset distinguishes improvement of a reusable repair procedure from the accumulation of successful task patches. It complements [[projects/rsi-galaxy]]'s training-versus-harness distinction and [[concepts/preservation-aware-agent-improvement]]'s case-level accounting. The unchanged-agent repeat estimates an empirical noise floor rather than making the observed 10.1% newly wrong rate harmless. [[concepts/improvement-lives-in-external-state]] explains why the location of persisted capability matters.

**Proposed test:** In an isolated software repair benchmark, develop the repairer on one set of tasks, delete the repaired worktrees and histories, and compare repairers on byte-identical fresh worktrees with matched feedback and downstream budgets. Track total development cost, previously passing cases lost, replicate noise, and gains on locked cases. This is a testing design, not a recommendation for medical automation.
