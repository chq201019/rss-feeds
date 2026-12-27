#!/usr/bin/env python3
"""Fetch every RSSHub route in mapping.json and save validated, sanitized XML.

Rules:
  * A feed file is replaced only when the response is HTTP 200, the body parses
    as XML and contains at least one <item> or <entry>.
  * On any failure the previous file (seed or last good run) is kept untouched
    and the route is marked frozen; it is never reported as a normal success.
  * Internal endpoints (127.0.0.1:1200 / rsshub:1200 / localhost:1200) are
    rewritten before validation/saving: atom:link rel="self" points at the
    public GitHub raw URL and any other internal URL is removed/replaced.
  * Freshness alerts: a route is stale when its latest entry date is older than
    `freshness.json` default_days (overrides via slug, 0 disables age check),
    or when it is frozen because fetching failed while a previous file exists.
  * status.json / SUMMARY.md in the repo are updated when a feed file changed or
    a route's (ok, http_status, items, latest_entry, frozen, stale) state changed.
    Every run writes run-report.json (uploaded as an Actions artifact) and a
    Markdown job summary with the frozen/stale lists.
"""
import argparse
import concurrent.futures as cf
import datetime as dt
import hashlib
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime

USER_AGENT = "rss-feeds-static-bot/1.0 (+https://github.com/chq201019/rss-feeds)"
PUBLIC_BASE = "https://raw.githubusercontent.com/chq201019/rss-feeds/main"
INTERNAL_PATTERN = r"https?://(?:127\.0\.0\.1|rsshub|localhost):1200"
INTERNAL_RE_B = re.compile(INTERNAL_PATTERN.encode())
INTERNAL_RE_S = re.compile(INTERNAL_PATTERN)

for _prefix, _uri in [
    ("atom", "http://www.w3.org/2005/Atom"),
    ("content", "http://purl.org/rss/1.0/modules/content/"),
    ("dc", "http://purl.org/dc/elements/1.1/"),
    ("media", "http://search.yahoo.com/mrss/"),
    ("itunes", "http://www.itunes.com/dtds/podcast-1.0.dtd"),
]:
    try:
        ET.register_namespace(_prefix, _uri)
    except Exception:
        pass


def utcnow():
    return dt.datetime.now(dt.timezone.utc)


def fmt_ts(value):
    return value.strftime("%Y-%m-%dT%H:%M:%SZ")


def localname(tag):
    return tag.rsplit("}", 1)[-1].lower() if isinstance(tag, str) else ""


def parse_date(txt):
    txt = (txt or "").strip()
    if not txt:
        return None
    try:
        parsed = parsedate_to_datetime(txt)
    except Exception:
        try:
            parsed = dt.datetime.fromisoformat(txt.replace("Z", "+00:00"))
        except Exception:
            return None
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=dt.timezone.utc)
    return parsed.astimezone(dt.timezone.utc)


def parse_feed(body):
    """Return (ok, items, latest_entry, error)."""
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
                parsed = parse_date(child.text)
                if parsed is not None:
                    dates.append(parsed)
                break
    latest = max(dates).strftime("%Y-%m-%dT%H:%M:%SZ") if dates else ""
    return True, len(items), latest, ""


def sanitize_feed(body, slug):
    """Remove/rewrite internal RSSHub endpoints while keeping valid XML."""
    if not INTERNAL_RE_B.search(body):
        return body
    try:
        root = ET.fromstring(body)
    except Exception as exc:
        raise ValueError("sanitize XML parse error: %s" % exc)
    public_url = "%s/feeds/%s.xml" % (PUBLIC_BASE, slug)
    for el in root.iter():
        for attr, value in list(el.attrib.items()):
            if value and INTERNAL_RE_S.search(value):
                if localname(el.tag) == "link" and attr == "href":
                    # atom:link rel="self" (or any internal link) -> public raw URL
                    el.attrib[attr] = public_url
                else:
                    del el.attrib[attr]
        if el.text and INTERNAL_RE_S.search(el.text):
            el.text = INTERNAL_RE_S.sub(public_url, el.text)
        if el.tail and INTERNAL_RE_S.search(el.tail):
            el.tail = INTERNAL_RE_S.sub(public_url, el.tail)
    out = b'<?xml version="1.0" encoding="UTF-8"?>\n' + ET.tostring(root, encoding="utf-8") + b"\n"
    if INTERNAL_RE_B.search(out):
        raise ValueError("internal endpoint still present after sanitize")
    try:
        ET.fromstring(out)
    except Exception as exc:
        raise ValueError("sanitized XML is not parseable: %s" % exc)
    return out


