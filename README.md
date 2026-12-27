# rss-feeds

Static, periodically refreshed copies of the RSSHub routes used by Miniflux.
GitHub Actions runs a digest-pinned RSSHub container (`diygod/rsshub`), fetches
every route in `mapping.json`, sanitizes and validates the XML, and commits only
good results.

- Public static feed URL pattern:
  `https://raw.githubusercontent.com/chq201019/rss-feeds/main/feeds/<slug>.xml`
- Route → slug → file mapping: [`mapping.json`](mapping.json) (**54 routes**)
- Freshness thresholds: [`freshness.json`](freshness.json) (default 30 days; `overrides` slug → days, `0` disables age check)
- Last committed status: [`status.json`](status.json) / [`SUMMARY.md`](SUMMARY.md)

## Former routes replaced by direct feeds

Three routes failed with HTTP 503 on GitHub runners and were switched in Miniflux
to direct, fresher feeds (2026-12-27 review fix):

| Former RSSHub route | Miniflux feed | Direct URL |
|---|---|---|
| `/deeplearning/the-batch` | The Batch \| DeepLearning.AI (科技·海外) | `https://charonhub.deeplearning.ai/tag/the-batch/rss/` |
| `/freebuf/articles/web` | FreeBuf 网络安全 (科技·中文) | `https://www.freebuf.com/feed` |
| `/pconline/focus` | 软餐 (科技·中文) | `https://www.ruancan.com/feed` |

Their static files were removed from this repo; Miniflux fetches those three
directly. The remaining 54 feeds are generated here.

## How it works

Workflow: [`.github/workflows/fetch.yml`](.github/workflows/fetch.yml)

- Triggers: `schedule` every 30 minutes (`*/30 * * * *`, GitHub may delay runs)
  and `workflow_dispatch` (optional `only` = comma-separated slugs, `timeout`).
  No `push`/`pull_request`/fork triggers.
- Permissions: top-level and `fetch` job have `contents: read`; only the `commit`
  job has `contents: write`. Concurrency group serializes runs.
- Runner tooling is pinned: `actions/checkout` v4.4.0, `actions/upload-artifact`
  v4.6.2, `actions/download-artifact` v4.3.0 (commit SHAs), and RSSHub image
  `diygod/rsshub@sha256:54dc35b1c7f9cf08ad4089bb1a78daf8fea2e15e194b356daec2850ef2f625a9`
  (same digest as the local rollback image).
- `scripts/fetch_feeds.py` reads `mapping.json` and `freshness.json`, fetches in
  batches (4 workers, batch size 10, per-route timeout 90s by default).
- A route's `feeds/<slug>.xml` is replaced **only** when the response is HTTP 200,
  the body parses as XML, and it contains at least one `<item>` / `<entry>`.
  On failure the previous file is kept untouched and the route is marked
  **FROZEN** (not counted as a normal success).
- Internal endpoints (`127.0.0.1:1200`, `rsshub:1200`, `localhost:1200`) are
  removed before saving: `atom:link rel="self"` points to the public raw URL and
  any other internal URL is replaced/removed. The output must parse and contain
  no internal endpoint or the route fails validation.
- **Freshness alerts**: a route whose latest entry is older than its threshold is
  marked `stale`; a failed route with a retained file is marked `frozen`.
  `status.json`, `SUMMARY.md`, the Actions job summary and `::warning::`
  annotations all list frozen/stale slugs. `status.json` / `SUMMARY.md` are
  committed when feed files or route state (ok/status/items/latest/frozen/stale)
  change; every run writes `run-report.json` into the uploaded `feed-bundle`
  artifact (14 days retention).
- The `commit` job downloads the bundle and commits/pushes only when
  `feeds/`, `status.json` or `SUMMARY.md` actually changed
  (`git diff --cached --quiet`).

## Scripts

```bash
# Fetch feeds (locally or on a runner with RSSHub at --base-url)
python3 scripts/fetch_feeds.py --mapping mapping.json --out-dir . \
  --freshness-config freshness.json --base-url http://127.0.0.1:1200 \
  --workers 4 --batch-size 10 --timeout 90

# Remove internal endpoints from existing feed files only
python3 scripts/fetch_feeds.py --sanitize-only

# Initial mapping extraction (historical; mapping.json is now maintained in repo)
python3 scripts/build_mapping.py --url-map <saved url_map.before.json> --out mapping.json
```

## Notes / limitations

- `meta-ai-blog` is currently flagged **STALE** by the freshness check (latest
  entry 2026-07-27, older than 30 days); its official RSS endpoint rejects this
  server (HTTP 400), so it was left unchanged and is tracked by the alert.
- `paulgraham-articles` has no item dates; age check is disabled in
  `freshness.json` (`0`), but fetch failures still trigger FROZEN.
- No cookies, tokens or secrets are stored in this repository. If a route ever
  needs a cookie, configure it as a GitHub Actions secret and pass it to the
  container via environment variables — never commit it.
