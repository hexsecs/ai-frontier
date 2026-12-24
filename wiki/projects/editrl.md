---
uid: e7350f97-d01b-40a5-94c7-e007ebba0f55
title: "EditRL"
summary: "Adapts a coding policy with complementary static and dynamic rewards on historical proprietary edit tasks."
type: project
created: 2026-12-24
updated: 2026-12-24
depth: full
sources:
  - url: https://arxiv.org/html/2612.39703v1
    retrieved: 2026-12-24
---

# EditRL

## Mechanism

Murali et al. (December 23; §§3–4) restore task-time repository and code-search snapshots from developer sessions. Test synthesis uses accepted reference edits; a distinct verifier checks two assertion failures on the base and two passes after the reference edit, with checks against brittle implementation-specific assertions. Verified tests cover 81% of training tasks compared with at most 18% using existing tests; the remainder use rubric feedback. Static errors introduced by an edit and hidden behavioral checks form a joint reward.

## Results and limitations

On 139 commonly graded held-out tasks, the adapted Muse-small moves from 71.7% to 85.4% joint pass@1 (13.7-point gain, 95% CI 8.0–19.5); mean rollout tokens fall from 32.6k to 23.3k. Table 2 compares earlier checkpoints on a different 121-task intersection: joint gain 12.8 points, static 6.7, dynamic 2.9. Invalid or failed grading infrastructure is excluded rather than treated as a model error. The study uses Hack and Flow, one company, known target files and synthesized-testable evaluation tasks; the transfer results in Table 3 use a different starting checkpoint. No independent reproduction is claimed.

## Engineering implications

[[techniques/verification-and-evidence]] separates observables from success. Type checking sees some paths tests do not execute; behavioral testing catches some type-correct mistakes. Test the oracle with alternate correct edits, and retain infrastructure-denial rates independently.
