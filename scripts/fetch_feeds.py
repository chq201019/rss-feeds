#!/usr/bin/env python3
"""Fetch every RSSHub route in mapping.json and save validated XML as static feeds.

Rules:
  * A feed file is replaced only when the response is HTTP 200, the body parses
    as XML and contains at least one <item> or <entry>.
  * On any failure the previous file (seed or last good run) is kept untouched.
  * status.json / SUMMARY.md in the repo are updated only when something
    meaningful changed (a feed file changed, or a route's ok/status/items
    changed). Every run's full volatile report is written to run-report.json,
    which the workflow uploads as an artifact.
"""
import argparse
import concurrent.futures as cf
import datetime as dt
import hashlib
import json
import os
import sys
import time
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime

USER_AGENT = "rss-feeds-static-bot/1.0 (+https://github.com/chq201019/rss-feeds)"


def utcnow():
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def localname(tag):
    return tag.rsplit("}", 1)[-1].lower() if isinstance(tag, str) else ""


def parse_feed(body):
    """Return (ok, items, latest_date, error)."""
    try:
        root = ET.fromstring(body)
    except Exception as exc:
        snippet = body[:200].decode("utf-8", "replace").replace("\n", " ")
        return False, 0, "", "XML parse error: %s | head=%r" % (exc, snippet)
    items = [el for el in root.iter() if localname(el.tag) in ("item", "entry")]
    if not items:
        return False, 0, "", "XML parsed but contains 0 item/entry (root=%s)" % localname(root.tag)
    dates = []
    for it in items:
        for child in it:
            if localname(child.tag) in ("pubdate", "published", "updated", "date"):
                txt = (child.text or "").strip()
                if not txt:
                    continue
                parsed = None
                try:
                    parsed = parsedate_to_datetime(txt)
                except Exception:
                    try:
                        parsed = dt.datetime.fromisoformat(txt.replace("Z", "+00:00"))
                    except Exception:
                        parsed = None
                if parsed is not None:
                    if parsed.tzinfo is None:
                        parsed = parsed.replace(tzinfo=dt.timezone.utc)
                    dates.append(parsed.astimezone(dt.timezone.utc))
                break
    latest = max(dates).strftime("%Y-%m-%dT%H:%M:%SZ") if dates else ""
    return True, len(items), latest, ""


def fetch_one(item, base_url, timeout):
    url = base_url.rstrip("/") + item["path"]
    start = time.monotonic()
    res = {
        "slug": item["slug"],
        "path": item["path"],
        "url": url,
        "file": item["file"],
        "status": "error",
        "http_status": None,
        "items": 0,
        "latest_entry": "",
        "duration_s": 0.0,
        "error": "",
        "body": None,
        "ok": False,
    }
    req = urllib.request.Request(url, headers={
        "User-Agent": USER_AGENT,
        "Accept": "application/rss+xml, application/atom+xml, application/xml, text/xml, */*",
    })
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            res["http_status"] = resp.status
            try:
                res["final_url"] = resp.geturl()
            except Exception:
                pass
            body = resp.read()
    except urllib.error.HTTPError as exc:
        res["http_status"] = exc.code
        res["error"] = "HTTP %s" % exc.code
        res["duration_s"] = round(time.monotonic() - start, 2)
        return res
    except Exception as exc:
        res["error"] = "%s: %s" % (type(exc).__name__, exc)
        res["duration_s"] = round(time.monotonic() - start, 2)
        return res
    res["duration_s"] = round(time.monotonic() - start, 2)
    if res["http_status"] != 200:
        res["error"] = "HTTP %s" % res["http_status"]
        return res
    ok, items, latest, err = parse_feed(body)
    if not ok:
        res["error"] = err
        return res
    res.update({"ok": True, "status": "ok", "items": items, "latest_entry": latest, "body": body, "error": ""})
    return res


def atomic_write(path, data):
    tmp = path + ".tmp"
    with open(tmp, "wb" if isinstance(data, bytes) else "w", **({} if isinstance(data, bytes) else {"encoding": "utf-8"})) as fh:
        fh.write(data)
    os.replace(tmp, path)


