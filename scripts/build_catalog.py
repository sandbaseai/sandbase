#!/usr/bin/env python3
"""Build the public SandBase API catalog from .cache/raw (see fetch_catalog.py).

Outputs (all whitelisted, no channel / cost / internal fields):
  catalog/index.json                 compact list of every capability
  index row → record path          full record: description, schemas, modes, pricing, examples
  docs/models/<name>.md              human-readable page per capability
  docs/INDEX.md                      browsable index grouped by type
  openapi/sandbase.openapi.json      OpenAPI 3.1 for /v1/run, /v1/run/{id}, /v1/api/<name>
  .cache/review.md                   internal publishing review (never published)
"""
from __future__ import annotations

import argparse
import copy
import itertools
import json
import math
import os
import posixpath
import re
import runpy
import shlex
import shutil
import subprocess
import sys
from collections import Counter, defaultdict
from collections.abc import Iterable
from pathlib import Path
from urllib.parse import quote, urlparse

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / ".cache" / "raw"
CONFIG = json.loads((ROOT / "config" / "publish.json").read_text(encoding="utf-8"))
BASE_URL = "https://api.sandbase.ai"
PAGE_URL = "https://www.sandbase.ai/model/{name}"
MEDIA_TYPES = {"image", "video", "audio"}
CATALOG_VERSION = "1"
# Everything generated is written to OUT first and swapped into the repository at the
# end (publish_outputs), so a half-finished build never shows up in the working tree.
OUT = ROOT / ".cache" / "build"
GENERATED = ["catalog", "docs/models", "docs/platforms", "docs/browse", "docs/INDEX.md", "docs/SKILLS.md", "openapi", "exports", "llms.txt"]


def publish_outputs() -> None:
    for rel in GENERATED:
        src, dst = OUT / rel, ROOT / rel
        if not src.exists():
            continue
        dst.parent.mkdir(parents=True, exist_ok=True)
        old = ROOT / ".cache" / "build-old" / rel
        shutil.rmtree(old, ignore_errors=True) if old.is_dir() else old.unlink(missing_ok=True)
        old.parent.mkdir(parents=True, exist_ok=True)
        if dst.exists():
            dst.rename(old)
        src.rename(dst)
    shutil.rmtree(ROOT / ".cache" / "build-old", ignore_errors=True)
    shutil.rmtree(OUT, ignore_errors=True)


# --------------------------------------------------------------------------- helpers

def marker_regex(markers: list[str]) -> re.Pattern:
    parts = []
    for m in markers:
        esc = re.escape(m)
        parts.append(rf"\b{esc}\b" if re.fullmatch(r"[a-z0-9 ]+", m) else esc)
    return re.compile("|".join(parts), re.I)


def load_markers() -> list[str]:
    """Private upstream markers come from the environment, never from the repository."""
    raw = os.environ.get("SANDBASE_UPSTREAM_MARKERS")
    path = os.environ.get("SANDBASE_UPSTREAM_MARKERS_FILE") or str(ROOT / ".cache" / "private" / "upstream_markers.json")
    if raw:
        return json.loads(raw)
    if os.path.exists(path):
        return json.loads(Path(path).read_text(encoding="utf-8"))
    return []


MARKER_LIST = load_markers()
MARKERS = marker_regex(MARKER_LIST) if MARKER_LIST else re.compile(r"(?!x)x")


def num(v):
    if v in (None, ""):
        return None
    try:
        f = float(v)
    except (TypeError, ValueError):
        return None
    return int(f) if f.is_integer() and abs(f) < 1e15 and "." not in str(v) else f


def resolve_refs(node, components: dict, stack: tuple = ()):
    """Inline local #/components/schemas/* refs (non-recursive schemas only)."""
    if isinstance(node, dict):
        ref = node.get("$ref")
        if isinstance(ref, str) and ref.startswith("#/components/schemas/"):
            key = ref.rsplit("/", 1)[-1]
            if key in stack or key not in components:
                return {"type": "object", "description": f"(recursive or missing schema {key})"}
            merged = resolve_refs(copy.deepcopy(components[key]), components, stack + (key,))
            extra = {k: v for k, v in node.items() if k != "$ref"}
            if extra:
                merged = {**merged, **resolve_refs(extra, components, stack)}
            return merged
        return {k: resolve_refs(v, components, stack) for k, v in node.items()}
    if isinstance(node, list):
        return [resolve_refs(v, components, stack) for v in node]
    return node


def clean_schema(node):
    """Drop vendor-extension keys and examples that point at upstream hosts."""
    if isinstance(node, dict):
        out = {}
        for k, v in node.items():
            if k.startswith("x-"):
                continue
            if k in ("example", "examples") and MARKERS.search(json.dumps(v, ensure_ascii=False)):
                continue
            out[k] = clean_schema(v)
        # a default that violates its own schema breaks strict OpenAPI validators
        if "default" in out:
            d = out["default"]
            if (isinstance(d, str) and len(d) < (out.get("minLength") or 0)) or \
               (isinstance(out.get("enum"), list) and d not in out["enum"] and d is not None):
                del out["default"]
        return out
    if isinstance(node, list):
        return [clean_schema(v) for v in node]
    return node


def urls_in(node, acc: set):
    if isinstance(node, dict):
        for v in node.values():
            urls_in(v, acc)
    elif isinstance(node, list):
        for v in node:
            urls_in(v, acc)
    elif isinstance(node, str) and node.startswith(("http://", "https://")):
        acc.add(urlparse(node).netloc)
    return acc


PROVENANCE_KEYS = {"source", "source_url"}


def strip_provenance(node):
    """Example outputs carry internal provenance notes (source / source_url); drop them."""
    if isinstance(node, dict):
        return {k: strip_provenance(v) for k, v in node.items() if k not in PROVENANCE_KEYS}
    if isinstance(node, list):
        return [strip_provenance(v) for v in node]
    return node


def modes_of(raw: dict) -> list[str]:
    modes = raw.get("supported_modes")
    if isinstance(modes, list) and modes:
        return [m for m in modes if m in ("sync", "async", "stream")]
    return [raw.get("execution_mode") or "sync"]


def safe_component(name: str) -> str:
    return re.sub(r"[^A-Za-z0-9]+", "_", name).strip("_")


def short(text: str, n: int = 280) -> str:
    text = re.sub(r"\s+", " ", (text or "")).strip()
    return text if len(text) <= n else text[: n - 1].rsplit(" ", 1)[0] + "…"


# --------------------------------------------------------------------------- pricing

LLM_SIMPLE = re.compile(
    r"\s*usage\.prompt_tokens\s*\*\s*[\d.]+\s*/\s*1000000\s*\+\s*usage\.completion_tokens\s*\*\s*[\d.]+\s*/\s*1000000\s*"
)


# Measured-usage variables whose meaning is public. A formula that uses anything else is
# billed from metered usage we do not publish, so only its reference price is shown.
PUBLIC_USAGE_VARS = {
    "prompt_tokens", "completion_tokens", "cached_tokens", "cache_creation_tokens", "reasoning_tokens",
    "input_image_tokens", "output_image_tokens", "input_text_tokens", "output_text_tokens",
    "cache_creation_1h_tokens", "reference_tokens", "duration", "input_video_seconds", "total_seconds",
    "width", "height", "num_frames", "fps", "seconds", "characters", "pages", "results",
}


def formula_vars(formula: str) -> list[str]:
    return sorted(set(f"{a}.{b}" for a, b in re.findall(r"\b(params|usage)\.([A-Za-z_]\w*)", formula)))


def build_price_cases(formula: str, schema: dict, base_params: dict) -> list[dict]:
    """Parameter combinations worth pricing: enums/booleans expanded, numbers at default/min/max."""
    props = (schema or {}).get("properties") or {}
    variables = [v.split(".", 1)[1] for v in formula_vars(formula) if v.startswith("params.")]
    usage_vars = [v.split(".", 1)[1] for v in formula_vars(formula) if v.startswith("usage.")]
    if any(u != "duration" for u in usage_vars) or "media_duration" in formula:
        return []
    axes: dict[str, list] = {}
    for var in variables:
        p = props.get(var) or {}
        if isinstance(p.get("enum"), list) and p["enum"]:
            axes[var] = p["enum"][:6]
        elif p.get("type") == "boolean":
            axes[var] = [False, True]
        elif p.get("type") in ("integer", "number"):
            vals = [p.get("default"), p.get("minimum"), p.get("maximum")]
            vals = [v for v in vals if isinstance(v, (int, float))]
            if vals:
                axes[var] = sorted(set(vals))[:3]
    names = list(axes)
    combos: list[dict] = []
    total = 1
    for n in names:
        total *= len(axes[n])
    if names and total <= 48:
        for values in itertools.product(*(axes[n] for n in names)):
            combos.append(dict(zip(names, values)))
    else:
        combos.append({})
        for n in names:
            for v in axes[n]:
                combos.append({n: v})
    cases = []
    for c in combos:
        params = {**base_params, **c}
        usage = {}
        if "duration" in usage_vars:
            d = params.get("duration")
            try:
                usage["duration"] = float(str(d).rstrip("s")) if d is not None else None
            except ValueError:
                usage["duration"] = None
            if usage["duration"] is None:
                continue
        cases.append({"params": params, "usage": usage, "varied": c, "estimate": bool(usage)})
    return cases


def eval_prices(jobs: list[dict]) -> dict[str, list]:
    if not jobs:
        return {}
    proc = subprocess.run(
        ["node", str(ROOT / "scripts" / "eval_prices.mjs")],
        input=json.dumps(jobs), capture_output=True, text=True, encoding="utf-8", check=True,
    )
    return {r["name"]: r["results"] for r in json.loads(proc.stdout)}


def constant_run_price(p: dict):
    formula = p.get("formula", "")
    if re.fullmatch(r"[0-9]+(?:\.[0-9]+)?", formula):
        return num(formula)
    return None


def normalize_token_placeholders(kind: str, p: dict) -> None:
    # Some media cards carry zero token placeholders alongside a paid,
    # constant per-run formula. Preserve real free and input-only token rates.
    if (kind not in ("llm", "embedding") and p.get("model") == "per_token"
            and p.get("per_million_tokens") == {"input": 0, "output": 0}
            and (constant_run_price(p) or 0) > 0):
        p["model"] = "formula"
        del p["per_million_tokens"]


def pricing_of(raw: dict) -> tuple[dict, list[str]]:
    card = raw.get("model_card") or {}
    flags: list[str] = []
    formula = (card.get("price_formula") or "").strip()
    base = num(card.get("base_price"))
    p: dict = {"currency": "USD"}
    if raw["type"] in ("llm", "embedding") or card.get("prompt_token_price") not in (None, ""):
        tokens = {
            "input": num(card.get("prompt_token_price")),
            "output": num(card.get("completion_token_price")),
            "reasoning": num(card.get("reasoning_price")),
            "cache_read_multiplier": num(card.get("cache_read_multiplier")),
            "cache_write_multiplier": num(card.get("cache_write_multiplier")),
            "cache_write_1h_multiplier": num(card.get("cache_write_1h_multiplier")),
        }
        tokens = {k: v for k, v in tokens.items() if v is not None}
        if tokens:
            p["model"] = "per_token"
            p["per_million_tokens"] = tokens
    private_usage = set(re.findall(r"\busage\.([A-Za-z_]\w*)", formula)) - PUBLIC_USAGE_VARS
    if private_usage:
        if p.get("model") != "per_token":
            p["model"] = "usage_based"
            p["note"] = "Billed per call from metered usage; the reference price is typical."
        if base is not None:
            p["reference_price"] = base
        flags.append("info: pricing usage_based (formula not published)")
        formula = ""
    elif formula and not LLM_SIMPLE.fullmatch(formula):
        p.setdefault("model", "formula")
        p["formula"] = formula
        p["formula_variables"] = formula_vars(formula)
        if base is not None:
            p["reference_price"] = base
    elif "model" not in p:
        if base == 0:
            p["model"] = "free"
            p["per_call"] = 0
        elif base is not None:
            p["model"] = "per_call"
            p["per_call"] = base
        else:
            p["model"] = "unknown"
            flags.append("info: no price published")
    if card.get("free_quota_eligible"):
        p["free_quota"] = {"eligible": True, "daily_calls_per_org": card.get("free_quota_daily_limit"),
                           "note": "Shared across all free-quota APIs, resets 00:00 UTC."}
    normalize_token_placeholders(raw["type"], p)
    return p, flags


# --------------------------------------------------------------------------- build

def store_page(raw: dict) -> str:
    # The public API ID includes ":free", but the store resolves SEO slugs.
    # Keep existing routes for APIs and records without a complete slug pair.
    vendor, slug = raw.get("vendor_slug"), raw.get("model_slug")
    if raw["type"] == "llm" and raw["name"].endswith(":free") and vendor and slug:
        return f"https://www.sandbase.ai/models/{quote(vendor, safe='')}/{quote(slug, safe='/')}"
    return PAGE_URL.format(name=raw["name"])


def embedding_input() -> dict:
    return {"oneOf": [{"type": "string"}, {"type": "array", "items": {"type": "string"}}]}


def reconcile_quota_copy(kind: str, readme: str, pricing: dict) -> str:
    # Older API cards can retain this boilerplate after the eligibility flag disappears.
    # Missing metadata establishes neither eligibility nor ineligibility.
    if kind == "api" and not (pricing.get("free_quota") or {}).get("eligible"):
        return re.sub(r" ?It is included in the daily free quota of each organization\.(?=\s|$)", "", readme)
    return readme


# Never include the matched value in review files or workflow logs.
CREDENTIAL_PATTERN = re.compile(r"(?<![a-z0-9])key-[a-f0-9]{32}(?![a-z0-9])", re.I)