def freshness_limit(slug, config):
    overrides = config.get("overrides") or {}
    if slug in overrides:
        return overrides[slug]
    return config.get("default_days", 30)


def evaluate_freshness(latest_entry, limit, now):
    """Return (age_days, stale_by_age, reason). limit 0/None disables age check."""
    if not limit:
        return None, False, ""
    if not latest_entry:
        return None, True, "no latest entry date"
    parsed = parse_date(latest_entry)
    if parsed is None:
        return None, True, "unparseable latest entry date %r" % latest_entry
    age = round((now - parsed).total_seconds() / 86400.0, 1)
    if age > limit:
        return age, True, "latest entry is %.1f days old (> %s days)" % (age, limit)
    return age, False, ""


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
    try:
        body = sanitize_feed(body, item["slug"])
    except Exception as exc:
        res["error"] = "sanitize error: %s" % exc
        return res
    ok, items, latest, err = parse_feed(body)
    if not ok:
        res["error"] = err
        return res
    res.update({"ok": True, "status": "ok", "items": items, "latest_entry": latest, "body": body, "error": ""})
    return res


def atomic_write(path, data):
    tmp = path + ".tmp"
    if isinstance(data, bytes):
        with open(tmp, "wb") as fh:
            fh.write(data)
    else:
        with open(tmp, "w", encoding="utf-8") as fh:
            fh.write(data)
    os.replace(tmp, path)


def state_tuple(entry):
    if not entry:
        return None
    return (
        bool(entry.get("ok")),
        entry.get("http_status"),
        entry.get("items"),
        entry.get("latest_entry") or "",
        bool(entry.get("frozen")),
        bool(entry.get("stale")),
    )


def render_summary(report):
    routes = report.get("routes", [])
    frozen = [r for r in routes if r.get("frozen")]
    stale_age = [r for r in routes if r.get("stale") and not r.get("frozen")]
    md = []
    md.append("# RSSHub static feeds status")
    md.append("")
    md.append("- Generated at: `%s`" % report.get("generated_at", ""))
    if report.get("run_url"):
        md.append("- Workflow run: %s" % report["run_url"])
    md.append("- Routes: **%d** total, **%d** ok, **%d** failed, **%d** frozen, **%d** stale-by-age (threshold default %s days; see freshness.json)" % (
        len(routes), report.get("ok", 0), report.get("failed", 0), len(frozen), len(stale_age), report.get("freshness_default_days", 30)))
    md.append("- A failed route keeps the last good XML file; that file is **frozen**, never counted as a normal success.")
    md.append("")
    if frozen or stale_age:
        md.append("## ⚠️ Alerts (frozen / stale)")
        md.append("")
        if frozen:
            md.append("- **FROZEN (fetch failed, retained previous file):** " + ", ".join("`%s`" % r["slug"] for r in frozen))
        if stale_age:
            md.append("- **STALE (latest entry older than threshold):** " + ", ".join("`%s`" % r["slug"] for r in stale_age))
        md.append("")
        md.append("| Type | Slug | File | Latest entry | Age (days) | Limit | Detail |")
        md.append("|---|---|---|---|---|---|---|")
        for r in frozen + stale_age:
            detail = "; ".join(x for x in [
                ("fetch failed: %s" % r.get("error", "")[:100]) if r.get("frozen") else "",
                r.get("stale_reason") or "",
            ] if x)
            md.append("| %s | `%s` | `%s` | %s | %s | %s | %s |" % (
                "FROZEN" if r.get("frozen") else "STALE",
                r["slug"], r["file"], r.get("latest_entry") or "-",
                "-" if r.get("age_days") is None else r.get("age_days"),
                r.get("freshness_days") or "disabled",
                detail.replace("|", "\\|")[:220],
            ))
        md.append("")
    else:
        md.append("**Alerts:** none — no frozen or stale routes.")
        md.append("")
    md.append("## All routes")
    md.append("")
    md.append("| Slug | File | OK | HTTP | Items | Latest entry | Age (d) | Frozen | Stale | Duration | Last success | Error |")
    md.append("|---|---|---|---|---|---|---|---|---|---|---|---|")
    for r in routes:
        md.append("| `%s` | `%s` | %s | %s | %d | %s | %s | %s | %s | %.1fs | %s | %s |" % (
            r["slug"], r["file"], "yes" if r["ok"] else "NO",
            r["http_status"] if r["http_status"] is not None else "-",
            r["items"], (r.get("latest_entry") or "-"),
            "-" if r.get("age_days") is None else r.get("age_days"),
            "YES" if r.get("frozen") else "no",
            "YES" if r.get("stale") else "no",
            r.get("duration_s") or 0.0,
            r.get("last_success_at") or "-",
            (r.get("error") or "").replace("|", "\\|")[:120] or "-",
        ))
    md.append("")
    return "\n".join(md)


