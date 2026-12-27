#!/usr/bin/env python3
"""Build mapping.json from the RSSHub feed URLs currently registered in Miniflux.

Credentials are read locally only (never written to the output).

Usage:
  python3 scripts/build_mapping.py --miniflux-url http://127.0.0.1:8787 \
      --credentials /opt/miniflux/credentials.txt --out mapping.json
  python3 scripts/build_mapping.py --routes-txt /opt/rsshub/routes.txt --out mapping.json
"""
import argparse
import base64
import json
import os
import re
import sys
import urllib.request
from urllib.parse import unquote, urlparse

SLUG_OVERRIDES = {
    "/21caijing/channel/%E7%83%AD%E7%82%B9": "21caijing-channel-redian",
}

# Routes replaced by direct feeds in Miniflux on 2026-12-27 (runner HTTP 503).
REPLACED_PATHS = {"/deeplearning/the-batch", "/freebuf/articles/web", "/pconline/focus"}


def slugify(path):
    raw = path if path.startswith("/") else "/" + path
    if raw in SLUG_OVERRIDES:
        return SLUG_OVERRIDES[raw]
    decoded = unquote(raw).lower()
    slug = re.sub(r"[^a-z0-9]+", "-", decoded).strip("-")
    if not slug:
        raise SystemExit("cannot derive slug for %r; add it to SLUG_OVERRIDES" % path)
    return slug


def fetch_miniflux(base, credentials):
    user = pwd = None
    if credentials:
        txt = open(credentials, encoding="utf-8").read()
        user = re.search(r"MINIFLUX_ADMIN_USER=(.+)", txt).group(1).strip()
        pwd = re.search(r"MINIFLUX_ADMIN_PASSWORD=(.+)", txt).group(1).strip()
    else:
        user = os.environ.get("MINIFLUX_USER")
        pwd = os.environ.get("MINIFLUX_PASSWORD")
    if not user or not pwd:
        raise SystemExit("missing Miniflux credentials")
    auth = "Basic " + base64.b64encode(("%s:%s" % (user, pwd)).encode()).decode()
    req = urllib.request.Request(base.rstrip("/") + "/v1/feeds")
    req.add_header("Authorization", auth)
    with urllib.request.urlopen(req, timeout=60) as resp:
        feeds = json.loads(resp.read().decode())
    rows = []
    for f in feeds:
        url = f.get("feed_url", "")
        parsed = urlparse(url)
        if parsed.scheme in ("http", "https") and parsed.hostname in ("rsshub", "127.0.0.1", "localhost") and parsed.port == 1200:
            path = parsed.path or "/"
            if parsed.query:
                path += "?" + parsed.query
            rows.append({
                "path": path,
                "title": f.get("title", ""),
                "category": (f.get("category") or {}).get("title", ""),
                "miniflux_feed_id": f.get("id"),
            })
    return rows


def fetch_url_map(path):
    data = json.load(open(path, encoding="utf-8"))
    rows = []
    for f in data:
        url = f.get("feed_url", "")
        if url.startswith("http://rsshub:1200"):
            rows.append({"path": url[len("http://rsshub:1200"):], "title": f.get("title", ""), "category": f.get("category_title", "")})
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--miniflux-url", default="http://127.0.0.1:8787")
    ap.add_argument("--credentials", default="")
    ap.add_argument("--routes-txt", default="", help="alternative: one RSSHub path per line")
    ap.add_argument("--url-map", default="", help="saved Miniflux url_map.before.json (offline, no credentials needed)")
    ap.add_argument("--include-replaced", action="store_true", help="also include the 3 routes replaced by direct feeds")
    ap.add_argument("--out", default="mapping.json")
    args = ap.parse_args()

    if args.routes_txt:
        rows = [{"path": line.strip(), "title": "", "category": ""} for line in open(args.routes_txt, encoding="utf-8") if line.strip() and not line.startswith("#")]
    elif args.url_map:
        rows = fetch_url_map(args.url_map)
    else:
        rows = fetch_miniflux(args.miniflux_url, args.credentials)
    if not args.include_replaced:
        rows = [r for r in rows if r["path"] not in REPLACED_PATHS]

    # Deduplicate by exact path, keep deterministic order (slug sorted).
    seen = {}
    for r in rows:
        path = r["path"]
        if not path.startswith("/"):
            path = "/" + path
        if path in seen:
            continue
        slug = slugify(path)
        seen[path] = {
            "slug": slug,
            "path": path,
            "path_decoded": unquote(path),
            "file": "feeds/%s.xml" % slug,
            "title": r.get("title", ""),
            "category": r.get("category", ""),
        }
    items = sorted(seen.values(), key=lambda x: x["slug"])
    slugs = [x["slug"] for x in items]
    if len(slugs) != len(set(slugs)):
        raise SystemExit("duplicate slugs derived; add SLUG_OVERRIDES")
    out = {
        "version": 1,
        "description": "RSSHub route path -> stable static feed file mapping",
        "base_url_note": "Upstream RSSHub base URL used only during generation (local container or GitHub Actions)",
        "count": len(items),
        "feeds": items,
    }
    with open(args.out, "w", encoding="utf-8") as fh:
        json.dump(out, fh, ensure_ascii=False, indent=2)
        fh.write("\n")
    print("wrote %s with %d unique routes" % (args.out, len(items)))


if __name__ == "__main__":
    main()