def build_record(raw: dict, review: dict) -> dict:
    name = raw["name"]
    flags: list[str] = []
    card = raw.get("model_card") or {}
    schema = raw.get("unified_schema") or {}
    components = ((schema.get("components") or {}).get("schemas")) or {}
    req = components.get("GenerationRequest")
    resp = components.get("GenerationResponse")
    input_schema = clean_schema(resolve_refs(req, components)) if req else None
    resp_schema = clean_schema(resolve_refs(resp, components)) if resp else None
    if input_schema is not None and not (input_schema.get("properties") or input_schema.get("anyOf") or input_schema.get("oneOf")):
        input_schema = {"type": "object", "properties": {}, **{k: v for k, v in input_schema.items() if k != "properties"}}

    description = CONFIG["description_overrides"].get(name, raw.get("description") or "")
    readme = CONFIG["readme_overrides"].get(name, card.get("readme") or "")
    # Only replace known broken examples. Honor future upstream changes.
    for field, replacement in CONFIG["example_url_replacements"].get(name, {}).items():
        prop = ((input_schema or {}).get("properties") or {}).get(field) or {}
        if prop.get("example") in replacement["from"]:
            prop["example"] = replacement["to"]
        for source in replacement["from"]:
            readme = readme.replace(source, replacement["to"])
    cover = card.get("cover_url") or None
    if cover and MARKERS.search(urlparse(cover).netloc):
        cover = None

    modes = modes_of(raw)
    t = raw["type"]
    if t == "llm":
        endpoints = {"chat_completions": "POST /v1/chat/completions", "responses": "POST /v1/responses",
                     "messages": "POST /v1/messages"}
    elif t == "embedding":
        endpoints = {"embeddings": "POST /v1/embeddings"}
        if input_schema is None:
            input_schema = {"type": "object", "properties": {"input": embedding_input()}, "required": ["input"]}
    else:
        endpoints = {"run": "POST /v1/run"}
        if "async" in modes:
            endpoints["get_run"] = "GET /v1/run/{id}"
        if t == "api":
            endpoints["passthrough"] = f"POST /v1/api/{name}"

    examples = []
    public_hosts = set(CONFIG["public_media_hosts"])
    dropped_outputs = 0
    for ex in raw.get("examples") or []:
        item = {"input": ex.get("input_snapshot") or {}}
        if MARKERS.search(json.dumps(item["input"], ensure_ascii=False)):
            flags.append("info: example input mentions an upstream marker (dropped)")
            continue
        out = strip_provenance(ex.get("output_snapshot"))
        if t in MEDIA_TYPES and out and urls_in(out, set()) <= public_hosts and not MARKERS.search(json.dumps(out)):
            item["output"] = out
        elif out:
            dropped_outputs += 1
        if ex.get("is_default"):
            item["default"] = True
        examples.append(item)
    examples.sort(key=lambda e: not e.get("default"))

    pricing, pflags = pricing_of(raw)
    readme = reconcile_quota_copy(t, readme, pricing)
    flags += pflags

    rec = {
        "name": name,
        "display_name": raw.get("display_name") or name,
        "type": t,
        "vendor": raw.get("vendor"),
        "vendor_slug": raw.get("vendor_slug"),
        "description": description,
        "tags": raw.get("capability_tags") or [],
        "capabilities": raw.get("skills") or [],
        "modes": modes,
        "default_mode": raw.get("execution_mode") or modes[0],
        "endpoints": endpoints,
        "input_schema": input_schema,
        ("response_schema" if resp_schema and {"id", "status"} <= set((resp_schema.get("properties") or {}).keys())
         else "output_schema"): resp_schema,
        "pricing": pricing,
        "examples": examples[:3],
        "readme": readme or None,
        "cover_url": cover,
        "page_url": store_page(raw),
        "published_at": raw.get("published_at"),
        "created_at": raw.get("created_at"),
    }
    if "coming-soon" in (raw.get("capability_tags") or []):
        rec["status"] = "coming_soon"           # listed, but not callable yet
    rec = {k: v for k, v in rec.items() if v not in (None, [], {})}

    # final leak scan on everything we are about to publish
    published = json.dumps(rec, ensure_ascii=False)
    if CREDENTIAL_PATTERN.search(published):
        flags.append("possible credential in record")
    for m in sorted(set(x.lower() for x in MARKERS.findall(published))):
        where = [f for f in ("description", "readme", "input_schema", "output_schema", "response_schema", "examples")
                 if f in rec and MARKERS.search(json.dumps(rec[f], ensure_ascii=False)) and m in json.dumps(rec[f], ensure_ascii=False).lower()]
        flags.append(f"mentions '{m}' in {', '.join(where) or 'record'}")
    if dropped_outputs:
        review["dropped_outputs"] += dropped_outputs
    if flags:
        review["flags"][name] = flags
    return rec


def attach_price_examples(records: dict[str, dict]):
    jobs, meta = [], {}
    for name, rec in records.items():
        f = rec["pricing"].get("formula")
        if not f:
            continue
        base = {}
        props = (rec.get("input_schema") or {}).get("properties") or {}
        for k, p in props.items():
            if isinstance(p, dict) and "default" in p:
                base[k] = p["default"]
        if rec.get("examples"):
            base.update(rec["examples"][0]["input"])
        cases = build_price_cases(f, rec.get("input_schema") or {}, base)
        if not cases:
            continue
        jobs.append({"name": name, "formula": f, "cases": [{"params": c["params"], "usage": c["usage"]} for c in cases]})
        meta[name] = cases
    results = eval_prices(jobs)
    for name, vals in results.items():
        seen, rows = set(), []
        for case, usd in zip(meta[name], vals):
            if usd is None:
                continue
            key = json.dumps(case["varied"], sort_keys=True)
            if key in seen:
                continue
            seen.add(key)
            row = {"params": case["varied"], "usd": usd}
            if case["estimate"]:
                row["estimate"] = "assumes output duration equals requested duration"
            rows.append(row)
        if rows:
            records[name]["pricing"]["price_examples"] = rows[:48]


def input_rules(schema: dict) -> list[dict]:
    """Summarize recognized conditions only. Keep the JSON schema authoritative."""
    rules = []

    def add(en, zh):
        rules.append({"en": en, "zh": zh})

    props = schema.get("properties") or {}
    if {"query", "image_url", "page_token"} <= props.keys() and "Provide query, image_url or page_token" in (props["query"].get("description") or ""):
        add("Start with query or a public image_url. For the next page, pass next_page_token as page_token.",
            "首次搜索请提供关键词 query 或公开图片网址 image_url。翻页时将返回的 next_page_token 填入 page_token。")
    if {"place_id", "data_id"} <= props.keys() and "Required unless place_id is supplied" in (props["data_id"].get("description") or ""):
        add("Provide place_id or data_id to identify the place. A review keyword alone cannot identify it.",
            "用 place_id 或 data_id 指定地点。仅填写评论关键词无法确定地点。")

    groups = schema.get("anyOf") or []
    if groups and all(group.get("required") and set(group) == {"required"} for group in groups):
        choices = [" + ".join(group["required"]) for group in groups]
        add("Use at least one of these input groups: " + " or ".join(choices) + ".",
            "至少提供一组参数：" + " 或 ".join(choices) + "。")
    elif groups == [{"required": [key], "properties": {key: {"minItems": 1}}}
                    for key in ("images", "videos", "audios")]:
        add("Provide at least one nonempty array: images, videos or audios.",
            "images、videos、audios 中至少一个数组不能为空。")

    frames = [{"required": ["image"]}, {"required": ["end_image"]}]
    for clause in schema.get("allOf") or []:
        condition = clause.get("if", {})
        then = clause.get("then", {})
        version = condition.get("properties", {}).get("version", {}).get("const")
        resolutions = then.get("properties", {}).get("resolution", {}).get("enum")
        if version and resolutions and condition.get("properties") == {"version": {"const": version}}:
            values = ", ".join(resolutions)
            default = not condition.get("required")
            add(f"With version {version}" + (" or no version" if default else "") + f", resolution must be one of {values} if set.",
                f"version 为 {version}" + (" 或省略时" if default else " 时") + f"，resolution 仅可选 {values}。")
        if clause.get("not") == {"required": ["speed", "quality"],
                                 "properties": {"speed": {"const": "draft"}, "quality": {"const": "hd"}}}:
            add("Do not combine speed=draft with quality=hd.", "speed=draft 和 quality=hd 不能同时使用。")
        if condition == {"anyOf": frames} and then.get("properties") == {
                key: {"maxItems": 0} for key in ("audios", "images", "videos")}:
            add("With image or end_image, omit images, videos and audios or leave those arrays empty.",
                "传入 image 或 end_image 时，请省略 images、videos 和 audios，或使用空数组。")
        if condition == {"required": ["resolution"], "properties": {"resolution": {"const": "4k"}}}:
            if clause.get("else") == {"not": {"required": ["dynamic_range"]}}:
                add("Only set dynamic_range with resolution=4k.", "仅 resolution=4k 时可设置 dynamic_range。")
            if then.get("not") == {"anyOf": frames}:
                add("At 4k, omit image and end_image.", "分辨率为 4k 时，请省略 image 和 end_image。")
            if then.get("properties", {}).get("output_format") == {"enum": ["mp4"]}:
                add("At 4k, use mp4 if setting output_format.", "分辨率为 4k 时，output_format 仅可选 mp4。")
    return rules


def required_summary(record: dict) -> dict:
    """Only expose explicitly required top-level inputs, never infer optionality."""
    required = (record.get("input_schema") or {}).get("required")
    summary = {"required_inputs": required} if required else {}
    rules = input_rules(record.get("input_schema") or {})
    if rules:
        summary["input_rules"] = rules
    return summary


def price_summary(p: dict) -> dict:
    s = {"model": p.get("model")}
    if "per_call" in p:
        s["usd_per_call"] = p["per_call"]
    if "per_million_tokens" in p:
        t = p["per_million_tokens"]
        s["usd_per_million_tokens"] = {k: t[k] for k in ("input", "output") if k in t}
    ex = [r["usd"] for r in p.get("price_examples", []) if r.get("usd") is not None]
    if ex:
        s["usd_from"], s["usd_to"] = min(ex), max(ex)
    elif "reference_price" in p:
        s["usd_reference"] = p["reference_price"]
    if p.get("free_quota"):
        s["free_quota"] = True
    return s


# --------------------------------------------------------------------------- markdown

def md_escape(text) -> str:
    return str(text).replace("|", "\\|").replace("\n", " ")


def param_rows(schema: dict) -> list[str]:
    props = (schema or {}).get("properties") or {}
    required = set((schema or {}).get("required") or [])
    rows = []
    for k, p in props.items():
        if not isinstance(p, dict):
            continue
        typ = p.get("type") or ("enum" if "enum" in p else "")
        if isinstance(typ, list):
            typ = " \\| ".join(map(str, typ))
        extra = []
        if "enum" in p:
            extra.append("one of: " + ", ".join(f"`{e}`" for e in p["enum"][:12]) + (" …" if len(p["enum"]) > 12 else ""))
        if "default" in p:
            extra.append(f"default `{json.dumps(p['default'], ensure_ascii=False)}`")
        if "minimum" in p or "maximum" in p:
            extra.append(f"range {p.get('minimum', '')}–{p.get('maximum', '')}")
        desc = short(p.get("description") or p.get("title") or "", 220)
        rows.append(f"| `{k}` | {md_escape(typ)} | {'yes' if k in required else ''} | {md_escape(desc)} {md_escape('; '.join(extra))} |")
    return rows


CURL_BODY = re.compile(r"-d\s+'(\{.*?\})'", re.S)
PLACEHOLDER = re.compile(r"^<[^<>]+>$")
SAMPLE_PROMPT = {
    "image": "A red fox in a snowy forest at sunrise, photorealistic",
    "video": "A red fox runs through a snowy forest at sunrise, cinematic tracking shot",
    "audio": "Hello! Welcome to SandBase.",
}


def documented_body(rec: dict) -> dict:
    """Request body of the first curl example in the model's documentation, if any."""
    for m in CURL_BODY.finditer(rec.get("readme") or ""):
        try:
            body = json.loads(m.group(1))
        except ValueError:
            continue
        if isinstance(body, dict):
            body.pop("model", None)
            return body
    return {}


def sample_value(k: str, p: dict, rec: dict, documented: dict):
    # Keep the original request/response pair in the provider reference.
    # Use reachable public images in the independent quickstarts.
    if rec.get("name") == "google/lens" and k == "url" and p.get("example") == "https://i.imgur.com/HBrB8p0.png":
        return CONFIG["quickstart_images"]["google/lens"]
    if "example" in p:
        return p["example"]
    if isinstance(p.get("examples"), list) and p["examples"]:
        examples = p["examples"]
        if p.get("type") == "array" and not isinstance(examples[0], list):
            return examples[:p.get("maxItems")]
        return examples[0]
    if "default" in p:
        return p["default"]
    if p.get("enum"):
        return p["enum"][0]
    v = documented.get(k)
    if v is not None and not (isinstance(v, str) and PLACEHOLDER.match(v)):
        return v
    if p.get("type") in ("integer", "number"):
        low = p.get("minimum", 1)
        return min(max(1, low), p.get("maximum", max(1, low)))
    if p.get("type") == "boolean":
        return False
    if rec.get("name") == "channel3/image-search" and k == "image_url":
        return CONFIG["quickstart_images"]["channel3/image-search"]
    if k == "prompt" and rec.get("type") in SAMPLE_PROMPT:
        return SAMPLE_PROMPT[rec["type"]]
    if p.get("type") == "object":
        fields = p.get("properties") or {}
        if rec.get("name") == "channel3/browse" and k == "filters" and "age" in fields:
            return {"age": ["adult"]}
        return {key: sample_value(key, fields.get(key) or {}, rec, {}) for key in p.get("required") or []}
    if p.get("type") == "array":
        return [sample_value(k, p.get("items") or {}, rec, {})]
    return "<" + k + ">"


def usable_example(value, field: dict) -> bool:
    """Conservative filter for documented inputs."""
    kind = field.get("type")
    if "enum" in field and value not in field["enum"]:
        return False
    if not kind and field.get("anyOf"):
        return any(usable_example(value, option) for option in field["anyOf"])
    if kind == "object":
        if not isinstance(value, dict) or not value or not set(field.get("required") or []) <= value.keys():
            return False
        props = field.get("properties")
        if props:
            return all(usable_example(v, props.get(k) or {}) for k, v in value.items())
        return all(type(v) in (str, int, float, bool) and not PLACEHOLDER.match(str(v)) for v in value.values())
    if kind == "string":
        return isinstance(value, str) and (bool(value.strip()) or field.get("example") == "") and not PLACEHOLDER.match(value)
    if kind == "boolean":
        return isinstance(value, bool)
    if kind in ("integer", "number"):
        if type(value) not in ((int,) if kind == "integer" else (int, float)):
            return False
        return field.get("minimum", -float("inf")) <= value <= field.get("maximum", float("inf"))
    if kind == "array":
        if isinstance(value, list) and value and value == field.get("example"):
            return True
        return isinstance(value, list) and bool(value) and all(
            usable_example(item, field.get("items") or {}) for item in value)
    return False


def archived_page(value) -> bool:
    urls = value if isinstance(value, list) else [value]
    return bool(urls) and all(isinstance(url, str) and url.startswith("https://static.sandbase.ai/examples/")
                              and url.endswith(".bin") for url in urls)


def api_example(rec: dict, body: dict, schema: dict) -> dict:
    # A mirrored file loses the platform hostname and identifiers in the original URL.
    # Keep the captured request intact in the record. Only adjust standalone quickstarts.
    keys = [key for key, value in body.items() if archived_page(value)]
    if not keys:
        return body
    props = schema.get("properties") or {}
    if rec.get("name") == "douyin/web/all-sec-user-id" and keys == ["body"]:
        return {**body, "body": ["<body>"]}
    documented = documented_body(rec)
    if not all(key in documented and documented[key] == props.get(key, {}).get("example")
               and not archived_page(documented[key]) for key in keys):
        return body
    if not set(schema.get("required") or []) <= documented.keys():
        return body
    if not all(usable_example(value, props.get(key) or {}) for key, value in documented.items()):
        return body
    # Preserve the text extraction option. Other requests can pair a URL with a matching ID.
    if rec.get("name") == "exa/contents":
        return {**body, "ids": documented["ids"]}
    return documented


