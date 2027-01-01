#!/usr/bin/env python3
"""Fetch the public SandBase model catalog (list + per-model detail) into .cache/raw.

Only public, unauthenticated endpoints are used. Raw responses stay in .cache/
(git-ignored); build_catalog.py turns them into the published, whitelisted files.
"""
from __future__ import annotations

import argparse
import http.client
import json
import os
import sys
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / ".cache" / "raw"
DEFAULT_BASE = "https://api.sandbase.ai"
HEADERS = {
    "User-Agent": "sandbase-catalog/0.1 (+https://github.com/sandbaseai/sandbase)",
    "Accept": "application/json",
}


def get_json(url: str, retries: int = 4) -> dict:
    last: Exception | None = None
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers=HEADERS)
            with urllib.request.urlopen(req, timeout=60) as resp:
                return json.load(resp)
        except (urllib.error.URLError, http.client.HTTPException, ConnectionError, TimeoutError, json.JSONDecodeError) as exc:
            last = exc
            if isinstance(exc, urllib.error.HTTPError) and exc.code == 404:
                raise
            time.sleep(1.5 * (attempt + 1))
    raise RuntimeError(f"GET {url} failed after {retries} attempts: {last}")


def unwrap(payload: dict):
    if isinstance(payload, dict) and "data" in payload and "code" in payload:
        if payload.get("code") not in (0, None):
            raise RuntimeError(f"API error: {payload.get('message')}")
        return payload["data"]
    return payload


def get_authed(url: str, key: str, header: str = "Authorization") -> dict | list:
    value = f"Bearer {key}" if header == "Authorization" else key
    req = urllib.request.Request(url, headers={**HEADERS, header: value})
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.load(resp)


PUBLIC_SKILLS = "https://www.sandbase.ai/api/skills"
LIST_LIMIT = 10000
SKILLS_MAX_PAGES = 50


def fetch_listing(base: str, limit: int = LIST_LIMIT) -> list[dict]:
    """Fetch the full model listing and fail loudly if the response looks truncated."""
    payload = get_json(f"{base}/api/models?limit={limit}")
    listing = unwrap(payload)
    if not isinstance(listing, list) or not listing:
        raise RuntimeError("empty model list")
    if isinstance(payload, dict):
        if payload.get("has_more") is True:
            raise RuntimeError(f"model list truncated (has_more=true after {len(listing)} items)")
        total = payload.get("total")
        if isinstance(total, int) and not isinstance(total, bool) and total > len(listing):
            raise RuntimeError(f"model list truncated ({len(listing)} of {total} items returned)")
    if len(listing) >= limit:
        raise RuntimeError(
            f"model list reached limit={limit} ({len(listing)} items returned); "
            "results may be truncated — paginate /api/models or raise LIST_LIMIT"
        )
    return listing


def fetch_platform(warnings: list[str]) -> None:
    """Public Skills come from the anonymous catalog. Sandbox templates still need a key
    (any SandBase key works). Platform data is best-effort: a failure is reported as a
    warning and the build keeps the previous snapshot, so it never blocks model updates."""
    path = RAW / "platform.json"
    path.unlink(missing_ok=True)  # a stale file from an earlier run must not stand in for fresh data
    out = {}
    try:
        skills, seen, after, has_more = [], set(), "", False
        for _ in range(SKILLS_MAX_PAGES):
            page = get_json(f"{PUBLIC_SKILLS}?limit=100" + (f"&after={after}" if after else ""))
            if (not isinstance(page, dict) or not isinstance(page.get("data"), list)
                    or not page["data"] or not isinstance(page.get("has_more"), bool)):
                raise ValueError("empty or invalid skill page")
            for skill in page["data"]:
                if not isinstance(skill, dict) or not all(
                        isinstance(skill.get(k), str) and skill[k].strip() for k in ("id", "name")):
                    raise ValueError("invalid skill entry")
                if skill.get("id") not in seen:
                    seen.add(skill.get("id"))
                    skills.append(skill)
            has_more = page["has_more"]
            cursor = page.get("last_id")
            if not has_more or not isinstance(cursor, str) or not cursor.strip() or cursor == after:
                break
            after = cursor
        if has_more:
            warnings.append(f"skill catalog: truncated after {len(skills)} skills")
            return
        out["skills"] = skills
    except Exception as exc:  # noqa: BLE001
        warnings.append(f"skill catalog: {exc}")
        return
    key = os.environ.get("SANDBASE_API_KEY")
    if key:
        try:
            out["sandbox_templates"] = get_authed("https://sandbox.sandbase.ai/v2/templates?limit=100", key, "X-API-Key")
        except Exception as exc:  # noqa: BLE001
            warnings.append(f"sandbox templates: {exc}")
    else:
        print("SANDBASE_API_KEY not set: keeping the previous sandbox template snapshot")
    path.write_text(json.dumps(out, ensure_ascii=False), encoding="utf-8")
    print(f"platform: {len(out['skills'])} skills, "
          + (f"{len(out['sandbox_templates'])} templates" if "sandbox_templates" in out else "templates skipped"))


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", default=DEFAULT_BASE)
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--limit", type=int, default=0, help="only fetch N models (debug)")
    args = ap.parse_args()

    RAW.mkdir(parents=True, exist_ok=True)
    (RAW / "models").mkdir(exist_ok=True)

    try:
        listing = fetch_listing(args.base)
    except RuntimeError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    if args.limit:
        listing = listing[: args.limit]
    (RAW / "list.json").write_text(json.dumps(listing, ensure_ascii=False), encoding="utf-8")
    print(f"list: {len(listing)} models")

    failures: list[str] = []

    def fetch(item: dict) -> str:
        detail = unwrap(get_json(f"{args.base}/api/models/{item['id']}"))
        (RAW / "models" / f"{item['id']}.json").write_text(json.dumps(detail, ensure_ascii=False), encoding="utf-8")
        return item["name"]

    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        futures = {pool.submit(fetch, m): m["name"] for m in listing}
        for i, fut in enumerate(as_completed(futures), 1):
            try:
                fut.result()
            except Exception as exc:  # noqa: BLE001 - report and continue
                failures.append(f"{futures[fut]}: {exc}")
            if i % 200 == 0:
                print(f"  {i}/{len(listing)}")

    platform_warnings: list[str] = []
    fetch_platform(platform_warnings)
    for w in platform_warnings:
        print(f"::warning::platform data skipped, previous snapshot kept: {w}")

    meta = {"fetched_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "base": args.base,
            "count": len(listing), "failures": failures,
            "platform_warnings": platform_warnings}
    (RAW / "meta.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")
    print(f"details done, failures: {len(failures)}")
    for f in failures[:20]:
        print("  FAIL", f)
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
