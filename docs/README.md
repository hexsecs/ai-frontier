# AI Frontier website

A responsive, searchable, static GitHub Pages frontend for the OpenShelf knowledge base.

## Build locally

```bash
python -m pip install 'Markdown>=3.6,<4' 'PyYAML>=6,<7' 'bleach>=6,<7'
python scripts/build_site.py
python -m http.server 8000 --directory docs
```

Visit http://localhost:8000. The build generates `docs/data.json` from the Markdown files under `wiki/`. Search, filtering, graph navigation, article reading, and theme switching work entirely in the browser without a backend.

## Deploy

GitHub Actions workflow `.github/workflows/pages.yml` builds and deploys the `docs/` directory on every change to the wiki or site. In GitHub repository **Settings → Pages**, select **GitHub Actions** as the source if it is not already configured. The site URL is expected to be `https://hexsecs.github.io/ai-frontier/` after a successful deployment.

Every successful push, manual dispatch or controlled briefing publication
verifies the public `data.json` against the SHA-256 of its exact build output
before uploading `deployment-receipt-YYYY-MM-DD` to that Actions run.
The version 2 receipt records the actual checked-out/deployed commit (which
can differ from the triggering commit), the controlled merge commit when
applicable, the expected and observed SHA-256 digests, payload byte length,
verification timestamp, latest briefing ID, and the verified briefing date.
Push and manual runs select the latest briefing; controlled runs also verify
the explicitly requested dated briefing and its archive link. Verification
and receipt upload share the deploy concurrency lock. A stale or altered
payload fails verification and produces no receipt. A receipt is a record of
observed parity at verification time, not a signature or a guarantee that
the site has not changed since then.

To audit a receipt later, retrieve the Actions artifact and independently
hash the live payload with a cache-busting request:

```sh
curl --fail --silent --show-error -H 'Cache-Control: no-cache' \
  "https://hexsecs.github.io/ai-frontier/data.json?verify=$(date +%s)" \
  -o /tmp/ai-frontier-data.json
sha256sum /tmp/ai-frontier-data.json
```

Compare against `payload_sha256` in the receipt. A newer deployment may
legitimately differ; use the receipt from the relevant run.

## Notes

The home page begins with five question-led reading paths from `wiki/topics/`. These use the existing OpenShelf `index` type. Categories use each record's declared type, so a benchmark can retain its canonical `projects/...` path.

The builder derives `outgoing` and `backlinks` from rendered internal article links and exposes validated `related:` navigation. Backlinks preserve reference direction; they do not infer reciprocal scientific relationships. The graph draws a bounded set of these explicit article links, with no invented fallback edges. Unlabelled wiki links use the target page title when available. Generated `docs/data.json` is not committed.

Run `python scripts/editorial_report.py --json` for advisory suggestions about reading-path membership, unlinked canonical mentions and shared sources. Shared citations do not establish duplicate entities. CI publishes the report as an artifact; suggestions do not fail validation or impose link quotas. `scripts/check_links.py` separately enforces valid internal targets, resolvable related navigation and root reachability.

## Daily briefing coverage

Run `python scripts/check_briefing_coverage.py` to list missing dated pages and
archive links through yesterday in Detroit. Use `--start` and `--end` for a
specific span. Findings are advisory in validation: an older gap must not
block a new briefing. This checks source files, not deployments; for a
published edition use `python -m scripts.verify_briefing_deployment YYYY-MM-DD`.

The homepage selects the newest dated entry that also has a rendered
briefing. The archive is the source of truth; dates do not need to be
duplicated in the root knowledge index.