def sample_body(rec: dict) -> dict:
    """Request body for the code samples: a published example, else the required fields
    filled from the schema (example / examples / default / enum) and the documented curl body."""
    schema = rec.get("input_schema") or {}
    props = schema.get("properties") or {}
    examples = rec.get("examples") or []
    if rec.get("type") in {"audio", "image", "video"}:
        # A defaults-only preview may precede the first real media request.
        for example in examples:
            if not example["input"]:
                continue
            body = dict(example["input"])
            # These Qwen examples supply delivery style without the words to speak.
            if rec.get("name") in {"alibaba/qwen-3-tts/0.6b", "alibaba/qwen-3-tts/1.7b"} and "text" in props:
                body.setdefault("text", "Welcome to SandBase.")
            return body
        # These schemas omit required even though the operation needs source media.
        if not schema.get("required"):
            name = rec.get("name")
            if name == "google/gemini-omni-flash/1.2/upscale" and "video" in props:
                return {"video": "<video>"}
            if name == "mureka/song/transcribe" and "audio" in props:
                return {"audio": "<audio>"}
            if name == "sandbase-ai/cat-vton":
                fields = ("human_image_url", "garment_image_url")
                if all(key in props for key in fields):
                    return {key: sample_value(key, props[key], rec, {}) for key in fields}
    elif examples and (examples[0]["input"] or rec.get("type") != "api"):
        body = dict(examples[0]["input"])
        return api_example(rec, body, schema) if rec.get("type") == "api" else body
    documented = documented_body(rec)
    if rec.get("name") == "google-flights/search" and documented.get("type") == "2":
        # The default is round trip, which also requires a return date.
        if set(schema.get("required") or []) <= documented.keys() <= props.keys() and all(
            usable_example(v, props[k]) for k, v in documented.items()
        ):
            return documented
    # The markets docs also show a response-only "active" flag. Use a bounded list request.
    if rec.get("name") == "polymarket/markets" and documented == {"limit": 1, "active": True} and "active" not in props:
        documented = {"limit": 1}
    # Alternative fields may be individually optional but jointly necessary.
    # Keep the documented combination intact or fall back to the required fields.
    # Coordinates alone do not specify which weather measurements to request.
    required = set(schema.get("required") or [])
    weather_example = (
        (rec.get("name") or "").startswith("open-meteo/")
        and required <= documented.keys() <= props.keys()
        and bool({"current", "hourly", "daily"} & documented.keys())
    )
    if rec.get("type") == "api" and documented and (not required or weather_example):
        if all(usable_example(value, props.get(key) or {}) for key, value in documented.items()):
            return documented
    if not schema.get("required"):
        if rec.get("name") == "channel3/search" and props.get("query", {}).get("example"):
            return {"query": props["query"]["example"]}
        if rec.get("name") == "google-maps/reviews" and "place_id" in props:
            return {"place_id": "<place_id>"}
    return {k: sample_value(k, props.get(k) or {}, rec, documented) for k in schema.get("required") or []}


def go_literal(v, indent: int = 1) -> str:
    pad = "\t" * indent
    if isinstance(v, dict):
        if not v:
            return "map[string]any{}"
        items = ",\n".join(f"{pad}\t{json.dumps(k)}: {go_literal(x, indent + 1)}" for k, x in v.items())
        return "map[string]any{\n" + items + ",\n" + pad + "}"
    if isinstance(v, list):
        return "[]any{" + ", ".join(go_literal(x, indent) for x in v) + "}"
    if v is None:
        return "nil"
    if isinstance(v, bool):
        return "true" if v else "false"
    return json.dumps(v, ensure_ascii=False)


def go_example(call: str, *, decode_into_result: bool = False) -> list[str]:
    return [
        "**Go** · [Set up the Go module](../../sdk/go) and save as `main.go`. Run with `go run .`.", "", "```go",
        "package main", "", "import (", '\t"context"', '\t"encoding/json"', '\t"log"', '\t"os"', '\t"time"', "",
        '\tsandbase "github.com/sandbaseai/sandbase/sdk/go"', ")", "", "func main() {",
        '\tc, err := sandbase.NewClient("")', "\tif err != nil {", "\t\tlog.Fatal(err)", "\t}",
        "\tctx, cancel := context.WithTimeout(context.Background(), 15*time.Minute)", "\tdefer cancel()",
        *(["\tvar result map[string]any", "\terr = " + call] if decode_into_result else
          ["\tresult, err := " + call.replace("\n", "\n\t")]),
        "\tif err != nil {", "\t\tlog.Fatal(err)", "\t}",
        "\tif err := json.NewEncoder(os.Stdout).Encode(result); err != nil {", "\t\tlog.Fatal(err)", "\t}", "}", "```", "",
    ]


TRAVEL_SEARCHES = {"google-flights/search", "naver/flights", "skyscanner/flights", "omio/search"}


def travel_date(body: dict) -> str:
    if body.get("model") in TRAVEL_SEARCHES and "return_date" not in body:
        value = body.get("outbound_date")
        if isinstance(value, str) and re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
            return value
    return ""


def curl_lines(route: str, body: dict, *, platform: bool = False) -> list[str]:
    day = travel_date(body)
    # Preserve the quoting conventions used by the two generated page types.
    if platform:
        payload = shlex.quote(json.dumps(body, ensure_ascii=False))
    else:
        payload = json.dumps(body, ensure_ascii=False).replace("'", "'\\''")
        payload = f"'{payload}'"
    setup = []
    if day:
        setup = ["outbound=$(date -ud '+14 days' +%F 2>/dev/null || date -u -v+14d +%F) &&"]
        payload = payload.replace(f'"outbound_date": "{day}"', '"outbound_date": "\'"$outbound"\'"')
    return [
        *setup,
        f"curl https://api.sandbase.ai/v1/{route} \\",
        "  -H \"Authorization: Bearer $SANDBASE_API_KEY\" -H 'Content-Type: application/json' \\",
        f"  -d {payload}",
    ]


def snippets_run(name: str, body: dict) -> list[str]:
    body = dict(body)
    notes = []
    for field, source in (("property_token", "Google Hotels properties"), ("rank_key", "Dianping shop details")):
        if field in body and isinstance(body[field], str) and body[field]:
            body[field] = f"<{field}>"
            notes.extend([f"Replace `<{field}>` with the `{field}` from {source} before running these examples.", ""])
    params = {k: v for k, v in body.items() if k != "model"}
    placeholders = [k for k, v in params.items() if v == f"<{k}>" or v == [f"<{k}>"]]
    if "cookie" in placeholders:
        notes.extend(["**Private session data required.** This request sends an account cookie to the API. "
                      "Keep real cookies out of saved examples, shell history, chats and issues. "
                      "Skip this call if you only want to inspect the schema.", ""])
    elif name == "google/gemini-omni-flash/1.2/upscale" and "video" in placeholders:
        notes.extend(["Replace `<video>` with a video URL accessible to the service. Use a clip of at most "
                      "15 seconds. The default target is 1080p. Choose a target above the source resolution.", ""])
    elif name == "mureka/song/transcribe" and "audio" in placeholders:
        notes.extend(["Replace `<audio>` with a URL for an MP3, WAV or M4A recording you own or have permission "
                      "to transcribe (10 seconds to 10 minutes, up to 100 MB). To use `song_id` or `upload_audio_id` "
                      "instead, remove `audio`. Supply exactly one source.", ""])
    elif name == "google-maps/contributor-reviews" and "contributor_id" in placeholders:
        notes.extend(["Replace `<contributor_id>` with the 10–32 digits from the Google Maps contributor URL. "
                      "Keep the quotes and omit the rest of the URL.", ""])
    elif name == "douyin/web/all-sec-user-id" and "body" in placeholders:
        notes.extend(["Replace `<body>` with a public Douyin profile URL. Keep the array brackets even for one profile.", ""])
    elif name == "google-maps/reviews" and "place_id" in placeholders:
        notes.extend(["Replace `<place_id>` with the Google place ID from a [Maps search result](search.md#call-it). "
                      "If using a hexadecimal `data_id` instead, replace the entire `place_id` field.", ""])
    elif name == "tripadvisor/place" and "place_id" in placeholders:
        notes.extend(["Replace `<place_id>` with a positive place ID from a [Tripadvisor search result](search.md#call-it). "
                      "Keep the digits in quotes and omit any leading zeros.", ""])
    elif name == "youtube/web-v2/video-captions-result" and "job_id" in placeholders:
        notes.extend(["Replace `<job_id>` with the job ID from [caption extraction](video-captions.md#call-it). "
                      "Use the returned letters, digits, underscores and hyphens. Do not include the angle brackets.", ""])
    elif placeholders and not notes:
        fields = ", ".join(f"`<{k}>`" for k in placeholders)
        notes.extend([f"Replace {fields} with your own values before running any example. "
                      "Keep the surrounding JSON structure.", ""])
    if name in ("akta/news-by-id", "opoint/search-by-ids"):
        notes.extend(["Replace the example numbers with actual IDs. Keep them as JSON integers without quotes.", ""])

    py_params = repr(params)
    ts_params = json.dumps(params, ensure_ascii=False, indent=2)
    go_params = go_literal(params, 0).replace("map[string]any{", "sandbase.Params{", 1)
    day = travel_date(body)
    imports = []
    if day:
        notes.extend(["These examples search one way, 14 days from today (UTC). "
                      "For another departure, set `outbound_date` to a future `YYYY-MM-DD` date.", ""])
        imports = ["from datetime import datetime, timedelta, timezone"]
        py_params = py_params.replace(f"'outbound_date': '{day}'", "'outbound_date': (datetime.now(timezone.utc) + timedelta(days=14)).date().isoformat()")
        key = f'"outbound_date": "{day}"'
        ts_params = ts_params.replace(key, '"outbound_date": new Date(Date.now() + 14 * 86400000).toISOString().slice(0, 10)')
        go_params = go_params.replace(key, '"outbound_date": time.Now().UTC().AddDate(0, 0, 14).Format("2006-01-02")')
    return [
        *notes,
        "**curl**", "", "```bash",
        *curl_lines("run", body), "```", "",
        "**Python** ([sdk/python](../../sdk/python))", "", "```python",
        *imports, "from sandbase import SandBase", "",
        f"result = SandBase().run({name!r}, {py_params})", 'print(result["output"] if result.get("output") is not None else result.get("outputs", result))', "```", "",
        "**TypeScript / JavaScript** · [Build the SDK](../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.",
        "", "```js", 'import { SandBase } from "./dist/index.js";', "",
        f"const result = await new SandBase().run({json.dumps(name)}, {ts_params});",
        "console.log(result.output ?? result.outputs ?? result);", "```", "",
        *go_example(f"c.Run(ctx, {json.dumps(name)}, {go_params})"),
    ]


def snippets_llm(name: str) -> list[str]:
    msg = [{"role": "user", "content": "Hello"}]
    return [
        "OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. "
        "Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.", "",
        "**curl**", "", "```bash", "curl https://api.sandbase.ai/v1/chat/completions \\",
        "  -H \"Authorization: Bearer $SANDBASE_API_KEY\" -H 'Content-Type: application/json' \\",
        f"  -d '{json.dumps({'model': name, 'messages': msg})}'", "```", "",
        "**Python** · Install with `python3 -m pip install openai`.", "", "```python", "import os", "from openai import OpenAI", "",
        "client = OpenAI(base_url=\"https://api.sandbase.ai/v1\", api_key=os.environ[\"SANDBASE_API_KEY\"])",
        f"resp = client.chat.completions.create(model={name!r}, messages=[{{\"role\": \"user\", \"content\": \"Hello\"}}])",
        "print(resp.choices[0].message.content)", "```", "",
        "**TypeScript / JavaScript** · Install with `npm install openai` and save as `example.mjs`.", "", "```js", "import OpenAI from \"openai\";", "",
        "const client = new OpenAI({ baseURL: \"https://api.sandbase.ai/v1\", apiKey: process.env.SANDBASE_API_KEY });",
        f"const resp = await client.chat.completions.create({{ model: {json.dumps(name)}, messages: [{{ role: \"user\", content: \"Hello\" }}] }});",
        "console.log(resp.choices[0].message.content);", "```", "",
        *go_example(f'c.Chat(ctx, {json.dumps(name)}, []map[string]any{{{{"role": "user", "content": "Hello"}}}}, nil)'),
    ]


TYPE_NOUN = {"llm": "LLM", "image": "image generation model", "video": "video generation model",
             "audio": "audio model", "embedding": "embedding model", "api": "data API"}


def price_line(p: dict, kind: str = "", *, show_quota: bool = True) -> str:
    m = p.get("model")
    if m == "per_call":
        return f"${p['per_call']} per call" + (" (free daily quota)" if show_quota and p.get("free_quota") else "")
    if m == "free":
        return "free"
    if m == "per_token":
        t = p.get("per_million_tokens", {})
        if kind == "embedding" and t.get("output") == 0:
            return f"${t.get('input')} per 1M input tokens"
        return f"${t.get('input')} input / ${t.get('output')} output per 1M tokens"
    if m == "formula" and constant_run_price(p) is not None:
        return f"${constant_run_price(p)} per run"
    rows = [r["usd"] for r in p.get("price_examples", []) if r.get("usd") is not None]
    if rows:
        lo, hi = min(rows), max(rows)
        if lo == hi:
            return f"${lo} per run in this example (actual price may vary)"
        return f"${lo}–${hi} per run in these examples (actual price may fall outside this range)"
    if p.get("reference_price") is not None:
        return f"variable (reference: ${p['reference_price']})"
    return ""


def linked_price(name: str, label: str, pricing: dict) -> str:
    """Use the same read-only CLI shortcuts in both catalog tables."""
    model_query = "?model=" + quote(name, safe="")
    ps = f"[{label or 'Check price'}](https://sandbaseai.github.io/cli/{model_query}#inspect)"
    if pricing.get("free_quota"):
        ps += f" · [Free quota](https://sandbaseai.github.io/cli/api-quota/{model_query})"
    return ps


def slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", (text or "").lower()).strip("-") or "other"


WINDOWS_SAFE_CHARS = frozenset("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789._-")
WINDOWS_RESERVED_NAMES = {
    "CON", "PRN", "AUX", "NUL",
    *(f"COM{i}" for i in range(1, 10)),
    *(f"LPT{i}" for i in range(1, 10)),
}


def safe_model_component(component: str) -> str:
    """Encode one model ID path component so it is safe and reversible on Windows."""
    if not component or component in (".", ".."):
        raise ValueError(f"invalid empty or relative model path component: {component!r}")

    def encode(char: str) -> str:
        if char in WINDOWS_SAFE_CHARS:
            return char
        return "".join(f"~{byte:02X}" for byte in char.encode("utf-8"))

    mapped = [encode(char) for char in component]
    if component.endswith("."):
        mapped[-1] = "~2E"
    if component.split(".", 1)[0].upper() in WINDOWS_RESERVED_NAMES:
        mapped[0] = "".join(f"~{byte:02X}" for byte in component[0].encode("utf-8"))
    return "".join(mapped)


def model_file_stem(name: str) -> str:
    """Return a stable filesystem stem while leaving the public model ID untouched."""
    parts = name.split("/")
    if any(not part for part in parts):
        raise ValueError(f"invalid model ID path: {name!r}")
    return "/".join(safe_model_component(part) for part in parts)


