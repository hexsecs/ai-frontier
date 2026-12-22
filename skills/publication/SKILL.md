---
name: publication
description: Publish reviewable ingestion PRs with current-base reconciliation and required validation.
---

# publication

Inspect current main and open PR queue. Avoid concurrent competing synthesis changes; serialize publication or use explicitly dependent drafts. Verify merge base before writes; if diverged, perform three-way reconciliation preserving both sides, using a merge commit without force push where supported. Use atomic commits and guarded ref updates; inspect resulting diff. Run check_frontmatter.py, check_article_prose.py, check_briefing_mining.py, check_links.py, openshelf lint ., renderer/chart/navigation tests and site build/rendered links; use editorial_report.py as advisory. Never claim local checks were executed if unavailable. Record per-finding evidence and validation in PR, address review findings, verify latest head checks, do not enable native auto-merge; allow the trusted-main controller to merge eligible scheduled briefing PRs only when the repository switch is not paused. All other PRs require fresh owner authorization. Verify actual merge and Pages deployment; distinguish pending from complete. If unstable or checks missing, inspect triggers and report exact state, invoke recovery next run.

Require a trusted current-head Codex review receipt and zero unresolved review threads before merging. Request explicit review using @codex review. A thumbs-up alone is insufficient. If main advances, synchronize and re-review.

The controlled lane only accepts a ready, owner-authored PR from the same repository on
`ingest/briefing-YYYY-MM-DD`. It must add the new canonical dated file and exactly one
archive entry, with any other changes limited to supported wiki Markdown. Infrastructure,
backfills of existing records, non-Markdown assets, renames and deletions are excluded.
Use the manual path for changes outside that contract. Checkpoint claims, labels and
branch names alone do not authorize publication.

GitHub Actions runs the controller from trusted current main, with no PR checkout.
It checks the current PR and required checks, trusted Codex receipt and review
threads twice, then writes only through GitHub's expected-head squash API.
The controller also requires the owner’s unedited exact-head submission comment.
Native strict, source-bound checks, stale approval dismissal and conversation
resolution remain required. Keep native auto-merge off. GitHub has no atomic
Codex-receipt condition in the merge request: the controller re-reads it
immediately before merging; GitHub enforces the native conditions at write time.
Do not treat the command output as a reusable authorization or attempt a
connector merge if the controller denies it.

The reviewed workflow default enables the guarded lane. Set the repository
Actions variable `BRIEFING_CONTROLLED_MERGE` to `false` to pause it and keep
observation running. Remove that override to resume. An unrecognized
nonempty value also forces observation. Changes to the audited Protected
Main ruleset revision stop publication until its bypass list and effective
rules are verified again. Keep native GitHub auto-merge off.
The owner or scheduled producer using the owner connection can also post
`/check-briefing-publication` on an open briefing PR to request a fresh
check if the GitHub schedule is delayed. This only wakes that PR, never
authorizes it, and runs the same trusted main code with the same requirements.
The advisory `python -m scripts.premerge_authorize PR EXPECTED_FULL_HEAD_SHA`
remains available for manual authorization.

On merge, the controller invokes the Pages workflow, which builds current main
only if it contains the reported merge SHA. Under the deploy lock the verification step compares
the public data.json SHA-256 with the exact build output, checks the latest
and requested dated briefing and archive links, then uploads a version 2
deployment receipt with the actual deployed commit and payload digest. Push
and manual deployments also verify and emit receipts for their latest
briefing. If deployment or verification fails after merge, do not recreate
the PR; retry the deploy, or dispatch Publish AI Frontier on main. Then
check the live dated article, archive link, and receipt; a manual dispatch
verifies the latest briefing, so independently check an older requested
date if necessary.

For the controlled lane, post `@codex review` and
`<!-- ai-frontier-briefing-ready:v1 date=YYYY-MM-DD head=FULL_HEAD_SHA -->`
on separate lines of a new owner-authenticated PR comment after the exact
head is ready. Never add this marker until the completed content is saved.
Re-submit in a new comment after head changes; keep old evidence intact.
