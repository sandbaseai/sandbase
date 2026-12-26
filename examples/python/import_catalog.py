#!/usr/bin/env python3
"""Load the catalog the way an integrating platform would: list, filter, read schema and price.

    python import_catalog.py --type video
    python import_catalog.py --search "web search" --limit 5
    python import_catalog.py --search "Exa Search" --limit 1
    python import_catalog.py --show exa/search
"""
from __future__ import annotations

import argparse
import difflib
import gzip
import http.client
import json
import sys
import urllib.request
import zlib
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
RAW_BASE = "https://raw.githubusercontent.com/sandbaseai/sandbase/main/"


def load(path: str, remote: bool):
    if remote:
        if sys.stderr.isatty():
            print(f"Fetching {path} from GitHub...", file=sys.stderr, flush=True)
        headers = {"User-Agent": "sandbase-example/0.1", "Accept-Encoding": "gzip"}
        req = urllib.request.Request(RAW_BASE + path, headers=headers)
        with urllib.request.urlopen(req, timeout=60) as resp:
            data = bytearray()
            while chunk := resp.read(64 * 1024):
                data.extend(chunk)
                if sys.stderr.isatty():
                    print(f"\rReceived {len(data):,} bytes", end="", file=sys.stderr, flush=True)
            if sys.stderr.isatty():
                print(file=sys.stderr)
            if resp.headers.get("Content-Encoding", "").lower() == "gzip":
                return json.loads(gzip.decompress(data))
            return json.loads(data)
    return json.loads((REPO / path).read_text(encoding="utf-8"))


def read_catalog(path, remote, parser):
    try:
        return load(path, remote)
    except (OSError, EOFError, zlib.error, http.client.HTTPException, ValueError) as exc:
        if remote and sys.stderr.isatty():
            print(file=sys.stderr)
        tip = "Retry or use a local checkout." if remote else "Run from a complete checkout or pass --remote."
        parser.error(f"Cannot read {path}: {exc}. {tip}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--type")
    ap.add_argument("--search", help="match words in any order across ID, display name, vendor, description and tags")
    ap.add_argument("--show", help="inspect an exact catalog ID, e.g. exa/search")
    ap.add_argument("--limit", type=int, default=20)
    ap.add_argument("--remote", action="store_true", help="read from GitHub instead of this checkout")
    a = ap.parse_args()

    if a.limit < 1:
        ap.error("--limit must be positive")
    index = read_catalog("catalog/index.json", a.remote, ap)
    if a.show:
        model = next((row for row in index["models"] if row["name"] == a.show), None)
        if model is None:
            names = [row["name"] for row in index["models"]]
            matches = difflib.get_close_matches(a.show, names, n=3, cutoff=0.65)
            tip = "Did you mean " + ", ".join(matches) + "?" if matches else "Use --search to find an ID."
            ap.error(f"model not found in catalog: {a.show}. {tip}")
        rec = read_catalog(model["record"], a.remote, ap)
        print(json.dumps({k: rec[k] for k in ("name", "type", "modes", "endpoints", "pricing") if k in rec}, indent=2))
        props = (rec.get("input_schema") or {}).get("properties", {})
        print("parameters:", ", ".join(f"{k}{'*' if k in (rec['input_schema'].get('required') or []) else ''}" for k in props))
        return

    rows = index["models"]
    if a.type:
        rows = [r for r in rows if r["type"] == a.type]
    if a.search:
        words = a.search.casefold().split()
        if not words:
            ap.error("--search needs at least one word")
        query = " ".join(words)

        def rank(row):
            name = row["name"].casefold()
            title = (row.get("display_name") or "").casefold()
            if query in (name, title):
                return 0
            fields = [name, title, row["vendor"], row["description"], *row["tags"]]
            text = " ".join(fields).casefold()
            if query in text:
                return 1
            if all(word in text for word in words):
                return 2
            return None

        groups = [[], [], []]
        for row in rows:
            score = rank(row)
            if score is not None:
                groups[score].append(row)
        rows = [row for group in groups for row in group]
    if not rows:
        types = ", ".join(sorted({row["type"] for row in index["models"]}))
        print(f"No matches. Try fewer words or remove --type. Catalog types: {types}", file=sys.stderr)
    print(f"{len(rows)} of {index['count']} capabilities (catalog {index['generated_at']})")
    for r in rows[: a.limit]:
        print(f"  {r['name']:<60} {r['type']:<6} {json.dumps(r['price'])}")


if __name__ == "__main__":
    main()