def model_file_stems(names: Iterable[str]) -> dict[str, str]:
    """Map model IDs to stems and reject collisions on case-insensitive filesystems."""
    stems: dict[str, str] = {}
    owners: dict[str, str] = {}
    for name in sorted(names):
        stem = model_file_stem(name)
        key = stem.casefold()
        if key in owners and owners[key] != name:
            raise ValueError(
                f"model IDs {owners[key]!r} and {name!r} map to the same Windows path {stem!r}"
            )
        owners[key] = name
        stems[name] = stem
    return stems


def catalog_record_path(name: str) -> str:
    return f"catalog/models/{model_file_stem(name)}.json"


def platform_stems(vendors: Iterable[str]) -> dict[str, str]:
    """Preserve existing links when vendor spelling variants share a slug."""
    legacy = {"Minimax", "sandbase-ai", "stability-ai"}
    names = sorted(set(vendors), key=lambda v: (v not in legacy, v))
    reserved = {slug(v) for v in names}
    used = {"readme", *(n.lower() for n in WINDOWS_RESERVED_NAMES)}
    result = {}
    for vendor in names:
        base = candidate = slug(vendor)
        suffix = 2
        while candidate in used or (candidate != base and candidate in reserved):
            candidate = f"{base}-{suffix}"
            suffix += 1
        result[vendor] = candidate
        used.add(candidate)
    return result


def platform_body(rec: dict) -> tuple[str, dict]:
    if rec["type"] == "llm":
        route, params = "chat/completions", {"messages": [{"role": "user", "content": "Hello"}]}
    elif rec["type"] == "embedding":
        route, params = "embeddings", {"input": "hello"}
    else:
        route, params = "run", sample_body(rec)
    body = {"model": rec["name"], **{k: v for k, v in params.items() if k != "model"}}
    return route, body


def platform_category(kind: str) -> str:
    label = BROWSE_TYPES.get(kind, kind)
    return label[:1].upper() + label[1:]


def write_platform_pages(records: dict[str, dict], generated_at: str) -> int:
    """One landing page per vendor/platform, e.g. docs/platforms/tiktok.md (long-tail search: "TikTok API")."""
    groups: dict[str, list[dict]] = defaultdict(list)
    for r in records.values():
        groups[r.get("vendor") or "Other"].append(r)
    stems = platform_stems(groups)
    base = OUT / "docs" / "platforms"
    shutil.rmtree(base, ignore_errors=True)
    base.mkdir(parents=True)
    cfg = json.loads((ROOT / "config/categories.json").read_text(encoding="utf-8"))
    categories = readme_categories([r for r in records.values() if r["type"] == "api"], cfg)
    category_by_vendor = {vendor: cat for cat, counts in categories.items() for vendor in counts}
    spellings = defaultdict(list)
    for vendor in sorted(groups):
        spellings[vendor.casefold()].append(vendor)
    sections = defaultdict(list)
    mixed_providers = []
    for vendor, recs in sorted(groups.items(), key=lambda kv: (-len(kv[1]), kv[0].lower())):
        recs.sort(key=lambda r: r["name"])
        types = sorted({TYPE_NOUN.get(r["type"], r["type"]) for r in recs})
        is_data = all(r["type"] == "api" for r in recs)
        heading = f"{vendor} API" if is_data else f"{vendor} models API"
        by_kind = defaultdict(list)
        for rec in recs:
            by_kind[rec["type"]].append(rec)
        # Keep the quick start tied to the first callable row after grouping.
        available = [r for group in by_kind.values() for r in group if not planned_model(r)]
        if len(by_kind) > 1:
            data_count = len(by_kind.get("api", []))
            subject = "models and data APIs" if data_count else "models"
            lines = [f"# {vendor} {subject} on SandBase · Pricing and examples", ""]
            if data_count:
                api_label = "data API" if data_count == 1 else "data APIs"
                model_count = len(recs) - data_count
                model_label = "model" if model_count == 1 else "models"
                lines += [f"{model_count} {model_label} · {data_count} {api_label}", ""]
            if len(available) < len(recs):
                lines += [f"{len(available)} available · {len(recs) - len(available)} coming soon", "",
                          "Upcoming listings cannot be called yet. Category counts include these listings.", ""]
            lines += ["Choose a category, then open an ID for pricing, inputs and code examples.", ""]
            types = []
            first_model = next(kind for kind in by_kind if kind != "api")
            for kind, group in by_kind.items():
                label = platform_category(kind)
                anchor = label.lower().replace(" ", "-")
                if data_count and kind == first_model:
                    mixed_providers.append(f"[{md_escape(vendor)}]({stems[vendor]}.md#{anchor})")
                title = f"{label} ({len(group)})"
                lines.append(f"- [{title}](#{anchor})")
                types.append(f"[{title}]({stems[vendor]}.md#{anchor})")
            if available:
                lines.append("- [Quick start](#quick-start)")
            lines.append("")
        elif len(available) < len(recs):
            lines = [f"# {heading}: availability and pricing", "",
                     f"{len(available)} available · {len(recs) - len(available)} coming soon", "",
                     "Upcoming listings cannot be called yet. Open a listing to check its status.", ""]
        else:
            lines = [f"# {heading}: {len(recs)} endpoints with pricing and code examples", "",
                     f"Call {len(recs)} {vendor} {'endpoints' if is_data else 'models'} through SandBase with one API key: "
                     "no separate account, one balance, the same request format for every endpoint. "
                     "Each page has the input schema, the price and curl / Python / TypeScript / Go examples.", ""]
        variants = [f"[{md_escape(other)} ({len(groups[other])})]({stems[other]}.md)"
                    for other in spellings[vendor.casefold()] if other != vendor]
        if variants:
            lines += ["Also listed under · 更多同名条目 · " + " · ".join(variants), ""]
        # The display name can span multiple ID prefixes or share one with another platform.
        query = f'platform:"{vendor}"'
        search_route = "catalog/#filters=q=" + quote(query, safe="")
        search = "https://sandbaseai.github.io/cli/" + search_route
        searchable = '"' not in vendor and len(query.encode("utf-16-le")) <= 512
        if searchable and len(recs) > 15:
            lines += [f"[Search {md_escape(vendor)} in the CLI catalog]({search}) · "
                      "Add keywords or filter by type and price. No API key required.", ""]
        eligible = sum(r["type"] == "api" and bool(r["pricing"].get("free_quota")) for r in available)
        if eligible:
            lines += [f"[View {eligible} {'endpoint' if eligible == 1 else 'endpoints'} with a shared daily allowance]"
                      f"(../browse/free-quota.md#quota-{stems[vendor]}) · "
                      "[Check remaining calls](https://sandbaseai.github.io/cli/api-quota/)", ""]
        for kind, group in by_kind.items():
            if len(by_kind) > 1:
                label = platform_category(kind)
                if lines[-1]:
                    lines.append("")
                lines += [f"## {label}", ""]
            lines += ["| Endpoint | What it does | Price · check with CLI |", "|---|---|---|"]
            for r in group:
                if planned_model(r):
                    price = "**Coming soon**"
                else:
                    label = price_line(r["pricing"], r["type"], show_quota=False)
                    price = linked_price(r["name"], md_escape(label), r["pricing"])
                lines.append(f"| [`{r['name']}`](../models/{model_file_stem(r['name'])}.md) | {md_escape(short(r.get('description', ''), 140))} | "
                             f"{price} |")
        if available:
            route, request = platform_body(available[0])
            example = available[0]["name"]
            preview = "https://sandbaseai.github.io/cli/catalog/#filters=q=" + quote(example, safe="")
            lines += ["", "## Quick start", "",
                      f"[Preview `{example}` and its catalog price]({preview}) without an API key or a model call.", "",
                      "The curl command below sends a live request and may incur charges.", "",
                      "```bash", *curl_lines(route, request, platform=True), "```", "",
                      "[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).", ""]
        else:
            lines += ["", "Back to [all platforms](README.md).", ""]
        (base / f"{stems[vendor]}.md").write_text("\n".join(lines), encoding="utf-8")
        count = str(len(recs))
        if searchable:
            count = (f"[Search {len(recs)}]({search}) · "
                     f"[中文搜索](https://sandbaseai.github.io/cli/zh/{search_route})")
        if eligible:
            count += f" · [{eligible} quota-eligible](../browse/free-quota.md#quota-{stems[vendor]})"
        category = category_by_vendor.get(vendor, "models")
        sections[category].append(f"| [{md_escape(vendor)}]({stems[vendor]}.md) | {count} | {', '.join(types)} |")
    labels = {**cfg["labels"], "models": ["Model-only providers", "仅提供模型的平台"]}
    order = [cat for cat in [*cfg["order"], "models"] if sections[cat]]
    index = ["# Platforms", "", f"{len(groups):,} platforms and model makers in the SandBase catalog. Counts include upcoming listings.", "",
             "Select a platform for pricing and examples, or [search by task](https://sandbaseai.github.io/cli/catalog/) across all platforms.", "",
             "点击平台名称查看价格和示例，或[按任务搜索所有平台](https://sandbaseai.github.io/cli/zh/catalog/)。数量包含即将上线的条目。", "",
             "[Browse data APIs with a shared daily allowance](../browse/free-quota.md)", ""]
    if mixed_providers:
        if sections["models"]:
            mixed_providers.append(f"[{len(sections['models'])} more · 其他模型提供商](#category-models)")
        index += ["**AI model providers · 模型提供商** · " + " · ".join(mixed_providers), ""]
    index += ["| Category | Platforms |", "|---|---:|"]
    for cat in order:
        index.append(f"| [{' · '.join(labels[cat])}](#category-{cat}) | {len(sections[cat]):,} |")
    for cat in order:
        index += ["", f'<a name="category-{cat}"></a>', "", f"## {' · '.join(labels[cat])}", "",
                  "[Back to categories · 返回分类](#platforms)", "",
                  "| Platform | Search catalog | Types |", "|---|---|---|", *sections[cat]]
    (base / "README.md").write_text("\n".join(index) + "\n", encoding="utf-8")
    return len(groups)


FREE_CHAT_SECTIONS = {
    "deepseek/deepseek-v4.1-flash:free": "flash",
    "deepseek/deepseek-v4.1-flash-1214:free": "flash-1214",
}


def localize_catalog_links(markdown: str, source: str, stems: dict[str, str]) -> str:
    """Resolve store links and related model IDs without changing fenced examples."""
    if "](/" not in markdown and "### Also on SandBase" not in markdown:
        return markdown
    folder = posixpath.dirname(stems[source]) or "."

    def replace(match):
        label, section, path = match.groups()
        if section == "reference" and source.startswith("coingecko/"):
            if path == "simple-supported-currencies":
                path = "simple-supported-vs-currencies"
            path = "coingecko/" + path
        elif section == "models" and path == "magi-2":
            path = "sandai/magi-2"
        elif section not in {"models", "apis"}:
            return label
        if path not in stems:
            return label
        target = posixpath.relpath(stems[path] + ".md", folder)
        return f"[{label}]({target})"

    def related_link(match):
        name = match.group(1)
        if name == source or name not in stems:
            return match.group()
        target = posixpath.relpath(stems[name] + ".md", folder)
        return f"[`{name}`]({target})"

    related = False
    lines = markdown.splitlines(keepends=True)
    fence = ""
    for i, line in enumerate(lines):
        if fence:
            if line.strip().rstrip(fence[0]) == "" and len(line.strip()) >= len(fence):
                fence = ""
            continue
        opening = re.match(r"^ *(`{3,}|~{3,})", line)
        if opening:
            fence = opening.group(1)
            continue
        if line.startswith("#") or line.strip() == "---":
            related = line.strip() == "### Also on SandBase"
        elif related and "[" not in line and not line.startswith(("    ", "\t")):
            lines[i] = re.sub(r"`([^`\s]+)`", related_link, line)
        if "](/" in line:
            # One provider table truncates the final character and closing parenthesis.
            if source == "coingecko/simple-token-price":
                line = line.replace("](/reference/simple-supported-currencie |", "](/reference/simple-supported-currencies) |")
            lines[i] = re.sub(r"\[([^\[\]\n]+)\]\(/(apis|models|reference|guides)/([^\s)]+)\)", replace, line)
    return "".join(lines)


def format_table_patterns(markdown: str, schema: dict) -> str:
    """Keep character classes followed by groups from becoming Markdown links."""
    if "Pattern: ^" not in markdown:
        return markdown
    replacements = {}
    for key, prop in (schema.get("properties") or {}).items():
        if not isinstance(prop, dict):
            continue
        desc = prop.get("description") or ""
        _, sep, pattern = desc.partition("Pattern: ")
        if not sep or "](" not in pattern or "`" in pattern or not pattern.endswith("$."):
            continue
        literal = "Pattern: `" + md_escape(pattern[:-1]) + "`."
        # The summary may truncate the pattern. Imported tables may use /
        # for alternation. Only replace exact renderings of this schema field.
        variants = {"Pattern: " + md_escape(pattern), "Pattern: " + pattern.replace("|", "/")}
        abbreviated = short(desc, 220).partition("Pattern: ")[2]
        if abbreviated.endswith("…"):
            variants.add("Pattern: " + md_escape(abbreviated))
        replacements[key] = (variants, literal)
    if not replacements:
        return markdown
    lines = markdown.splitlines(keepends=True)
    fenced = False
    for i, line in enumerate(lines):
        if line.lstrip().startswith("```"):
            fenced = not fenced
        elif not fenced and line.startswith("| `"):
            key = line[3:].partition("` |")[0]
            if key in replacements:
                variants, literal = replacements[key]
                for variant in variants:
                    lines[i] = lines[i].replace(variant, literal)
    return "".join(lines)


def model_title(rec):
    label = rec["display_name"]
    return label if label.lower().endswith(" api") else label + " API"


def title_key(rec):
    return (" ".join(model_title(rec).casefold().split()), rec.get("status") == "coming_soon")