def cmd_sanitize_only(mapping, out_dir):
    changed = 0
    missing = []
    bad = []
    for item in mapping["feeds"]:
        target = os.path.join(out_dir, item["file"])
        if not os.path.exists(target):
            missing.append(item["slug"])
            continue
        raw = open(target, "rb").read()
        try:
            clean = sanitize_feed(raw, item["slug"])
        except Exception as exc:
            bad.append((item["slug"], str(exc)))
            continue
        ok, items, latest, err = parse_feed(clean)
        if not ok:
            bad.append((item["slug"], err))
            continue
        if clean != raw:
            atomic_write(target, clean)
            changed += 1
    print("sanitize-only: changed=%d unchanged=%d missing=%d bad=%d" % (changed, len(mapping["feeds"]) - changed - len(missing) - len(bad), len(missing), len(bad)))
    for slug, err in bad:
        print("BAD", slug, err)
    return 0 if not bad and not missing else 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mapping", default="mapping.json")
    ap.add_argument("--out-dir", default=".")
    ap.add_argument("--freshness-config", default="freshness.json")
    ap.add_argument("--base-url", default="http://127.0.0.1:1200")
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--batch-size", type=int, default=10)
    ap.add_argument("--timeout", type=float, default=90)
    ap.add_argument("--only", default="", help="comma separated slugs (debugging)")
    ap.add_argument("--run-url", default="")
    ap.add_argument("--sanitize-only", action="store_true", help="rewrite existing feed files to remove internal endpoints and exit")
    args = ap.parse_args()

    out_dir = os.path.abspath(args.out_dir)
    mapping = json.load(open(os.path.join(out_dir, args.mapping), encoding="utf-8"))
    if args.sanitize_only:
        return cmd_sanitize_only(mapping, out_dir)

    fresh_cfg_path = os.path.join(out_dir, args.freshness_config)
    if os.path.exists(fresh_cfg_path):
        fresh_cfg = json.load(open(fresh_cfg_path, encoding="utf-8"))
    else:
        fresh_cfg = {"default_days": 30, "overrides": {}}
    default_days = fresh_cfg.get("default_days", 30)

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

    now_dt = utcnow()
    now = fmt_ts(now_dt)
    meaningful = args.only != "" or set(old_status) != {x["slug"] for x in mapping["feeds"]}
    by_slug = {x["slug"]: x for x in mapping["feeds"]}
    run_routes = []
    for r in results:
        item = by_slug[r["slug"]]
        target = os.path.join(out_dir, item["file"])
        existed = os.path.exists(target)
        prev_bytes = open(target, "rb").read() if existed else None
        limit = freshness_limit(r["slug"], fresh_cfg)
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
            "frozen": False,
            "freshness_days": limit,
            "age_days": None,
            "stale": False,
            "stale_reason": "",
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
            latest = r["latest_entry"]
            items_count = r["items"]
        else:
            new_entry["kept_previous"] = existed
            new_entry["frozen"] = bool(existed)
            if existed:
                # Report the retained file's real metadata instead of pretending 0 items.
                try:
                    clean_prev = sanitize_feed(prev_bytes, r["slug"])
                except Exception:
                    clean_prev = prev_bytes
                if clean_prev != prev_bytes:
                    atomic_write(target, clean_prev)
                    prev_bytes = clean_prev
                    new_entry["file_updated"] = True
                    meaningful = True
                pok, pitems, plate, _perr = parse_feed(prev_bytes)
                items_count = pitems if pok else 0
                latest = plate if pok else ""
            else:
                items_count = 0
                latest = ""
            new_entry["items"] = items_count
            new_entry["latest_entry"] = latest
            new_entry["size_bytes"] = len(prev_bytes) if prev_bytes is not None else 0
            new_entry["sha256"] = hashlib.sha256(prev_bytes).hexdigest()[:16] if prev_bytes is not None else ""
            print("FAIL %-40s %s | kept_previous=%s | %.1fs" % (r["slug"], r["error"][:120], existed, r["duration_s"]), flush=True)
        age, stale_age, reason = evaluate_freshness(latest, limit, now_dt)
        new_entry["age_days"] = age
        reasons = []
        if new_entry["frozen"]:
            reasons.append("frozen: fetch failed (%s), previous file retained" % r["error"][:120])
        if stale_age:
            reasons.append(reason)
        new_entry["stale"] = bool(reasons)
        new_entry["stale_reason"] = "; ".join(reasons)
        if state_tuple(new_entry) != state_tuple(old_status.get(r["slug"])):
            meaningful = True
        run_routes.append(new_entry)

    ok_n = sum(1 for r in run_routes if r["ok"])
    fail_n = len(run_routes) - ok_n
    frozen_routes = [r["slug"] for r in run_routes if r["frozen"]]
    stale_routes = [r["slug"] for r in run_routes if r["stale"]]
    run_report = {
        "generated_at": now,
        "run_url": args.run_url,
        "total": len(run_routes),
        "ok": ok_n,
        "failed": fail_n,
        "frozen_count": len(frozen_routes),
        "frozen_routes": frozen_routes,
        "stale_count": len(stale_routes),
        "stale_routes": stale_routes,
        "freshness_default_days": default_days,
        "meaningful_change": meaningful,
        "routes": run_routes,
    }
    atomic_write(os.path.join(out_dir, "run-report.json"), json.dumps(run_report, ensure_ascii=False, indent=2) + "\n")

    if meaningful:
        routes = run_routes
        status = {
            "generated_at": now,
            "run_url": args.run_url or "",
            "source_base_url": args.base_url,
            "mapping_count": len(mapping["feeds"]),
            "freshness_default_days": default_days,
            "ok": ok_n,
            "failed": fail_n,
            "frozen_count": len(frozen_routes),
            "frozen_routes": frozen_routes,
            "stale_count": len(stale_routes),
            "stale_routes": stale_routes,
            "routes": routes,
        }
        if args.only:
            merged = dict(old_status)
            for r in run_routes:
                merged[r["slug"]] = r
            routes = [merged[x["slug"]] for x in mapping["feeds"] if x["slug"] in merged]
            status["routes"] = routes
            status["ok"] = sum(1 for r in routes if r["ok"])
            status["failed"] = sum(1 for r in routes if not r["ok"])
            status["frozen_routes"] = [r["slug"] for r in routes if r.get("frozen")]
            status["stale_routes"] = [r["slug"] for r in routes if r.get("stale")]
            status["frozen_count"] = len(status["frozen_routes"])
            status["stale_count"] = len(status["stale_routes"])
            if args.run_url:
                status["run_url"] = args.run_url
        atomic_write(old_status_path, json.dumps(status, ensure_ascii=False, indent=2) + "\n")
        atomic_write(os.path.join(out_dir, "SUMMARY.md"), render_summary(status))

    if frozen_routes:
        print("::warning title=RSS feeds frozen (fetch failed, previous file kept)::%s" % ", ".join(frozen_routes))
    if stale_routes:
        print("::warning title=RSS feeds stale::%s" % ", ".join(stale_routes))
    if not frozen_routes and not stale_routes:
        print("::notice::No frozen or stale RSS feeds")
    print("done: %d ok, %d failed, %d frozen, %d stale, meaningful_change=%s" % (ok_n, fail_n, len(frozen_routes), len(stale_routes), meaningful), flush=True)
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as fh:
            fh.write(render_summary(run_report))
    return 0


if __name__ == "__main__":
    sys.exit(main())