def state_tuple(entry):
    if not entry:
        return None
    return (bool(entry.get("ok")), entry.get("http_status"), entry.get("items"))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mapping", default="mapping.json")
    ap.add_argument("--out-dir", default=".")
    ap.add_argument("--base-url", default="http://127.0.0.1:1200")
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--batch-size", type=int, default=10)
    ap.add_argument("--timeout", type=float, default=90)
    ap.add_argument("--only", default="", help="comma separated slugs (debugging)")
    ap.add_argument("--run-url", default="")
    ap.add_argument("--keep-previous-on-any-failure", action="store_true",
                    help="(default behaviour) reserved for clarity")
    args = ap.parse_args()

    out_dir = os.path.abspath(args.out_dir)
    mapping = json.load(open(os.path.join(out_dir, args.mapping), encoding="utf-8"))
    items = mapping["feeds"]
    if args.only:
        wanted = {s.strip() for s in args.only.split(",") if s.strip()}
        items = [x for x in items if x["slug"] in wanted]
    feeds_dir = os.path.join(out_dir, "feeds")
    os.makedirs(feeds_dir, exist_ok=True)

    old_status_path = os.path.join(out_dir, "status.json")
    old_status = {}
    if os.path.exists(old_status_path):
        try:
            old = json.load(open(old_status_path, encoding="utf-8"))
            old_status = {r["slug"]: r for r in old.get("routes", [])}
        except Exception:
            old_status = {}

    results = []
    batches = [items[i:i + args.batch_size] for i in range(0, len(items), args.batch_size)]
    for bi, batch in enumerate(batches, 1):
        print("batch %d/%d: %d routes" % (bi, len(batches), len(batch)), flush=True)
        with cf.ThreadPoolExecutor(max_workers=args.workers) as pool:
            futs = [pool.submit(fetch_one, it, args.base_url, args.timeout) for it in batch]
            for fut in cf.as_completed(futs):
                results.append(fut.result())
    order = {x["slug"]: i for i, x in enumerate(mapping["feeds"])}
    results.sort(key=lambda r: order.get(r["slug"], 9999))

    now = utcnow()
    meaningful = args.only != "" or set(old_status) != {x["slug"] for x in mapping["feeds"]}
    run_routes = []
    for r in results:
        item = next(x for x in mapping["feeds"] if x["slug"] == r["slug"])
        target = os.path.join(out_dir, item["file"])
        existed = os.path.exists(target)
        prev_bytes = open(target, "rb").read() if existed else None
        new_entry = {
            "slug": r["slug"],
            "path": r["path"],
            "file": item["file"],
            "title": item.get("title", ""),
            "category": item.get("category", ""),
            "ok": r["ok"],
            "status": r["status"],
            "http_status": r["http_status"],
            "items": r["items"],
            "latest_entry": r["latest_entry"],
            "duration_s": r["duration_s"],
            "error": r["error"][:300],
            "kept_previous": False,
            "file_updated": False,
            "last_attempt_at": now,
            "last_success_at": (old_status.get(r["slug"]) or {}).get("last_success_at", ""),
        }
        if r["ok"]:
            body = r["body"]
            if prev_bytes != body:
                atomic_write(target, body)
                new_entry["file_updated"] = True
                meaningful = True
            new_entry["last_success_at"] = now
            new_entry["size_bytes"] = len(body)
            new_entry["sha256"] = hashlib.sha256(body).hexdigest()[:16]
        else:
            new_entry["kept_previous"] = existed
            new_entry["size_bytes"] = len(prev_bytes) if prev_bytes is not None else 0
            new_entry["sha256"] = hashlib.sha256(prev_bytes).hexdigest()[:16] if prev_bytes is not None else ""
            print("FAIL %-40s %s | kept_previous=%s | %.1fs" % (r["slug"], r["error"][:120], existed, r["duration_s"]), flush=True)
        # old last_success_at must not be overwritten before comparison; state comparison
        if state_tuple(new_entry) != state_tuple(old_status.get(r["slug"])):
            meaningful = True
        run_routes.append(new_entry)

    # Successful/failed summary for every run (artifact).
    ok_n = sum(1 for r in run_routes if r["ok"])
    fail_n = len(run_routes) - ok_n
    run_report = {
        "generated_at": now,
        "run_url": args.run_url,
        "total": len(run_routes),
        "ok": ok_n,
        "failed": fail_n,
        "meaningful_change": meaningful,
        "routes": run_routes,
    }
    atomic_write(os.path.join(out_dir, "run-report.json"), json.dumps(run_report, ensure_ascii=False, indent=2) + "\n")

    if meaningful:
        routes = run_routes
        if args.only:
            # merge partial run into existing status
            by_slug = dict(old_status)
            for r in run_routes:
                by_slug[r["slug"]] = r
            routes = [by_slug[x["slug"]] for x in mapping["feeds"] if x["slug"] in by_slug]
        status = {
            "generated_at": now,
            "run_url": args.run_url or (old_status and ""),
            "source_base_url": args.base_url,
            "mapping_count": len(mapping["feeds"]),
            "ok": sum(1 for r in routes if r["ok"]),
            "failed": sum(1 for r in routes if not r["ok"]),
            "routes": routes,
        }
        atomic_write(old_status_path, json.dumps(status, ensure_ascii=False, indent=2) + "\n")

        md = []
        md.append("# RSSHub static feeds status")
        md.append("")
        md.append("- Generated at: `%s`" % now)
        if status.get("run_url"):
            md.append("- Workflow run: %s" % status["run_url"])
        md.append("- Routes: **%d** total, **%d** ok, **%d** failed" % (len(routes), status["ok"], status["failed"]))
        md.append("- Note: a failed route keeps the last good XML file; `kept_previous` shows whether a previous file exists.")
        md.append("")
        md.append("| Slug | File | OK | HTTP | Items | Latest entry | Duration | Last success | Error |")
        md.append("|---|---|---|---|---|---|---|---|---|")
        for r in routes:
            md.append("| `%s` | `%s` | %s | %s | %d | %s | %.1fs | %s | %s |" % (
                r["slug"], r["file"], "yes" if r["ok"] else "NO",
                r["http_status"] if r["http_status"] is not None else "-",
                r["items"],
                (r.get("latest_entry") or "-")[:20],
                r.get("duration_s") or 0.0,
                r.get("last_success_at") or "-",
                (r.get("error") or "").replace("|", "\\|")[:120] or "-",
            ))
        md.append("")
        atomic_write(os.path.join(out_dir, "SUMMARY.md"), "\n".join(md))

    print("done: %d ok, %d failed, meaningful_change=%s" % (ok_n, fail_n, meaningful), flush=True)
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as fh:
            fh.write(open(os.path.join(out_dir, "run-report.json"), encoding="utf-8").read()[:60000])
    return 0


if __name__ == "__main__":
    sys.exit(main())