def render_md(rec: dict, platform: str, *, distinguish=False) -> str:
    n = rec["name"]
    p = rec["pricing"]
    kind = TYPE_NOUN.get(rec["type"], "API")
    title = model_title(rec) + (f" ({n})" if distinguish else "")
    if rec.get("status") == "coming_soon":
        record_path = catalog_record_path(n)
        lines = [f"# {title}: availability", "",
                 f"`{n}` · {kind} · {rec.get('vendor') or ''}", "",
                 "**Coming soon.** This catalog snapshot lists the model as unavailable for calls.", "",
                 f"[Platform directory](../../docs/platforms/{platform}.md) · "
                 f"[Browse by type](../../docs/INDEX.md#{slug(rec['type'])}) · "
                 f"[Check current status with the CLI](https://sandbaseai.github.io/cli/?model={quote(n, safe='')}#inspect)", ""]
        if rec.get("description"):
            lines += [rec["description"], ""]
        planned = [tag for tag in rec.get("tags", []) if tag != "coming-soon"]
        if planned:
            lines += ["Planned capabilities: " + ", ".join(f"`{tag}`" for tag in planned), ""]
        lines += ["---", f"Machine-readable: [`{record_path}`](../../{record_path}) · Store page: {rec['page_url']}", ""]
        return "\n".join(lines)
    lines = [f"# {title}: pricing, parameters and code examples", "",
             f"`{n}` · {kind} · {rec.get('vendor') or ''} · callable with one SandBase API key "
             f"from curl, Python, TypeScript and Go.", ""]
    lines += [
        f"[Platform directory](../../docs/platforms/{platform}.md) · "
        f"[Browse by type](../../docs/INDEX.md#{slug(rec['type'])}) · "
        f"[Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model={quote(n, safe='')}#inspect)", "",
    ]
    summary = price_line(rec["pricing"], rec["type"])
    tiers = model_text_rates(rec)
    if len(tiers) > 1:
        summary = "Base tier · " + summary + " · see input thresholds below"
    if summary:
        lines += [f"**Price:** {summary} · **Modes:** {', '.join(rec.get('modes') or ['sync'])}", ""]
    if n.endswith(":free"):
        lines += ["**Free model eligibility.** Keep the exact `:free` suffix. Removing it can select a paid model. "
                  "Check workspace eligibility and usage limits before calling.", ""]
        section = FREE_CHAT_SECTIONS.get(n)
        if section:
            lines += [f"[Preview offline and troubleshoot HTTP 402](../../docs/guides/free-chat.md#{section}) · "
                      f"[离线预览与 HTTP 402 排查](../../docs/guides/free-chat.zh-CN.md#{section})", ""]
        else:
            lookup = "free-models/?model=" + quote(n, safe="") + "#http-402"
            lines += [f"[Check pricing and troubleshoot HTTP 402](https://sandbaseai.github.io/cli/{lookup}) · "
                      f"[核对价格与排查 HTTP 402](https://sandbaseai.github.io/cli/zh/{lookup})", ""]
    if rec.get("description"):
        lines += [rec["description"], ""]
    lines += ["## Pricing", ""]
    m = p.get("model")
    if m == "per_call":
        lines.append(f"- **${p['per_call']} per call** (USD)")
    elif m == "free":
        lines.append("- **Free**")
    elif m == "per_token":
        t = p["per_million_tokens"]
        if tiers:
            query = f"?model={quote(n, safe='')}&input=1000&output=200"
            lines += [f"[Estimate text cost](https://sandbaseai.github.io/cli/text-cost/{query}) · "
                      f"[估算文本费用](https://sandbaseai.github.io/cli/zh/text-cost/{query})", ""]
        if len(tiers) > 1:
            lines += ["For uncached text, the input length selects one rate for the entire request.", "",
                      "| Input tokens from (inclusive) | USD per 1M input tokens | USD per 1M output tokens |",
                      "|---:|---:|---:|", *(f"| {start:,} | {inp} | {out} |" for start, inp, out in tiers), ""]
        elif rec["type"] == "embedding" and t.get("output") == 0:
            lines.append(f"- **${t.get('input')}** per 1M input tokens (USD). Only input tokens are billed.")
        else:
            lines.append(f"- Input **${t.get('input')}** / output **${t.get('output')}** per 1M tokens (USD)")
        for k in ("reasoning", "cache_read_multiplier", "cache_write_multiplier", "cache_write_1h_multiplier"):
            if k in t:
                lines.append(f"- {k.replace('_', ' ')}: {t[k]}")
    elif m == "usage_based":
        lines.append(f"- Usage-based. {p.get('note', '')} Reference: **${p.get('reference_price')}**")
    elif m == "formula" and constant_run_price(p) is not None:
        lines.append(f"- **${constant_run_price(p)} per run** (USD)")
        lines.append(f"- Formula: `{p['formula']}`")
    elif m == "formula":
        lines.append(f"- Depends on parameters ({', '.join(f'`{v}`' for v in p.get('formula_variables', []))}).")
        if p.get("price_examples"):
            lines += ["", "| parameters | USD |", "|---|---|"]
            for r in p["price_examples"][:24]:
                ps = ", ".join(f"{k}={json.dumps(v, ensure_ascii=False)}" for k, v in r["params"].items()) or "defaults"
                lines.append(f"| {md_escape(ps)} | {r['usd']}{' *' if r.get('estimate') else ''} |")
            if any(r.get("estimate") for r in p["price_examples"]):
                lines += ["", "\\* estimate: assumes output duration equals requested duration."]
        lines += ["", f"Formula: `{p['formula']}`" if len(p["formula"]) < 400 else "Formula: see the JSON record."]
    else:
        lines.append("- Price not published.")
    query = "?model=" + quote(n, safe="")
    if p.get("free_quota"):
        lines.append(f"- Free quota: {p['free_quota'].get('daily_calls_per_org')} calls/day per organization (shared across free-quota APIs).")
        lines += ["", f"[Check eligibility and remaining calls](https://sandbaseai.github.io/cli/api-quota/{query}) · "
                      f"[查询适用条件和剩余额度](https://sandbaseai.github.io/cli/zh/api-quota/{query})"]
    if n == "exa/search":
        lines += ["", f"[Preview Exa Search input JSON without signing in](https://sandbaseai.github.io/cli/{query}#preview). "
                      "The preview stays in your browser and does not run a search."]
    lines += ["", "## Call it", "",
              f"[Set your API key](https://sandbaseai.github.io/cli/api-key/{query}#format) and "
              f"[check authentication](https://sandbaseai.github.io/cli/api-key/{query}#sdk) first. "
              "Choose one example. Live calls may use quota or credits.", ""]
    rules = input_rules(rec.get("input_schema") or {})
    if rules:
        lines += ["**Input combinations**", ""] + ["- " + rule["en"] for rule in rules] + [""]
    if rec["type"] == "llm":
        lines += snippets_llm(n)
        if rec.get("capabilities"):
            lines += ["", "Capabilities: " + ", ".join(f"`{c}`" for c in rec["capabilities"])]
    elif rec["type"] == "embedding":
        payload = {"model": n, "input": "hello"}
        lines += ["Send text in `input`. Read the first vector at `data[0].embedding`.", "",
                  "**curl**", "", "```bash", "curl https://api.sandbase.ai/v1/embeddings \\",
                  "  -H \"Authorization: Bearer $SANDBASE_API_KEY\" -H 'Content-Type: application/json' \\",
                  f"  -d '{json.dumps(payload)}'", "```", "",
                  "**Python** ([sdk/python](../../sdk/python))", "", "```python",
                  "from sandbase import SandBase", "",
                  f'result = SandBase().request("POST", "/v1/embeddings", {payload!r})',
                  'print(result["data"][0]["embedding"])', "```", "",
                  "**TypeScript / JavaScript** · [Build the SDK](../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.",
                  "", "```js", 'import { SandBase } from "./dist/index.js";', "",
                  f'const result = await new SandBase().request("POST", "/v1/embeddings", {json.dumps(payload)});',
                  "console.log(result.data[0].embedding);", "```", "",
                  *go_example(f'c.Do(ctx, "POST", "/v1/embeddings", sandbase.Params{{"model": {json.dumps(n)}, "input": "hello"}}, &result)',
                              decode_into_result=True)]
    else:
        body = {"model": n, **sample_body(rec)}
        lines += [f"Modes: {', '.join(rec['modes'])} (default `{rec['default_mode']}`). Only pass `mode` values listed here. "
                  "The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.", ""]
        if n == "exa/contents":
            lines += ["Pass one or more URLs or result IDs in `ids`, even for a single page. "
                      "To find URLs first, use [Exa Search](search.md#call-it) and copy `results[].url`. "
                      "Set `text` to true for full text or `highlights` to true for excerpts.", ""]
        elif n == "exa/answer":
            lines += ["Ask a question in `query`. For ranked links use [Exa Search](search.md#call-it). "
                      "For the text of a known page use [Exa Contents](contents.md#call-it).", ""]
        if n == "alibaba-com/image-search":
            lines += ["Use either `image_url` (a public JPG or PNG up to 5 MB) or `url` "
                      "(an Alibaba.com product link). Send exactly one.", ""]
        elif n == "channel3/image-search":
            lines += ["Use a public product image URL in `image_url`. Include it on every page, "
                      "even when using `page_token`.", ""]
        lines += snippets_run(n, body)
        if "async" in rec["modes"]:
            lines += ["With plain HTTP, async runs return `{\"id\", \"status\": \"pending\"}`. Poll until `completed` or `failed`:", "",
                      "```bash", "curl https://api.sandbase.ai/v1/run/$RUN_ID -H \"Authorization: Bearer $SANDBASE_API_KEY\"", "```", ""]
        if rec["type"] == "api":
            lines += [f"Same call via the path form: `POST /v1/api/{n}` with the body above minus `model`.", ""]
        rows = param_rows(rec.get("input_schema") or {})
        if rows:
            lines += ["## Parameters", "", "| name | type | required | description |", "|---|---|---|---|", *rows, ""]
    if rec.get("readme"):
        body = re.sub(r"^# .*\n+", "", rec["readme"].strip(), count=1)
        lines += ["## Details", "", re.sub(r"^(#{1,5}) ", r"#\1 ", body, flags=re.M), ""]
    record_path = catalog_record_path(n)
    lines += ["---", f"Machine-readable: [`{record_path}`](../../{record_path}) · Store page: {rec['page_url']}", ""]
    return format_table_patterns("\n".join(lines), rec.get("input_schema") or {})


# --------------------------------------------------------------------------- openapi

RUN_RESPONSE = {
    "type": "object",
    "required": ["id", "status", "model"],
    "properties": {
        "id": {"type": "string"},
        "model": {"type": "string"},
        "status": {"type": "string", "enum": ["pending", "processing", "completed", "failed", "cancelled"]},
        "output": {"description": "Primary structured result (sync responses)."},
        "outputs": {"type": "array", "items": {"type": "object"},
                    "description": "Result items: media items carry `url`; data APIs carry `data`."},
        "error": {"description": "Present when status is failed.", "oneOf": [
            {"type": "string"},
            {"type": "object", "properties": {"type": {"type": "string"}, "message": {"type": "string"}}},
        ]},
    },
}


def build_openapi(records: dict[str, dict], generated_at: str) -> dict:
    schemas: dict = {"RunResponse": RUN_RESPONSE,
                     "Error": {"type": "object", "properties": {"error": {"type": "object"}}}}
    one_of, mapping, paths = [], {}, {}
    for name, rec in sorted(records.items()):
        if rec["type"] in ("llm", "embedding"):
            continue
        comp = safe_component(name)
        inp = copy.deepcopy(rec.get("input_schema") or {"type": "object"})
        run_schema = {"allOf": [{"type": "object", "required": ["model"], "properties": {
            "model": {"type": "string", "const": name},
            "mode": {"type": "string", "enum": rec["modes"]},
            **({"webhook_url": {"type": "string", "format": "uri"}} if "async" in rec["modes"] and rec["type"] in MEDIA_TYPES else {}),
        }}, inp], "title": rec["display_name"], "description": short(rec.get("description", ""), 500)}
        schemas[f"{comp}__Run"] = run_schema
        one_of.append({"$ref": f"#/components/schemas/{comp}__Run"})
        mapping[name] = f"#/components/schemas/{comp}__Run"
        if rec["type"] == "api":
            schemas[f"{comp}__Input"] = inp
            paths[f"/v1/api/{name}"] = {"post": {
                "operationId": comp, "summary": rec["display_name"], "tags": [rec.get("vendor") or "api"],
                "description": short(rec.get("description", ""), 1000) + f"\n\nPrice: {json.dumps(price_summary(rec['pricing']))}",
                "requestBody": {"required": True, "content": {"application/json": {"schema": {"$ref": f"#/components/schemas/{comp}__Input"}}}},
                "responses": {"200": {"description": "Completed", "content": {"application/json": {"schema": {"$ref": "#/components/schemas/RunResponse"}}}},
                              "202": {"description": "Accepted (async)", "content": {"application/json": {"schema": {"$ref": "#/components/schemas/RunResponse"}}}}},
                "x-sandbase-pricing": rec["pricing"],
            }}
    schemas["RunRequest"] = {"oneOf": one_of, "discriminator": {"propertyName": "model", "mapping": mapping}}
    paths = {
        "/v1/run": {"post": {
            "operationId": "run", "summary": "Run an image, video, audio or data API request", "tags": ["run"],
            "description": "Body fields depend on `model`; see each RunRequest variant. Sync capabilities return 200 with the result; async ones return 202 with an id to poll.",
            "requestBody": {"required": True, "content": {"application/json": {"schema": {"$ref": "#/components/schemas/RunRequest"}}}},
            "responses": {"200": {"description": "Completed", "content": {"application/json": {"schema": {"$ref": "#/components/schemas/RunResponse"}}}},
                          "202": {"description": "Accepted", "content": {"application/json": {"schema": {"$ref": "#/components/schemas/RunResponse"}}}},
                          "400": {"description": "Invalid input"}, "401": {"description": "Missing or invalid key"},
                          "402": {"description": "Insufficient balance"}, "429": {"description": "Rate or free-quota limit"}},
        }},
        "/v1/run/{id}": {"get": {
            "operationId": "getRun", "summary": "Get a run", "tags": ["run"],
            "parameters": [{"name": "id", "in": "path", "required": True, "schema": {"type": "string"}}],
            "responses": {"200": {"description": "Run status", "content": {"application/json": {"schema": {"$ref": "#/components/schemas/RunResponse"}}}}},
        }},
        **paths,
    }
    embeddings = sorted(name for name, rec in records.items()
                        if rec["type"] == "embedding" and rec.get("status") != "coming_soon")
    if embeddings:
        paths["/v1/embeddings"] = {"post": {
            "operationId": "createEmbedding", "summary": "Create text embeddings",
            "requestBody": {"required": True, "content": {"application/json": {"schema": {
                "type": "object", "required": ["model", "input"], "properties": {
                    "model": {"type": "string", "examples": embeddings},
                    "input": embedding_input(),
                },
            }}}},
            "responses": {"200": {"description": "Embedding vectors in data[].embedding"}},
        }}
    return {
        "openapi": "3.1.0",
        "info": {"title": "SandBase API catalog", "version": generated_at[:10],
                 "description": "Media, data APIs and text embeddings. For chat models see catalog/index.json and /v1/chat/completions."},
        "servers": [{"url": BASE_URL}],
        "security": [{"bearer": []}],
        "components": {"securitySchemes": {"bearer": {"type": "http", "scheme": "bearer"}}, "schemas": schemas},
        "paths": paths,
    }


def nice(n: int) -> str:
    """Round down for marketing copy so numbers stay true as the catalog changes: 2,972 -> 2,900+, 176 -> 150+."""
    if n >= 1000:
        step = 100
    elif n >= 100:
        step = 50
    else:
        step = 10
    return f"{max(step, n // step * step):,}+"


def readme_platform_examples(counts: Counter, aliases: dict, locale: str) -> str:
    examples = []
    for vendor, _ in counts.most_common(3):
        label = aliases.get(vendor, vendor)
        query = f'platform:"{vendor}"'
        if '"' not in vendor and len(query.encode("utf-16-le")) <= 512:
            url = f"https://sandbaseai.github.io/cli/{locale}catalog/#filters=q={quote(query, safe='')}&type=api"
            label = f"[{label}]({url})"
        examples.append(label)
    return ("、" if locale == "zh/" else ", ").join(examples)


