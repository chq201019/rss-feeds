# rss-feeds

Static, periodically refreshed copies of the Chinese-language RSSHub routes used by
Miniflux (originally served by a local `rsshub` container). GitHub Actions runs
RSSHub (`diygod/rsshub:latest`) on the runner, fetches every route, validates the
XML, and commits only good results.

- Public static feed URL pattern:
  `https://raw.githubusercontent.com/chq201019/rss-feeds/main/feeds/<slug>.xml`
- Route → slug → file mapping: [`mapping.json`](mapping.json) (57 routes)
- Last committed status: [`status.json`](status.json) / [`SUMMARY.md`](SUMMARY.md)

## How it works

Workflow: [`.github/workflows/fetch.yml`](.github/workflows/fetch.yml)

- Triggers: `schedule` every 30 minutes (`*/30 * * * *`, GitHub may delay scheduled
  runs) and `workflow_dispatch` (optional `only` = comma-separated slugs, `timeout`).
- Runner starts `diygod/rsshub:latest` on `127.0.0.1:1200`.
- `scripts/fetch_feeds.py` reads `mapping.json` and fetches routes in batches
  (4 workers, batch size 10, per-route timeout 90s by default).
- A route's `feeds/<slug>.xml` is replaced **only** when the response is HTTP 200,
  the body parses as XML, and it contains at least one `<item>` / `<entry>`.
  On failure the previous file is kept untouched.
- `status.json` / `SUMMARY.md` record every route's status, HTTP code, item count,
  duration, last success and error. They are updated when a feed file changes or a
  route's `(ok, http_status, items)` state changes. Every run also uploads an
  artifact `run-report.json` (14 days retention) with the full volatile report.
- The workflow commits/pushes only when `feeds/`, `status.json` or `SUMMARY.md`
  actually changed (`git diff --cached --quiet`), using `permissions: contents: write`.

## Scripts

```bash
# Rebuild mapping.json from the local Miniflux instance (credentials stay local)
python3 scripts/build_mapping.py --miniflux-url http://127.0.0.1:8787 \
  --credentials /opt/miniflux/credentials.txt --out mapping.json

# Fetch feeds (locally or on a runner)
python3 scripts/fetch_feeds.py --mapping mapping.json --out-dir . \
  --base-url http://127.0.0.1:1200 --workers 4 --batch-size 10 --timeout 90
```

## Notes / limitations

- Mixture of upstream websites changes over time; routes that fail on a runner keep
  their last good static file and are listed as failed in `status.json`.
- No cookies, tokens or secrets are stored in this repository.
- If a route needs a cookie in the future, configure it as a GitHub Actions secret
  and pass it to the container via environment variables — never commit it.
