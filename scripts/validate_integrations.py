#!/usr/bin/env python3
"""Validate integration proposals under integrations/<vendor>/<capability>/integration.yaml.

    pip install pyyaml jsonschema
    python scripts/validate_integrations.py                 # all proposals
    python scripts/validate_integrations.py path/to/integration.yaml ...

Checks: JSON Schema, folder/id consistency, no clash with an existing catalog name,
no credentials, async fields present, input_schema is valid JSON Schema, example size.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator, SchemaError

ROOT = Path(__file__).resolve().parent.parent
SCHEMA = json.loads((ROOT / "integrations" / "schema" / "integration.schema.json").read_text(encoding="utf-8"))
SECRET_PATTERNS = [
    re.compile(r"\b(sk|pk|rk)[-_][A-Za-z0-9]{16,}"),
    re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    re.compile(r"\bgh[pousr]_[A-Za-z0-9]{30,}"),
    re.compile(r"\bey[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}"),  # JWT
    re.compile(r"(?i)(api[_-]?key|secret|token|password)\s*[:=]\s*['\"]?[A-Za-z0-9_\-]{16,}"),
]
MAX_EXAMPLE_BYTES = 32 * 1024


def existing_names() -> set[str]:
    index = ROOT / "catalog" / "index.json"
    if not index.exists():
        return set()
    return {m["name"] for m in json.loads(index.read_text(encoding="utf-8"))["models"]}


# unit_field counts the declared billing unit. Only flag explicit time
# suffixes, leaving generic counters and provider-specific units to review.
TIME_UNITS = {
    alias: name
    for name, aliases in (
        ("millisecond", ("ms", "msec")),
        ("second", ("sec", "secs")),
        ("minute", ("min", "mins")),
        ("hour", ("hr", "hrs")),
    )
    for alias in (name, name + "s", *aliases)
}


def check_unit(pricing: dict) -> list[str]:
    if pricing["model"] != "per_unit":
        return []
    unit = pricing.get("unit", "").strip().lower()
    field = pricing.get("unit_field", "").strip()
    if not unit or not field:
        return ["pricing.unit and pricing.unit_field are required for per_unit"]
    leaf = field.rsplit(".", 1)[-1]
    suffix = re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", leaf).rsplit("_", 1)[-1].lower()
    measured = TIME_UNITS.get(suffix)
    billed = TIME_UNITS.get(unit)
    if billed and measured and billed != measured:
        return [f"pricing.unit_field indicates {measured}s but pricing.unit specifies {billed}s. "
                "Use a response field that counts the billed unit or express pricing.usd and "
                "pricing.unit in the field's unit. Verify the billing basis before converting."]
    return []


def schema_hint(err) -> str:
    """Describe constraints from the bundled schema, never the submitted value."""
    if err.validator == "required":
        return err.message  # Only the missing property name from the bundled schema.
    if err.validator == "additionalProperties":
        return "unexpected field. Allowed fields: " + ", ".join(err.schema.get("properties", {}))
    if err.validator == "enum":
        return "choose one of " + ", ".join(map(str, err.validator_value))
    if err.validator == "type":
        return f"expected type {err.validator_value}"
    return f"expected {err.validator} {err.validator_value}"


def check(path: Path, catalog: set[str]) -> list[str]:
    errors: list[str] = []
    raw = path.read_text(encoding="utf-8")
    for pat in SECRET_PATTERNS:
        if pat.search(raw):
            return ["looks like it contains a credential; remove it (maintainers arrange access)"]
    try:
        doc = yaml.safe_load(raw)
    except yaml.YAMLError as exc:
        mark = getattr(exc, "problem_mark", None)
        location = f" at line {mark.line + 1}, column {mark.column + 1}" if mark else ""
        return [f"invalid YAML{location}. Check indentation, quotes and brackets."]
    if not isinstance(doc, dict):
        return ["top level must be a mapping"]

    for err in sorted(Draft202012Validator(SCHEMA).iter_errors(doc), key=lambda e: tuple(map(str, e.path))):
        parts = list(err.path)
        if parts[:2] == ["execution", "status_map"] and len(parts) > 2:
            parts[2:] = ["*"]  # Provider-defined keys can contain private data.
        where = "/".join(map(str, parts)) or "(root)"
        if err.validator == "not" and err.instance == "model" and where.startswith("input_schema/"):
            errors.append(f"{where}: top-level 'model' is reserved for SandBase routing. "
                          "Bind a fixed upstream model at the provider endpoint. "
                          "See integrations/README.md#gateway-routing.")
        else:
            errors.append(f"{where}: {schema_hint(err)}")
    if errors:
        return errors

    rel = path.parent.relative_to(ROOT / "integrations").as_posix()
    if rel != doc["id"]:
        errors.append(f"folder integrations/{rel}/ must match id '{doc['id']}'")
    if doc["id"] in catalog:
        errors.append(f"'{doc['id']}' already exists in the catalog; pick another id or open an issue to update it")

    auth = doc["request"]["auth"]
    if auth["type"] in ("header", "query") and not auth.get("name"):
        errors.append("request.auth.name is required for header/query auth")
    ex = doc["execution"]
    if ex["mode"] == "async":
        for field in ("poll_path", "task_id_field", "status_field", "status_map"):
            if field not in ex:
                errors.append(f"execution.{field} is required for async APIs")
    pricing = doc["pricing"]
    if pricing["model"] != "free" and "usd" not in pricing:
        errors.append("pricing.usd is required unless pricing.model is free")
    errors.extend(check_unit(pricing))

    try:
        Draft202012Validator.check_schema(doc["input_schema"])
    except SchemaError as exc:
        errors.append(f"input_schema is not valid JSON Schema. Check the {exc.validator} constraint.")
    if "output_example" in doc and len(json.dumps(doc["output_example"])) > MAX_EXAMPLE_BYTES:
        errors.append("output_example is larger than 32 KiB; trim it")
    return errors


def main(argv: list[str]) -> int:
    base = ROOT / "integrations"
    template = base / "_template"
    paths = [Path(p) for p in argv] if argv else sorted(
        p for p in base.glob("**/integration.yaml") if template not in p.parents)
    catalog = existing_names()
    failed = 0
    for path in paths:
        rel = path
        try:
            p = path.resolve()
            if not p.is_relative_to(base):
                errs = ["Choose a proposal inside integrations/<vendor>/<capability>/."]
            elif p.is_relative_to(template):
                errs = ["Copy the template to integrations/<vendor>/<capability>/integration.yaml first."]
            else:
                rel = p.relative_to(ROOT)
                errs = check(p, catalog)
        except FileNotFoundError:
            errs = ["Proposal not found. Check the path to integration.yaml."]
        except IsADirectoryError:
            errs = ["Provide the file path including integration.yaml."]
        except UnicodeDecodeError:
            errs = ["Save the proposal as UTF-8."]
        except OSError as exc:
            errs = [f"Cannot read proposal ({exc.strerror}). Check the path and permissions."]
        if errs:
            failed += 1
            print(f"FAIL {rel}")
            for e in errs:
                print(f"  - {e}")
        else:
            print(f"ok   {rel}")
    if not paths:
        print("no integration proposals found")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