def readme_categories(apis, cfg):
    """Keep each platform search link scoped to one category, even for mixed catalogs."""
    owner = {v: cat for cat, vs in cfg["vendors"].items() for v in vs}
    tag_category = {tag: cat for cat, tags in cfg["tags"].items() for tag in tags}
    matches = defaultdict(set)
    for row in apis:
        vendor = row["vendor"]
        if vendor not in owner:
            matches[vendor].update(tag_category[t] for t in row.get("tags", []) if t in tag_category)
    for vendor, categories in matches.items():
        if len(categories) == 1:
            owner[vendor] = next(iter(categories))
    groups = {cat: Counter() for cat in cfg["order"]}
    for row in apis:
        vendor = row["vendor"]
        groups[owner.get(vendor, "more")][vendor] += 1
    return groups


def update_readme_counts(index: dict):
    def exact(n: int) -> str:
        return f"{n:,}"

    cfg = json.loads((ROOT / "config" / "categories.json").read_text(encoding="utf-8"))
    models = index["models"]
    by_type = Counter(m["type"] for m in models)
    ai = {
        "llm": ("LLMs", "语言模型"), "video": ("video", "视频"), "image": ("image", "图像"),
        "audio": ("audio", "音频"), "embedding": ("embedding models", "嵌入"),
    }
    n_ai = sum(n for t, n in by_type.items() if t != "api")
    apis = [m for m in models if m["type"] == "api"]
    vendors = Counter(m["vendor"] for m in apis)
    fq = index.get("free_quota") or {}

    en = (f"<b>{exact(index['count'])} models &amp; APIs</b> · {exact(n_ai)} AI models · {exact(len(apis))} data APIs "
          f"from {exact(len(vendors))} platforms<br>"
          '<a href="https://sandbaseai.github.io/cli/catalog/#filters=q=free+API">'
          f"<b>{fq.get('daily_calls_per_org', 100)} free data API calls/day per organization</b></a>"
          " · <b>Free sandboxes</b> · <b>Free agents</b>")
    zh = (f"<b>{exact(index['count'])} 个模型和 API</b> · {exact(n_ai)} 个 AI 模型 · {exact(len(apis))} 个数据 API，"
          f"来自 {exact(len(vendors))} 个平台<br>"
          '<a href="https://sandbaseai.github.io/cli/zh/catalog/#filters=q=free+API">'
          f"<b>每个组织每天 {fq.get('daily_calls_per_org', 100)} 次免费数据 API 调用</b></a>"
          " · <b>沙箱免费</b> · <b>Agent 免费</b>")

    # What's inside: AI models by type, data APIs by category with the busiest platforms as examples
    alias = cfg.get("display", {})
    cats = readme_categories(apis, cfg)
    types_en, types_zh = [], []
    for kind, (label_en, label_zh) in ai.items():
        if not by_type[kind]:
            continue
        total = exact(by_type[kind])
        route = f"catalog/#filters=type={kind}"
        types_en.append(f"[{total} {label_en}](https://sandbaseai.github.io/cli/{route})")
        types_zh.append(f"[{label_zh} {total}](https://sandbaseai.github.io/cli/zh/{route})")
    rows_en = [f"| **AI models** | {exact(n_ai)} | {', '.join(types_en)} |"]
    rows_zh = [f"| **AI 模型** | {exact(n_ai)} | {'、'.join(types_zh)} |"]
    for c in cfg["order"]:
        cnt = cats[c]
        if not cnt:
            continue
        examples_en = readme_platform_examples(cnt, alias, "")
        examples_zh = readme_platform_examples(cnt, alias, "zh/")
        en_label, zh_label = cfg["labels"][c]
        directory = f"docs/platforms/README.md#category-{c}"
        rows_en.append(f"| [{en_label}]({directory}) | {exact(sum(cnt.values()))} | {examples_en} |")
        rows_zh.append(f"| [{zh_label}]({directory}) | {exact(sum(cnt.values()))} | {examples_zh} |")
    table_en = "\n".join(["| Category | Count | Model types or sample platforms |", "|---|---:|---|", *rows_en])
    table_zh = "\n".join(["| 类别 | 数量 | 模型类型或代表平台 |", "|---|---:|---|", *rows_zh])

    date = index["generated_at"][:10]
    planned = sum(planned_model(m) for m in models)
    note_en = f"{exact(n_ai)} AI models · {exact(len(apis))} data APIs · {date} UTC"
    note_zh = f"{exact(n_ai)} 个 AI 模型 · {exact(len(apis))} 个数据 API · {date} UTC"
    if planned:
        note_en += f" · Includes {planned:,} marked “Coming soon”"
        note_zh += f" · 含 {planned:,} 条即将上线的记录"
    table_en = f"{note_en}\n\n{table_en}"
    table_zh = f"{note_zh}\n\n{table_zh}"

    inline = {"total": exact(index["count"]), "platforms": exact(len(vendors))}
    for fname, tag, text, table in (("README.md", "en", en, table_en), ("README.zh-CN.md", "zh", zh, table_zh)):
        path = ROOT / fname
        if not path.exists():
            continue
        body = path.read_text(encoding="utf-8")
        for key, val in inline.items():
            body, hits = re.subn(rf"<!-- n:{key} -->.*?<!-- /n:{key} -->", lambda _, k=key, v=val: f"<!-- n:{k} -->{v}<!-- /n:{k} -->", body)
            if not hits:
                print(f"warning: {fname} has no <!-- n:{key} --> marker (keep each marker pair on one line)", file=sys.stderr)
        body = re.sub(rf"<!-- counts:{tag} -->.*?<!-- /counts:{tag} -->", lambda _: f"<!-- counts:{tag} -->{text}<!-- /counts:{tag} -->", body, flags=re.S)
        body = re.sub(rf"<!-- inside:{tag} -->.*?<!-- /inside:{tag} -->", lambda _: f"<!-- inside:{tag} -->\n{table}\n<!-- /inside:{tag} -->", body, flags=re.S)
        path.write_text(body, encoding="utf-8")


LLM_FILTERS = (
    ("reasoning", "Reasoning", "reasoning models", "推理"),
    ("vision", "Vision", "vision models", "视觉"),
    ("function_calling", "Tool calling", "tool calling", "函数调用"),
    ("structured_output", "Structured output", "structured output", "结构化输出"),
    ("audio_input", "Audio input", "audio input models", "音频输入"),
)


def planned_model(row):
    return row.get("status") == "coming_soon" or "coming-soon" in row.get("tags", [])


def capability_links(rows):
    filters = [[], []]
    for tag, label, query, zh in LLM_FILTERS:
        count = sum(tag in row.get("tags", []) and not planned_model(row) for row in rows)
        if not count:
            continue
        for i, (path, title, term) in enumerate([("", label, query), ("zh/", zh, zh)]):
            url = f"https://sandbaseai.github.io/cli/{path}catalog/#filters=q={quote(term, safe='')}"
            filters[i].append(f"[{title} ({count})]({url})")
    if not filters[0]:
        return []
    return ["Filter language models by capability. Counts exclude upcoming listings.", "",
            " · ".join(filters[0]), "", " · ".join(filters[1]), ""]


def input_only_embedding(row: dict, kind: str = "") -> bool:
    rates = row["price"].get("usd_per_million_tokens") or {}
    return (kind or row["type"]) == "embedding" and rates.get("output") == 0 and rates.get("input") is not None


def browse_row(r: dict, model_paths: dict, estimate_url=None) -> str:
    pr = r["price"]
    if "usd_per_call" in pr:
        ps = f"{pr['usd_per_call']} / call"
    elif input_only_embedding(r):
        ps = f"{pr['usd_per_million_tokens']['input']} per 1M input tokens"
    elif "usd_per_million_tokens" in pr:
        ps = f"{pr['usd_per_million_tokens'].get('input')} / {pr['usd_per_million_tokens'].get('output')} per 1M tok"
    elif "usd_from" in pr:
        ps = f"examples: {pr['usd_from']}–{pr['usd_to']}" if pr["usd_from"] != pr["usd_to"] else f"example: {pr['usd_from']}"
    elif "usd_reference" in pr:
        ps = f"~{pr['usd_reference']}"
    else:
        ps = pr.get("model") or ""
    if pr.get("text_tiers"):
        ps += f" (base tier, changes at {pr['text_tiers'][1][0]:,} input tokens)"
    ps = linked_price(r["name"], ps, pr)
    if estimate_url:
        ps += f" · [Estimate]({estimate_url})"
    detail = ", ".join(r["modes"])
    if r["type"] == "llm":
        if planned_model(r):
            ps, detail = "—", "**Coming soon**"
        else:
            labels = [label for tag, label, _, _ in LLM_FILTERS if tag in r["tags"]]
            detail = ", ".join(labels) or "—"
            if r["modes"] != ["sync"]:
                detail += " (" + ", ".join(r["modes"]) + ")"
    return f"| [`{r['name']}`](../models/{model_paths[r['name']]}.md) | {ps} | {detail} | {md_escape(short(r['description'], 120))} |"


BROWSE_TYPES = {
    "api": "data APIs", "llm": "language models", "embedding": "embedding models",
    "image": "image models", "audio": "audio models", "video": "video models",
}


def browser_links(kind, rows):
    """Only offer comparisons with distinct prices in the same unit."""
    url = "https://sandbaseai.github.io/cli/catalog/#filters=type=" + quote(kind, safe="")
    label = BROWSE_TYPES.get(kind, kind)
    links = [f"[Search all {label}]({url})"]
    if any(row["name"].endswith(":free") for row in rows):
        links.append(f"[Only IDs ending in `:free`]({url}&free=1)")
    for unit, description in (("call", "per call"), ("input", "per 1M input tokens"),
                              ("output", "per 1M output tokens")):
        if unit == "call":
            rates = (row["price"].get("usd_per_call") for row in rows)
        elif kind in ("llm", "embedding"):
            rates = ((row["price"].get("usd_per_million_tokens") or {}).get(unit) for row in rows
                     if unit != "output" or not input_only_embedding(row, kind))
        else:
            continue
        valid = [rate for rate in rates if type(rate) in (float, int) and rate >= 0 and math.isfinite(rate)]
        if len(set(valid)) >= 2:
            coverage = f" ({len(valid)} of {len(rows)})" if len(valid) < len(rows) else ""
            links.append(f"[Compare USD {description}{coverage}]({url}&sort={unit})")
    if kind == "audio":
        links.append("[Speech inputs and pricing](https://sandbaseai.github.io/cli/search/#speech)")
        links.append("[语音输入与查价示例](https://sandbaseai.github.io/cli/zh/search/#speech)")
    if kind == "embedding":
        links.append("[Text embedding examples](https://sandbaseai.github.io/cli/search/#embeddings)")
        links.append("[文本向量示例](https://sandbaseai.github.io/cli/zh/search/#embeddings)")
    if kind == "api":
        links.append("[Check free API quota](https://sandbaseai.github.io/cli/api-quota/)")
        links.append("[查询免费额度](https://sandbaseai.github.io/cli/zh/api-quota/)")
    return " · ".join(links)


def quota_directory(index: dict, model_paths: dict) -> str:
    """Render the shared allowance without requiring a browser search or an API key."""
    groups = defaultdict(list)
    stems = platform_stems(row.get("vendor") or "Other" for row in index["models"])
    for row in index["models"]:
        if row["type"] == "api" and row["price"].get("free_quota") is True:
            groups[row.get("vendor") or "Other"].append(row)
    count = sum(map(len, groups.values()))
    daily = (index.get("free_quota") or {}).get("daily_calls_per_org")
    allowance = (f"Your organization shares {daily} free calls per day across all eligible APIs."
                 if type(daily) is int and daily > 0 else "Your organization shares one daily allowance across eligible APIs.")
    allowance_zh = (f"同一组织每天共享 {daily} 次免费调用" if type(daily) is int and daily > 0
                    else "同一组织的所有适用接口共享每日免费额度")
    lines = ["# Data APIs with a shared free quota by platform", "",
             f"{count} endpoints across {len(groups)} platforms · snapshot {index['generated_at']}", "",
             "Choose a platform, then open an endpoint for its schema and code examples. "
             "Required inputs are top-level fields. A dash means no required fields are listed.", "",
             allowance + " Extra calls may be billed at the listed rate. "
             "Check the current price with `sandbase inspect app-store/search` (replace the example ID) "
             "and check remaining calls with `sandbase balance`.", "",
             f"{allowance_zh}，超额可能按标价收费。下表列出每次调用的美元标价。点击「查额度」查看该接口的适用条件和剩余额度查询方法。", "",
             "[Check eligibility and remaining calls](https://sandbaseai.github.io/cli/api-quota/) · "
             "[查询额度](https://sandbaseai.github.io/cli/zh/api-quota/) · "
             "[All platforms](../platforms/README.md)", ""]
    vendors = sorted(groups, key=str.casefold)
    lines += [" · ".join(f"[{md_escape(v)} ({len(groups[v])})](#quota-{stems[v]})" for v in vendors), ""]
    for vendor in vendors:
        stem = stems[vendor]
        query = quote(vendor + " free API", safe="")
        lines += [f'<a name="quota-{stem}"></a>', "", f"## {md_escape(vendor)}", "",
                  f"[All {md_escape(vendor)} endpoints](../platforms/{stem}.md) · "
                  f"[Filter in browser](https://sandbaseai.github.io/cli/catalog/#filters=q={query}) · "
                  f"[中文目录](https://sandbaseai.github.io/cli/zh/catalog/#filters=q={query})", "",
                  "| Endpoint and code | Required inputs | Listed USD per call |", "|---|---|---|"]
        for row in sorted(groups[vendor], key=lambda item: item["name"]):
            name = row["name"]
            required = ", ".join(f"`{md_escape(field)}`" for field in row.get("required_inputs") or []) or "—"
            price = row["price"].get("usd_per_call")
            rate = format(price, ".12g") if type(price) in (float, int) else "See pricing"
            quota_path = "api-quota/?model=" + quote(name, safe="")
            title = row.get("display_name")
            label = "<br>" + md_escape(title) if title and title != name else ""
            lines.append(f"| [`{name}`](../models/{model_paths[name]}.md){label} | {required} | {rate} · "
                         f"[Check quota](https://sandbaseai.github.io/cli/{quota_path}) · "
                         f"[查额度](https://sandbaseai.github.io/cli/zh/{quota_path}) |")
        lines.append("")
    return "\n".join(lines)


def catalog_tutorial(kind: str, prefix: str = "") -> list[str]:
    if kind == "embedding":
        slug, en, zh = "semantic-search", "Rank documents with embeddings", "用文本向量做语义检索"
    elif kind == "audio":
        slug, en, zh = "media-selection", "Transcribe a recording or read text aloud", "录音转文字与文字转语音"
    elif kind in {"image", "video"}:
        slug, en, zh = "media-selection", "Choose an image or video model", "选择图片或视频模型"
    elif kind == "llm":
        slug, en, zh = "free-chat", "Test a free DeepSeek chat request", "测试 DeepSeek 免费聊天请求"
    else:
        return []
    path = f"{prefix}guides/{slug}"
    return [f"[{en}]({path}.md) · [{zh}]({path}.zh-CN.md)", ""]


