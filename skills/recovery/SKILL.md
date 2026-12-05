---
name: recovery
description: Resume incomplete dated briefings and reconcile blocked ingestion PRs.
---

# recovery

Inspect main and open PRs for missing dates and outstanding changes; recover the oldest actionable date first; do not interrupt a verified path to today’s briefing for a date waiting on an external gate. Reuse existing branches/PRs and evidence, with original date/source cutoff and explicit later correction dates. Check review threads, latest-head checks, merge base, and changed files. Resolve substantive source findings; reconcile both sides of conflicts without discarding knowledge. Use publication skill for validation and merge. If a tool fails, retry bounded alternatives or smaller batches; preserve actual completed work via commits/PR metadata, not article commentary. Never treat unavailable source as false or old green check as current validation. Report exact blocker and next resumable action; never create duplicate dated records.

## Scheduled-run handoff

When shell access is available, on a clean checkout of current `main` run
`python scripts/briefing_checkpoint.py --missing-since YYYY-MM-DD --date YYYY-MM-DD`
with the oldest relevant date and the current Detroit date. This lists missing
files only; reconcile each date against open ingestion PRs and verify Pages
separately. With connector-only access, perform the same comparison against
canonical dated paths on `main`. An archive mention or ChatGPT report is not a
checked-in briefing.

For each date advanced, put a **Resume** section in its existing ingestion PR
or open one dated draft PR on `ingest/briefing-YYYY-MM-DD` after there is verified work to preserve. Record the
last evidenced stage, canonical source identities, commit or PR link when
applicable, the next action and any blocker. Verify the branch and PR after
writing. A local checkpoint file is not durable across scheduled runners; do
not treat a new workspace's empty state as an instruction to start over, or a
prior review/check claim as valid at a different head. Never use this checkpoint
or PR prose as merge authorization.

If a date is blocked, report the failed step and continue with an actionable
date or today's source verification. Do not let an older wait for review or
deployment turn the daily run into an inspection-only report. Serialize
publication as required by the publication skill.

Before reporting, read back the remote PR and save the Scheduled run link or ID
when available, date, head, next action and evidence. The next fresh run reads
the same PR and advances its next action without using local state. Do not mark
it ready until the complete supported briefing, archive link and canonical
synthesis are saved and checked. Request exact-head Codex review with
`@codex review` after marking it ready and after substantive head changes.
The scheduled researcher does not call the merge API; after review, the
trusted-main publication workflow independently decides and deploys. Link to
actual PR/check/deploy evidence when reporting the current stage.

For the controlled lane, post `@codex review` and
`<!-- ai-frontier-briefing-ready:v1 date=YYYY-MM-DD head=FULL_HEAD_SHA -->`
on separate lines of a new owner-authenticated PR comment after the exact
head is ready. Never add this marker until the completed content is saved.
Re-submit in a new comment after head changes; keep old evidence intact.