def write_browse_index(index: dict, model_paths: dict, priced_models) -> None:
    """Keep GitHub previews small enough to display working links."""
    folder = OUT / "docs" / "browse"
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "free-quota.md").write_text(quota_directory(index, model_paths), encoding="utf-8")
    by_type = defaultdict(list)
    for row in index["models"]:
        by_type[row["type"]].append(row)
    free = sum(row["name"].endswith(":free") for row in index["models"])
    quota = sum(row["price"].get("free_quota") is True for row in by_type.get("api", []))
    site = "https://sandbaseai.github.io/cli/"
    lines = [
        "# SandBase model and API catalog", "",
        f"{len(index['models']):,} models and APIs · {index['generated_at'][:10]} UTC", "",
        "Search by task or browse a range of IDs for parameters, prices and code examples.", "",
        f"[Search models and APIs]({site}catalog/) · [搜索模型与 API]({site}zh/catalog/) · "
        "[Browse by platform](platforms/README.md) · [Search offline](guides/offline-catalog.md)", "",
        f"[Check live pricing with the CLI]({site}#inspect) · [查看实时价格与参数]({site}zh/#inspect)", "",
    ]
    if free:
        lines += [f"**Model IDs** · [{free:,} ending in `:free`]({site}catalog/#filters=free=1) · "
                  f"[查看带 `:free` 后缀的型号]({site}zh/catalog/#filters=free=1)", ""]
    if quota:
        lines += [f"**Data APIs** · [{quota:,} APIs share one daily quota per organization](browse/free-quota.md). "
                  f"Extra calls may be billed. [Check quota]({site}api-quota/) · [查询组织每日共享额度]({site}zh/api-quota/)，超额可能收费。", ""]
    if "bing/reverse-image" in model_paths:
        stem = model_paths["bing/reverse-image"]
        lines += [
            f"[Bing reverse image search](models/{stem}.md) · "
            "[Check the example offline without a key](https://sandbaseai.github.io/cli/sdk-offline/?model=bing%2Freverse-image#examples) · "
            "[离线检查必应以图搜图示例，无需密钥](https://sandbaseai.github.io/cli/zh/sdk-offline/?model=bing%2Freverse-image#examples)", "",
        ]
    filters = capability_links(by_type.get("llm", []))
    estimates = {}
    if priced_models:
        base = "https://sandbaseai.github.io/cli/"
        counts = "input=1000&output=200"
        stamp = quote(index["generated_at"], safe="")
        compare = f"text-cost/?{counts}#compare&catalog={stamp}"
        filters = [
            f"[Compare text costs]({base}{compare}) · [比较文本费用]({base}zh/{compare}) "
            "· 1,000 input + 200 output tokens per request. Edit both counts in the calculator.", "",
            *filters,
        ]
        estimates = {
            name: f"{base}text-cost/?model={quote(name, safe='')}&{counts}#catalog={stamp}"
            for name in priced_models
        }
    zh_types = {"api": "数据 API", "llm": "语言模型", "embedding": "嵌入模型",
                "image": "图像模型", "audio": "音频模型", "video": "视频模型"}
    lines += ["| Browse by ID | Count | Search online | 中文搜索 |", "| --- | ---: | --- | --- |"]
    for kind, rows in by_type.items():
        label = BROWSE_TYPES.get(kind, kind)
        route = "catalog/#filters=type=" + quote(kind, safe="")
        lines.append(f"| [{kind}](#{kind}) | {len(rows):,} | "
                     f"[Search {label}]({site}{route}) | [{zh_types.get(kind, kind)}]({site}zh/{route}) |")
    lines += ["", *filters]
    size = 150
    for t, rows in by_type.items():
        slug = safe_model_component(t)
        search = browser_links(t, rows)
        lines += ["", f"## {t}", "", search, "", *catalog_tutorial(t)]
        if t == "api":
            cfg = json.loads((ROOT / "config/categories.json").read_text(encoding="utf-8"))
            categories = readme_categories(rows, cfg)
            lines += ["<details>", "<summary>Browse APIs by category · 按用途浏览 API</summary>", "",
                      "| Category · 分类 | APIs | Platforms · 平台 |", "| --- | ---: | ---: |"]
            for key, vendors in categories.items():
                if vendors:
                    label = " · ".join(cfg["labels"][key])
                    lines.append(f"| [{label}](platforms/README.md#category-{key}) | "
                                 f"{sum(vendors.values()):,} | {len(vendors):,} |")
            lines += ["", "</details>", ""]
        pages = [rows[i:i + size] for i in range(0, len(rows), size)]
        for number, page in enumerate(pages, 1):
            span = f"`{page[0]['name']}` to `{page[-1]['name']}`"
            filename = f"{slug}-{number}.md"
            lines.append(f"- [{span}](browse/{filename}) ({len(page)})")
            nav = [f"[All {t} ranges](../INDEX.md#{t})"]
            if number > 1:
                nav.append(f"[Previous page]({slug}-{number - 1}.md)")
            if number < len(pages):
                nav.append(f"[Next page]({slug}-{number + 1}.md)")
            if len(pages) > 1:
                nav.insert(0, f"Page {number} of {len(pages)}")
            links = " · ".join(nav)
            legend = ["Snapshot prices in USD."]
            column = "modes"
            if t == "llm":
                column = "selected capabilities"
                legend.append("Calls are synchronous unless marked otherwise. A dash means no listed value.")
            if all(input_only_embedding(row) for row in page):
                legend.append("Only input tokens are billed. Send text in `input` to `POST /v1/embeddings`.")
            elif any("usd_per_million_tokens" in row["price"] for row in page):
                legend.append("Token prices show input / output per million tokens.")
            if any("usd_reference" in row["price"] for row in page):
                legend.append("~ marks a reference price.")
            legend.append("Select a price to get the CLI command for checking current pricing and inputs before a call.")
            content = [
                f"# SandBase {BROWSE_TYPES.get(t, t)} · {span}", "", links, "", search, "",
                *catalog_tutorial(t, "../"),
                *(filters if t == "llm" else []),
                " ".join(legend), "",
                "[Browse by platform](../platforms/README.md) · [Search offline](../guides/offline-catalog.md)", "",
                f"| name | price (USD) | {column} | description |", "|---|---|---|---|",
                *(browse_row(row, model_paths, estimates.get(row["name"])) for row in page), "", links, "",
            ]
            (folder / filename).write_text("\n".join(content), encoding="utf-8")
    (OUT / "docs" / "INDEX.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


# Use the standalone reader's exact formula grammar for generated index tiers.
_reader = runpy.run_path(str(ROOT / "examples/python/import_catalog.py"))
text_rates = _reader["text_rates"]
tool_name = _reader["tool_name"]


def model_text_rates(record):
    if record["type"] != "llm" or record.get("status") == "coming_soon":
        return []
    return text_rates(record["pricing"])


def catalog_price(record):
    summary = price_summary(record["pricing"])
    tiers = model_text_rates(record)
    if len(tiers) > 1:
        summary["text_tiers"] = tiers
    return summary


def text_tools(records, models):
    # A non-text API can collide with an LLM after punctuation is normalized.
    counts = Counter(map(tool_name, records))
    return {tool_name(name): name for name in models if counts[tool_name(name)] == 1}


def write_text_prices(records, generated_at):
    models = {}
    for name, row in sorted(records.items()):
        tiers = model_text_rates(row)
        if tiers:
            models[name] = {"tiers": tiers, "context": row.get("context_length"),
                            "doc": f"docs/models/{model_file_stem(name)}.md"}
    data = {"generated_at": generated_at, "models": models, "tools": text_tools(records, models)}
    (OUT / "catalog/text-prices.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return models.keys()


def write_free_index(index: dict) -> None:
    """Use only published records. Free quota on a paid API is a separate concept."""
    rows = [row for row in index["models"] if row["name"].endswith(":free")]
    data = {"catalog_version": index["catalog_version"], "generated_at": index["generated_at"],
            "scope": "free", "count": len(rows), "models": rows}
    (OUT / "catalog" / "free.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def write_llms_txt(index: dict) -> None:
    """llms.txt (https://llmstxt.org): a map of this repository for AI assistants and agents."""
    raw = "https://raw.githubusercontent.com/sandbaseai/sandbase/main"
    by_type = Counter(m["type"] for m in index["models"])
    vendors = Counter(m["vendor"] for m in index["models"])
    lines = [
        "# SandBase",
        "",
        "> One API key to build your personal agent: AI models, data APIs, sandboxes and agents, pay as you go. "
        f"{nice(index['count'])} capabilities ({nice(by_type.get('api', 0))} data APIs, "
        f"{nice(sum(n for t, n in by_type.items() if t != 'api'))} AI models), 100 free data-API calls a day, "
        "free sandboxes (E2B-compatible) and free Agents (OpenAI Agents API-compatible).",
        "",
        "Base URL: https://api.sandbase.ai. Auth: `Authorization: Bearer $SANDBASE_API_KEY`. "
        "Embeddings: `POST /v1/embeddings` with `model` and `input`. Image, video, audio and data APIs: `POST /v1/run` with `{\"model\": \"<name>\", ...fields}`; async runs return an id to poll "
        "with `GET /v1/run/{id}`. LLMs: OpenAI-compatible `/v1/chat/completions` and `/v1/responses`, Anthropic `/v1/messages`.",
        "",
        "## Practical guides",
        "",
        "- Preview Codex setup without signing in or changing settings with `npx -y @sandbaseai/cli@latest catalog --client codex` (Node.js 20+, first use may download the CLI). [Choose another client](https://sandbaseai.github.io/cli/#connect) · [选择其他客户端](https://sandbaseai.github.io/cli/zh/#connect)",
        "- [Data API HTTP 503 recovery](https://sandbaseai.github.io/cli/api-quota/#http-503) · [数据 API 503 排障](https://sandbaseai.github.io/cli/zh/api-quota/#http-503). Check run history before resubmitting. A request ID is for support and cannot replace a run ID.",
        "- [Connect one client and verify access](https://raw.githubusercontent.com/sandbaseai/cli/main/handbook/first-client.md) · [连接单个客户端并验证授权](https://raw.githubusercontent.com/sandbaseai/cli/main/handbook/first-client.zh-CN.md)",
        "- [Estimate costs from prices and remaining quota](https://raw.githubusercontent.com/sandbaseai/cli/main/handbook/price-check.md) · [根据单价和剩余额度估算费用](https://raw.githubusercontent.com/sandbaseai/cli/main/handbook/price-check.zh-CN.md)",
        "- [Choose a media model by input and output](https://raw.githubusercontent.com/sandbaseai/sandbase/main/docs/guides/media-selection.md) · [按输入和输出选择多媒体模型](https://raw.githubusercontent.com/sandbaseai/sandbase/main/docs/guides/media-selection.zh-CN.md)",
        "- [Rank search results offline with Python](https://raw.githubusercontent.com/sandbaseai/sandbase/main/docs/guides/semantic-search.md) · [用 Python 离线练习语义搜索排序](https://raw.githubusercontent.com/sandbaseai/sandbase/main/docs/guides/semantic-search.zh-CN.md)",
        "",
        "## Catalog",
        "- [Search by task, vendor, MCP tool name or ID](https://sandbaseai.github.io/cli/catalog/) · [中文目录](https://sandbaseai.github.io/cli/zh/catalog/)",
        "- [Look up an MCP tool name](https://sandbaseai.github.io/cli/catalog/#filters=q=sandbase_bing_reverse_image). "
        "In a checkout, `python3 examples/python/import_catalog.py --show bing/reverse-image --tool-name` prints `sandbase_bing_reverse_image`. Use the original ID for HTTP requests.",
        "- [Text embeddings](https://sandbaseai.github.io/cli/catalog/#filters=type=embedding) · [向量模型](https://sandbaseai.github.io/cli/zh/catalog/#filters=type=embedding)",
        f"- [Preview a free chat request]({raw}/docs/guides/free-chat.md) · [免费模型排错]({raw}/docs/guides/free-chat.zh-CN.md). Preserve the exact `:free` suffix. Live requests can consume quota.",
        f"- [Free model IDs]({raw}/catalog/free.json): only exact `:free` IDs. Check current terms and workspace eligibility.",
        f"- [catalog/index.json]({raw}/catalog/index.json): every capability with type, modes, endpoint and price summary",
        f"- Use the repository-relative `record` path from each index row. Keep `name` unchanged for API calls. Example ({raw}/catalog/models/openai/gpt-image-2.5-flare.json): input JSON Schema, output, modes, pricing, examples",
        f"- [openapi/sandbase.openapi.json]({raw}/openapi/sandbase.openapi.json): OpenAPI 3.1",
        f"- [docs/platforms/README.md]({raw}/docs/platforms/README.md): capabilities grouped by platform",
        f"- [exports/]({raw}/exports/README.md): price files for new-api / one-api, LiteLLM, OpenRouter-format tools and CSV",
        f"- [Read a model schema offline]({raw}/docs/guides/offline-catalog.md)",
        f"- [用 Python 离线查询模型参数和价格快照]({raw}/docs/guides/offline-catalog.zh-CN.md)",
        f"- [docs/guides/relay-platforms.md]({raw}/docs/guides/relay-platforms.md): using SandBase as an upstream for gateways and relays",
        "",
        "## Clients",
        f"- [Python]({raw}/sdk/python/README.md), [TypeScript]({raw}/sdk/typescript/README.md), [Go]({raw}/sdk/go/README.md): `run()` waits for sync and async results; Agents helpers",
        f"- [Sandboxes with the E2B SDK]({raw}/examples/sandbox/python/hello_sandbox.py)",
        f"- [Agents with the OpenAI SDK]({raw}/examples/agents/python/openai_agents.py)",
        "",
        "## Top platforms",
        "- " + ", ".join(v for v, _ in vendors.most_common(40)),
        "",
        "## Optional",
        "- [Configure a coding agent’s model provider](https://github.com/sandbaseai/cli#use-sandbase-as-your-agents-model-provider). Preview with `npx -y @sandbaseai/cli@latest llm opencode --dry-run` without a key. MCP tool login is separate.",
        "- [SandBase CLI / MCP for coding agents](https://github.com/sandbaseai/cli)",
        "- [Documentation](https://www.sandbase.ai/docs/)",
    ]
    (OUT / "llms.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")



# --------------------------------------------------------------------------- exports for other platforms

def write_exports(records: dict[str, dict], generated_at: str) -> None:
    """Price and model files in the formats that gateways, relay platforms and tools import."""
    out = OUT / "exports"
    (out / "new-api").mkdir(parents=True, exist_ok=True)
    (out / "litellm").mkdir(parents=True, exist_ok=True)
    records = {n: r for n, r in records.items() if r.get("status") != "coming_soon"}
    token_models = {n: r for n, r in sorted(records.items())
                    if r["type"] in ("llm", "embedding") and r["pricing"].get("per_million_tokens", {}).get("input") is not None}

    # CSV: one row per capability
    import csv
    with (out / "pricing.csv").open("w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["name", "type", "vendor", "pricing_model", "usd_per_call", "usd_per_1m_input_tokens",
                    "usd_per_1m_output_tokens", "usd_from", "usd_to", "free_daily_quota", "modes", "endpoint"])
        for n, r in sorted(records.items()):
            p, t = r["pricing"], r["pricing"].get("per_million_tokens", {})
            rows = [x["usd"] for x in p.get("price_examples", []) if x.get("usd") is not None]
            w.writerow([n, r["type"], r.get("vendor") or "", p.get("model") or "", p.get("per_call", ""),
                        t.get("input", ""), t.get("output", ""), min(rows) if rows else p.get("reference_price", ""),
                        max(rows) if rows else p.get("reference_price", ""), "yes" if p.get("free_quota") else "",
                        " ".join(r["modes"]), next(iter(r["endpoints"].values()))])

    # OpenAI /v1/models list
    (out / "openai-models.json").write_text(json.dumps({"object": "list", "data": [
        {"id": n, "object": "model", "created": 0, "owned_by": r.get("vendor_slug") or "sandbase"}
        for n, r in sorted(records.items()) if r["type"] == "llm"]}, indent=1) + "\n", encoding="utf-8")

    # OpenRouter-style model list (used by many chat clients and routers)
    def per_token(v):
        return "0" if v in (None, 0) else f"{v / 1_000_000:.12f}".rstrip("0").rstrip(".")
    (out / "openrouter-models.json").write_text(json.dumps({"data": [{
        "id": n, "name": r["display_name"], "description": short(r.get("description", ""), 500),
        "context_length": r.get("context_length"),
        "pricing": {"prompt": per_token(r["pricing"]["per_million_tokens"].get("input")),
                    "completion": per_token(r["pricing"]["per_million_tokens"].get("output")), "request": "0", "image": "0"},
    } for n, r in token_models.items() if r["type"] == "llm"]}, indent=1) + "\n", encoding="utf-8")

    # LiteLLM: custom pricing map and a proxy config
    litellm_prices = {}
    config = ["# LiteLLM proxy: export SANDBASE_API_KEY=... LITELLM_MASTER_KEY=sk-...; litellm --config config.yaml",
              "general_settings:", "  master_key: os.environ/LITELLM_MASTER_KEY", "model_list:"]
    for n, r in token_models.items():
        t = r["pricing"]["per_million_tokens"]
        entry = {"litellm_provider": "openai", "mode": "chat" if r["type"] == "llm" else "embedding",
                 "input_cost_per_token": (t.get("input") or 0) / 1_000_000,
                 "output_cost_per_token": (t.get("output") or 0) / 1_000_000}
        if r.get("context_length"):
            entry["max_input_tokens"] = r["context_length"]
        litellm_prices[f"sandbase/{n}"] = entry
        config += [f"  - model_name: {n}", "    litellm_params:", f"      model: openai/{n}",
                   "      api_base: https://api.sandbase.ai/v1", "      api_key: os.environ/SANDBASE_API_KEY",
                   "    model_info:", f"      input_cost_per_token: {entry['input_cost_per_token']:.12g}",
                   f"      output_cost_per_token: {entry['output_cost_per_token']:.12g}"]
    (out / "litellm" / "model_prices.json").write_text(json.dumps(litellm_prices, indent=1) + "\n", encoding="utf-8")
    (out / "litellm" / "config.yaml").write_text("\n".join(config) + "\n", encoding="utf-8")

    # new-api / one-api ratio settings. Ratio 1 = $0.002 per 1K tokens = $2 per 1M tokens.
    model_ratio, completion_ratio, cache_ratio = {}, {}, {}
    for n, r in token_models.items():
        t = r["pricing"]["per_million_tokens"]
        inp, outp = t.get("input") or 0, t.get("output")
        model_ratio[n] = round(inp / 2, 6)
        if inp and outp is not None:
            completion_ratio[n] = round(outp / inp, 6)
        if t.get("cache_read_multiplier") is not None:
            cache_ratio[n] = t["cache_read_multiplier"]
    for fname, data in (("model_ratio.json", model_ratio), ("completion_ratio.json", completion_ratio),
                        ("cache_ratio.json", cache_ratio)):
        (out / "new-api" / fname).write_text(json.dumps(data, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    (out / "new-api" / "models.txt").write_text(",".join(n for n, r in token_models.items() if r["type"] == "llm") + "\n", encoding="utf-8")
    (out / "README.md").write_text(f"""# Exports

Generated from the catalog on {generated_at}. Do not edit by hand.

| File | Use it for |
|---|---|
| `pricing.csv` | Spreadsheets and BI: one row per capability with its price |
| `openai-models.json` | The OpenAI `/v1/models` list of SandBase LLMs |
| `openrouter-models.json` | Tools that read the OpenRouter model list format (per-token USD prices as strings) |
| `litellm/config.yaml`, `litellm/model_prices.json` | A LiteLLM proxy with every SandBase LLM and its price |
| `new-api/*` | new-api / one-api channel model list and ratio settings |

See [docs/guides/relay-platforms.md](../docs/guides/relay-platforms.md) for setup steps.
""", encoding="utf-8")


# --------------------------------------------------------------------------- agents / skills / sandbox

PLATFORM_FILES = ["catalog/skills.json", "catalog/sandbox.json", "docs/SKILLS.md"]


def keep_previous_platform(reason: str) -> dict:
    """Carry the last published Skills / Sandbox files over unchanged instead of dropping them."""
    print(f"platform: {reason}; keeping the previous snapshot", file=sys.stderr)
    for rel in PLATFORM_FILES:
        src = ROOT / rel
        if src.exists():
            (OUT / rel).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, OUT / rel)
    prev = ROOT / "catalog" / "index.json"
    counts = (json.loads(prev.read_text(encoding="utf-8")).get("platform") or {}) if prev.exists() else {}
    return {k: v for k, v in counts.items() if k != "files"}


def build_platform(generated_at: str) -> dict:
    """Whitelisted public Agent catalog, Skill catalog and Sandbox templates (from fetch_catalog.py)."""
    path = RAW / "platform.json"
    if not path.exists():
        return keep_previous_platform("no fresh platform data (skill catalog fetch failed, see platform_warnings)")
    raw = json.loads(path.read_text(encoding="utf-8"))
    previous_templates = None
    if "sandbox_templates" not in raw:
        # templates need SANDBASE_API_KEY; reuse the published list so Skills can still refresh
        try:
            previous_templates = json.loads((ROOT / "catalog" / "sandbox.json").read_text(encoding="utf-8"))["public_templates"]
            if not isinstance(previous_templates, list):
                raise TypeError("public_templates is not a list")
        except (OSError, ValueError, KeyError, TypeError) as exc:
            return keep_previous_platform(f"no fresh template data and the published sandbox.json is unusable ({type(exc).__name__})")
    skills = [{"id": s["id"], "name": s.get("name"), "description": s.get("description"),
               "version": s.get("latest_version") or s.get("default_version")} for s in raw.get("skills", [])]
    templates = previous_templates if previous_templates is not None else [
        {"id": t.get("templateID"), "names": t.get("names") or t.get("aliases") or [], "cpu_count": t.get("cpuCount"),
         "memory_mb": t.get("memoryMB"), "disk_mb": t.get("diskSizeMB")}
        for t in raw.get("sandbox_templates", []) if t.get("public") and t.get("buildStatus") == "ready"]
    platform = {
        "generated_at": generated_at,
        "skills": sorted(skills, key=lambda s: (s["name"] or "").lower()),
        "sandbox": {"protocol": "E2B", "api_url": "https://sandbox.sandbase.ai", "domain": "sandbox.sandbase.ai",
                    "sdk": {"python": "e2b", "javascript": "e2b"},
                    "pricing": {"model": "free", "usd": 0, "note": "Sandboxes are free."},
                    "public_templates": templates},
    }
    leaky = [s["id"] for s in platform["skills"] if MARKERS.search(json.dumps(s, ensure_ascii=False))]
    if leaky or MARKERS.search(json.dumps(platform["sandbox"], ensure_ascii=False)):
        # never name the marker: Actions logs of a public repository are public
        return keep_previous_platform(f"platform data has review flags (skills: {', '.join(leaky) or '-'})")
    (OUT / "catalog" / "skills.json").write_text(json.dumps(platform["skills"], ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (OUT / "catalog" / "sandbox.json").write_text(json.dumps(platform["sandbox"], ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    lines = ["# Skills", "", f"{len(skills)} public Skills · generated {generated_at}. Attach them to an Agent with "
             "`skills: [{\"skill_id\": \"skl_…\"}]`.", "", "| Skill | Description |", "|---|---|"]
    lines += [f"| **{md_escape(s['name'])}**<br>`{s['id']}` | {md_escape(short(s['description'] or '', 200))} |" for s in platform["skills"]]
    (OUT / "docs" / "SKILLS.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    return {"skills": len(skills), "sandbox_templates": len(templates)}


# --------------------------------------------------------------------------- main

def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--strict", action="store_true", help="require the marker list; flagged records keep their previous clean version or are withheld (see .cache/quarantine.json)")
    args = ap.parse_args()
    if args.strict and not MARKER_LIST:
        print("strict: no upstream marker list (set SANDBASE_UPSTREAM_MARKERS or SANDBASE_UPSTREAM_MARKERS_FILE)", file=sys.stderr)
        return 2

    meta = json.loads((RAW / "meta.json").read_text(encoding="utf-8"))
    listing = json.loads((RAW / "list.json").read_text(encoding="utf-8"))
    exclude = set(CONFIG["exclude_models"])
    review = {"flags": {}, "dropped_outputs": 0, "excluded": sorted(exclude)}

    records: dict[str, dict] = {}
    for item in listing:
        if item["name"] in exclude or not item.get("enabled", True):
            continue
        raw = json.loads((RAW / "models" / f"{item['id']}.json").read_text(encoding="utf-8"))
        if raw["name"] in exclude or not raw.get("enabled", True):
            continue
        rec = build_record(raw, review)
        if raw["type"] in ("llm", "embedding") and (item.get("context_length") or 0) > 0:
            rec["context_length"] = item["context_length"]
        records[raw["name"]] = rec
    attach_price_examples(records)

    # A record with an unresolved flag is never published. With --strict the rest of the
    # catalog still ships: the flagged record keeps its last published (clean) version, or
    # is withheld if it is new. The run is then marked failed so the record gets fixed.
    blocking = {n: [f for f in fl if not f.startswith("info:")] for n, fl in review["flags"].items()}
    blocking = {n: fl for n, fl in blocking.items() if fl}
    quarantined: dict[str, str] = {}
    if args.strict:
        for name in sorted(blocking):
            prev = ROOT / catalog_record_path(name)
            old = json.loads(prev.read_text(encoding="utf-8")) if prev.exists() else None
            previous = json.dumps(old, ensure_ascii=False)
            if old and not MARKERS.search(previous) and not CREDENTIAL_PATTERN.search(previous):
                records[name] = old
                quarantined[name] = "kept previous version"
            else:
                records.pop(name, None)
                quarantined[name] = "withheld"

    model_paths = model_file_stems(records)
    platforms = platform_stems(r.get("vendor") or "Other" for r in records.values())
    shutil.rmtree(OUT, ignore_errors=True)
    OUT.mkdir(parents=True)

    title_counts = Counter(map(title_key, records.values()))
    generated_at = meta["fetched_at"]
    for name, rec in records.items():
        stem = model_paths[name]
        path = OUT / "catalog" / "models" / f"{stem}.json"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(rec, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        doc = OUT / "docs" / "models" / f"{stem}.md"
        doc.parent.mkdir(parents=True, exist_ok=True)
        depth = name.count("/")
        # render_md writes repo-root links as ../../<path>; rebase them for the page's depth
        platform = platforms[rec.get("vendor") or "Other"]
        markdown = render_md(rec, platform, distinguish=title_counts[title_key(rec)] > 1).replace("](../../", "](" + "../" * (depth + 2))
        doc.write_text(localize_catalog_links(markdown, name, model_paths), encoding="utf-8")

    index = {
        "catalog_version": CATALOG_VERSION,
        "generated_at": generated_at,
        "base_url": BASE_URL,
        "count": len(records),
        "counts_by_type": dict(Counter(r["type"] for r in records.values()).most_common()),
        "models": [{
            "name": r["name"], "display_name": r["display_name"], "type": r["type"], "vendor": r.get("vendor"),
            "description": short(r.get("description", "")), "tags": r.get("tags", []), "modes": r["modes"],
            "endpoint": next(iter(r["endpoints"].values())), "price": catalog_price(r),
            **({"status": r["status"]} if r.get("status") else {}),
            **required_summary(r),
            "record": f"catalog/models/{model_paths[r['name']]}.json",
        } for r in sorted(records.values(), key=lambda r: (r["type"], r["name"]))],
    }
    fq = [r["pricing"]["free_quota"] for r in records.values() if r["pricing"].get("free_quota")]
    if fq:
        index["free_quota"] = {"apis": len(fq), "daily_calls_per_org": max(x.get("daily_calls_per_org") or 0 for x in fq),
                               "note": "Shared across all free-quota APIs per organization; resets 00:00 UTC."}
    platform_counts = build_platform(generated_at)
    if platform_counts:
        index["platform"] = {**platform_counts, "files": ["catalog/skills.json", "catalog/sandbox.json"]}
    (OUT / "catalog" / "index.json").write_text(json.dumps(index, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    write_free_index(index)
    priced_models = write_text_prices(records, generated_at)

    write_browse_index(index, model_paths, priced_models)
    write_platform_pages(records, generated_at)
    write_exports(records, generated_at)
    oa = build_openapi(records, generated_at)
    (OUT / "openapi").mkdir(exist_ok=True)
    (OUT / "openapi" / "sandbase.openapi.json").write_text(json.dumps(oa, ensure_ascii=False) + "\n", encoding="utf-8")

    # internal review report
    rv = ["# Publishing review (internal, not published)", "", f"Generated {generated_at}. Records: {len(records)}.",
          f"Example outputs dropped (third-party content or non-SandBase media hosts): {review['dropped_outputs']}.", "",
          "Resolve each item via config/publish.json (exclude_models / description_overrides / readme_overrides).", ""]
    groups = defaultdict(list)
    for name, fl in sorted(review["flags"].items()):
        for f in fl:
            groups[re.sub(r" in .*", "", f)].append((name, f))
    for g, items in sorted(groups.items(), key=lambda kv: -len(kv[1])):
        rv += [f"## {g} ({len(items)})", ""]
        rv += [f"- `{n}`: {f}" for n, f in items[:200]]
        rv.append("")
    (ROOT / ".cache" / "review.md").write_text("\n".join(rv), encoding="utf-8")

    update_readme_counts(index)
    write_llms_txt(index)
    size = (OUT / "openapi" / "sandbase.openapi.json").stat().st_size
    print(f"records: {len(records)}  flagged: {len(review['flags'])}  openapi: {size/1e6:.1f} MB")
    print("by type:", index["counts_by_type"])
    print("pricing models:", dict(Counter(r["pricing"].get("model") for r in records.values())))
    print("with price_examples:", sum(1 for r in records.values() if r["pricing"].get("price_examples")))
    print("blocking review items:", len(blocking))
    if blocking and not args.strict:
        print("not --strict: flagged records were written as-is; do not publish this build", file=sys.stderr)
    # names only: the flag text itself (which marker matched) stays in .cache/review.md
    (ROOT / ".cache" / "quarantine.json").write_text(json.dumps(quarantined, indent=1) + "\n", encoding="utf-8")
    for name, what in quarantined.items():
        print(f"quarantined: {name} ({what})")
    publish_outputs()
    return 0


if __name__ == "__main__":
    sys.exit(main())
