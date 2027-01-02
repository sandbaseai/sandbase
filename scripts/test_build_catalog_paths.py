"""Offline regressions for Windows-safe catalog paths and generated links."""
from __future__ import annotations

import json
import re
import subprocess
import sys
import unittest
from pathlib import Path, PurePosixPath
from urllib.parse import quote

from build_catalog import catalog_record_path, model_file_stem, model_file_stems

ROOT = Path(__file__).resolve().parent.parent
WINDOWS_FORBIDDEN = set('<>:"/\\|?*')
WINDOWS_RESERVED = {
    "CON", "PRN", "AUX", "NUL",
    *(f"COM{i}" for i in range(1, 10)),
    *(f"LPT{i}" for i in range(1, 10)),
}


def assert_windows_safe(test: unittest.TestCase, relative_path: str) -> None:
    for component in PurePosixPath(relative_path).parts:
        test.assertNotIn(component, (".", "..", ""))
        test.assertFalse(any(char in WINDOWS_FORBIDDEN or ord(char) < 32 for char in component), component)
        test.assertFalse(component.endswith((" ", ".")), component)
        test.assertNotIn(component.split(".", 1)[0].upper(), WINDOWS_RESERVED, component)


class CatalogPriceTests(unittest.TestCase):
    def test_quota_claim_requires_positive_api_metadata(self):
        from build_catalog import reconcile_quota_copy
        claim = "It is included in the daily free quota of each organization."
        price = "$0.01 per successful call. Failed calls are not charged."
        original = price + " " + claim + "\n"
        for pricing in ({}, {"free_quota": {"eligible": False}}):
            self.assertEqual(reconcile_quota_copy("api", original, pricing), price + "\n")
        eligible = {"free_quota": {"eligible": True}}
        self.assertEqual(reconcile_quota_copy("api", original, eligible), original)
        self.assertEqual(reconcile_quota_copy("llm", original, {}), original)
        negative = "It is not part of the daily free quota."
        self.assertEqual(reconcile_quota_copy("api", negative, {}), negative)

    def test_published_api_quota_copy_matches_index(self):
        claim = "It is included in the daily free quota of each organization."
        for row in json.loads((ROOT / "catalog/index.json").read_text(encoding="utf-8"))["models"]:
            if row["type"] != "api" or row["price"].get("free_quota"):
                continue
            record = ROOT / row["record"]
            page = ROOT / "docs" / record.relative_to(ROOT / "catalog").with_suffix(".md")
            for path in (record, page):
                self.assertNotIn(claim, path.read_text(encoding="utf-8"), str(path))


    def test_reference_price_is_not_a_fixed_fee(self):
        from build_catalog import price_line
        price = dict(model="formula", formula="params.seconds * 0.1", reference_price=0.5)
        self.assertEqual(price_line(price), "variable (reference: $0.5)")
        self.assertEqual(price_line(dict(model="per_call", per_call=0.5)), "$0.5 per call")

    def test_formula_examples_are_not_price_limits(self):
        from build_catalog import price_line
        price = dict(model="formula", formula="params.size * 0.18",
                     price_examples=[{"usd": 10.92}, {"usd": 2.16}])
        self.assertIn("$2.16–$10.92 per run in these examples", price_line(price))
        self.assertIn("outside this range", price_line(price))
        price["price_examples"].pop()
        self.assertIn("$10.92 per run in this example", price_line(price))
        self.assertEqual(price_line({"model": "per_call", "per_call": 0.1}), "$0.1 per call")

    def test_constant_media_fee_takes_precedence_over_token_placeholders(self):
        from build_catalog import pricing_of, price_summary, price_line
        card = dict(prompt_token_price="0", completion_token_price="0", price_formula="0.04", base_price="0.04")
        price, _ = pricing_of(dict(type="audio", model_card=card))
        self.assertEqual(price["model"], "formula")
        self.assertNotIn("usd_per_million_tokens", price_summary(price))
        self.assertEqual(price_line(price), "$0.04 per run")
        for kind, changes in [("llm", {}), ("embedding", {"prompt_token_price": "0.1"}),
                              ("audio", {"completion_token_price": "1"}), ("audio", {"price_formula": "0"})]:
            other, _ = pricing_of(dict(type=kind, model_card={**card, **changes}))
            self.assertIn("per_million_tokens", other)


class ParameterPatternTests(unittest.TestCase):
    def test_table_patterns_keep_groups_and_alternation_literal(self):
        from build_catalog import format_table_patterns
        schema = {"properties": {"project": {"description": "Pattern: ^[a](b|c)$."}}}
        row = "| `project` | string | Yes | Pattern: ^[a](b/c)$. |"
        fenced = "\n```text\n" + row + "\n```"
        expected = row.replace("^[a](b/c)$", r"`^[a](b\|c)$`")
        result = format_table_patterns(row + fenced, schema)
        self.assertEqual(result, expected + fenced)
        self.assertEqual(format_table_patterns(result, schema), result)


class ReadmePlatformTests(unittest.TestCase):
    def test_platform_categories_respect_overrides_and_ambiguous_tags(self):
        from build_catalog import readme_categories
        cfg = json.loads((ROOT / "config/categories.json").read_text(encoding="utf-8"))
        for key in ("tags", "vendors"):
            values = [value for group in cfg[key].values() for value in group]
            self.assertEqual(len(values), len(set(values)), key)
        rows = [
            {"vendor": "Particle", "tags": ["sports"]},
            {"vendor": "Exchange", "tags": ["crypto", "stocks"]},
            {"vendor": "Mixed", "tags": ["developer"]},
            {"vendor": "Mixed", "tags": ["ecommerce"]},
            {"vendor": "Unknown"},
        ]
        groups = readme_categories(rows, cfg)
        self.assertEqual(groups["social"], {"Particle": 1})
        self.assertEqual(groups["finance"], {"Exchange": 1})
        self.assertEqual(groups["more"], {"Mixed": 2, "Unknown": 1})
        self.assertEqual(sum(sum(group.values()) for group in groups.values()), len(rows))

    def test_overview_counts_cover_the_snapshot(self):
        index = json.loads((ROOT / "catalog/index.json").read_text(encoding="utf-8"))
        api_count = sum(row["type"] == "api" for row in index["models"])
        for file, lang in (("README.md", "en"), ("README.zh-CN.md", "zh")):
            body = (ROOT / file).read_text(encoding="utf-8")
            section = body.split(f"<!-- inside:{lang} -->")[1].split(f"<!-- /inside:{lang} -->")[0]
            counts = [int(value.replace(",", "")) for value in re.findall(r"^\|[^|]+\| ([0-9,]+) \|", section, re.M)]
            self.assertEqual(counts[0], len(index["models"]) - api_count)
            self.assertEqual(sum(counts[1:]), api_count)

    def test_platform_links_use_exact_vendor_and_localized_api_filter(self):
        from collections import Counter
        from build_catalog import readme_platform_examples
        counts = Counter({"A & B": 9, "Two": 8, "Three": 7, "Four": 6})
        for locale in ("", "zh/"):
            row = readme_platform_examples(counts, {"A & B": "Alias"}, locale)
            self.assertIn(f"[Alias](https://sandbaseai.github.io/cli/{locale}catalog/"
                          "#filters=q=platform%3A%22A%20%26%20B%22&type=api)", row)
            self.assertEqual(row.count("&type=api"), 3)
            self.assertNotIn("Four", row)
        for vendor in ('a"b', 'x' * 256):
            self.assertEqual(readme_platform_examples(Counter([vendor]), {}, ""), vendor)


class ModelPathTests(unittest.TestCase):
    def test_unique_model_headings(self):
        seen = set()
        for page in (ROOT / "docs/models").rglob("*.md"):
            with page.open(encoding="utf-8") as source:
                title = " ".join(source.readline().casefold().split())
            self.assertNotIn(title, seen, page)
            seen.add(title)

    def test_encodes_windows_forbidden_characters_and_escape_marker(self):
        self.assertEqual(model_file_stem("deepseek/model:free"), "deepseek/model~3Afree")
        self.assertEqual(model_file_stem("deepseek/model~3Afree"), "deepseek/model~7E3Afree")
        self.assertNotEqual(
            model_file_stem("deepseek/model:free"),
            model_file_stem("deepseek/model~3Afree"),
        )

    def test_handles_reserved_names_and_trailing_dots(self):
        self.assertEqual(model_file_stem("vendor/CON"), "vendor/~43ON")
        self.assertEqual(model_file_stem("vendor/COM1.json"), "vendor/~43OM1.json")
        self.assertEqual(model_file_stem("vendor/model."), "vendor/model~2E")
        for value in ("vendor/CON", "vendor/COM1.json", "vendor/model."):
            assert_windows_safe(self, model_file_stem(value) + ".json")

    def test_rejects_case_insensitive_filename_collisions(self):
        with self.assertRaisesRegex(ValueError, "same Windows path"):
            model_file_stems(["Vendor/model", "vendor/model"])

    def test_catalog_records_and_generated_markdown_links_resolve(self):
        index = json.loads((ROOT / "catalog" / "index.json").read_text(encoding="utf-8"))
        stems = model_file_stems(row["name"] for row in index["models"])

        for row in index["models"]:
            record_path = row["record"]
            self.assertEqual(record_path, catalog_record_path(row["name"]))
            assert_windows_safe(self, record_path)
            record_file = ROOT.joinpath(*PurePosixPath(record_path).parts)
            self.assertTrue(record_file.is_file(), record_path)
            record = json.loads(record_file.read_text(encoding="utf-8"))
            self.assertEqual(record["name"], row["name"], record_path)

            expected_doc = f"docs/models/{stems[row['name']]}.md"
            doc_file = ROOT.joinpath(*PurePosixPath(expected_doc).parts)
            self.assertTrue(doc_file.is_file(), expected_doc)
            relative_record = "../" * (row["name"].count("/") + 2) + record_path
            content = doc_file.read_text(encoding="utf-8")
            if row.get("status") == "coming_soon":
                self.assertIn("**Coming soon.**", content)
                self.assertNotIn("## Call it", content)
                self.assertNotIn("sandbaseai.github.io/cli/api-key/", content)
                self.assertNotIn("callable with", content)
                self.assertNotIn("```", content)
            else:
                example = content.split("## Call it\n", 1)[1].split("## Details", 1)[0]
                key_guide = "https://sandbaseai.github.io/cli/api-key/?model=" + quote(row["name"], safe="")
                for section in ("format", "sdk"):
                    self.assertIn(f"]({key_guide}#{section})", example, expected_doc)
                if row["type"] == "embedding":
                    self.assertEqual(example.count("/v1/embeddings"), 4)
                    self.assertNotIn("/v1/run", example)
                    self.assertIn('"input": "hello"', example)
                else:
                    python = example.split("```python\n", 1)[1].split("\n```", 1)[0]
                    compile(python, expected_doc, "exec")
                    self.assertIn("```go\npackage main", example)
                    self.assertIn("func main()", example)
                    self.assertNotIn("c, _ :=", example)
                    if row["type"] == "llm":
                        self.assertIn("import os", python)
                    else:
                        self.assertIn('from "./dist/index.js"', example)
                        self.assertIn("result.output ?? result.outputs", example)
                        self.assertIn('result.get("output")', python)
            self.assertIn(f"]({relative_record})", content)
            self.assertIn(f"?model={quote(row['name'], safe='')}#inspect", content)
            self.assertIn(f"docs/INDEX.md#{row['type']})", content)

        docs_index = (ROOT / "docs" / "INDEX.md").read_text(encoding="utf-8")
        for target in re.findall(r"\]\((models/[^)]+\.md)\)", docs_index):
            self.assertTrue((ROOT / "docs" / target).is_file(), target)

        for page in (ROOT / "docs" / "platforms").glob("*.md"):
            content = page.read_text(encoding="utf-8")
            if "## Quick start" in content:
                self.assertIn("[Get an API key](https://www.sandbase.ai/console/keys)", content, page)
            for target in re.findall(r"\]\((\.\./models/[^)]+\.md)\)", content):
                resolved = page.parent.joinpath(*PurePosixPath(target).parts)
                self.assertTrue(resolved.is_file(), f"{page.relative_to(ROOT)} -> {target}")

        for page in (ROOT / "docs" / "models").rglob("*.md"):
            content = page.read_text(encoding="utf-8")
            for target in re.findall(r"\]\(((?:\.\./)+catalog/models/[^)]+\.json)\)", content):
                resolved = page.parent.joinpath(*PurePosixPath(target).parts)
                self.assertTrue(resolved.is_file(), f"{page.relative_to(ROOT)} -> {target}")

    def test_store_references_resolve_to_published_model_pages(self):
        from build_catalog import localize_catalog_links
        stems = {"a/b/query": "a/b/query", "a/b/detail": "a/b/detail", "x/chat:free": "x/chat~3Afree"}
        code = "```json\n[example](/apis/a/b/detail)\n```\n"
        text = "[More](/apis/a/b/detail) [Chat](/models/x/chat:free) [Missing](/apis/not/published)\n"
        expected = "[More](detail.md) [Chat](../../x/chat~3Afree.md) Missing\n"
        self.assertEqual(localize_catalog_links(text + code, "a/b/query", stems), expected + code)
        for page in (ROOT / "docs/models").rglob("*.md"):
            content = page.read_text(encoding="utf-8")
            prose = re.sub(r"^```[^\n]*\n.*?^```", "", content, flags=re.M | re.S)
            self.assertNotRegex(prose, r"\]\(/(?:apis|models|reference|guides)/", str(page))
            for target in re.findall(r"\]\(([^):# ]+\.md)(?:#[^)]*)?\)", prose):
                self.assertTrue((page.parent / target).is_file(), f"{page} -> {target}")

    def test_related_model_links_are_scoped_and_safe_to_regenerate(self):
        from build_catalog import localize_catalog_links
        names = ["a/b/query", "a/b/detail", "x/chat:free"]
        stems = model_file_stems(names)
        header = "Outside `a/b/detail`\n### Also on SandBase\n"
        related = "Related: `a/b/detail`, `x/chat:free`, `a/b/query`, `missing/id`.\n"
        tail = "~~~sh\n`a/b/detail`\n~~~\n```sh\n`a/b/detail`\n```\n### Other\n`a/b/detail`\n"
        result = localize_catalog_links(header + related + tail, names[0], stems)
        self.assertEqual(result, header + "Related: [`a/b/detail`](detail.md), "
                         "[`x/chat:free`](../../x/chat~3Afree.md), `a/b/query`, `missing/id`.\n" + tail)
        self.assertEqual(localize_catalog_links(result, names[0], stems), result)

    def test_import_example_shows_a_model_with_an_encoded_filename(self):
        model_id = "deepseek/deepseek-v4.1-flash:free"
        result = subprocess.run(
            [sys.executable, str(ROOT / "examples" / "python" / "import_catalog.py"), "--show", model_id],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=False, encoding="utf-8",
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        details = json.loads(result.stdout.split("\nparameters:", 1)[0])
        self.assertEqual(details["name"], model_id)


class RequiredInputsTest(unittest.TestCase):
    def test_one_way_travel_dates(self):
        from build_catalog import TRAVEL_SEARCHES, sample_body, snippets_run, travel_date

        for name in TRAVEL_SEARCHES:
            rec = json.loads((ROOT / "catalog/models" / (name + ".json")).read_text(encoding="utf-8"))
            body = {"model": name, **sample_body(rec)}
            if name in {"google-flights/search", "naver/flights"}:
                self.assertEqual(body["type"], "2")
            day = travel_date(body)
            self.assertTrue(day, name)
            text = "\n".join(snippets_run(name, body))
            self.assertNotIn(day, text)
            for expression in ("$outbound", "timedelta(days=14)", "Date.now()", "AddDate(0, 0, 14)"):
                self.assertIn(expression, text)
            self.assertFalse(travel_date({**body, "return_date": day}))

    def test_weather_measurements(self):
        from unittest.mock import patch
        from build_catalog import sample_body

        coords = {"latitude": "52.52", "longitude": "13.41"}
        for endpoint, field, value in (("forecast", "current", "temperature_2m,wind_speed_10m"),
                                       ("air-quality", "hourly", "pm10,pm2_5")):
            rec = json.loads((ROOT / "catalog/models/open-meteo" / f"{endpoint}.json").read_text(encoding="utf-8"))
            self.assertEqual(sample_body(rec)[field], value)
            for invalid in ({field: value}, {**coords, field: value, "unknown": 1}, {**coords, field: []}):
                with patch("build_catalog.documented_body", return_value=invalid):
                    self.assertEqual(set(sample_body(rec)), set(coords))

    def test_media_quickstarts_skip_empty_previews_and_preserve_source_examples(self):
        from build_catalog import sample_body
        for kind, params in [("audio", {"inputs": [{"text": "Hello", "voice": "Daniel"}]}),
                             ("image", {"images": ["https://example.org/photo.jpg"]}),
                             ("video", {"prompt": "Clouds"})]:
            rec = {"type": kind, "examples": [{"input": {}}, {"input": params}]}
            self.assertEqual(sample_body(rec), params)
            self.assertEqual(rec["examples"][0]["input"], {})
        rec = {"type": "audio", "name": "alibaba/qwen-3-tts/0.6b",
               "input_schema": {"properties": {"text": {"type": "string"}}},
               "examples": [{"input": {"prompt": "Very happy."}}]}
        self.assertTrue(sample_body(rec)["text"])
        self.assertEqual(rec["examples"][0]["input"], {"prompt": "Very happy."})
        rec["examples"][0]["input"]["text"] = "Keep me"
        self.assertEqual(sample_body(rec)["text"], "Keep me")

    def test_source_media_examples_without_required_fields(self):
        from build_catalog import sample_body, snippets_run
        for name, kind, key, note in [
            ("google/gemini-omni-flash/1.2/upscale", "video", "video", "15 seconds"),
            ("mureka/song/transcribe", "audio", "audio", "exactly one source"),
        ]:
            rec = {"type": kind, "name": name, "input_schema": {"properties": {key: {"type": "string"}}}}
            body = sample_body(rec)
            self.assertEqual(body, {key: f"<{key}>"})
            self.assertIn(note, "\n".join(snippets_run(name, {"model": name, **body})))
            rec["examples"] = [{"input": {key: "source"}}]
            self.assertEqual(sample_body(rec), {key: "source"})
        images = {"human_image_url": "person.png", "garment_image_url": "shirt.png"}
        props = {key: {"examples": [url]} for key, url in images.items()}
        self.assertEqual(sample_body({"type": "image", "name": "sandbase-ai/cat-vton",
                                     "input_schema": {"properties": props}}), images)

    def test_search_and_review_quickstarts_supply_an_alternative(self):
        from build_catalog import sample_body, required_summary
        for name, expected in [("channel3/search", {"query": "running shoes"}),
                               ("google-maps/reviews", {"place_id": "<place_id>"})]:
            rec = json.loads((ROOT / "catalog/models" / (name + ".json")).read_text(encoding="utf-8"))
            self.assertEqual(sample_body(rec), expected)
            summary = required_summary(rec)
            self.assertNotIn("required_inputs", summary)
            for lang in ("en", "zh"):
                self.assertIn(next(iter(expected)), summary["input_rules"][0][lang])

    def test_original_urls_in_api_quickstarts(self):
        from build_catalog import sample_body
        archive = "https://static.sandbase.ai/examples/demo/input/page.bin"
        url = "https://example.org/video/123"
        rec = {"name": "demo/video", "type": "api", "examples": [{"input": {"url": archive, "id": "999"}}],
               "input_schema": {"properties": {"url": {"type": "string", "example": url},
                                               "id": {"type": "string"}}}}
        self.assertEqual(sample_body(rec)["url"], archive)
        request = {"url": url, "id": "123"}
        rec["readme"] = "curl -d '" + json.dumps(request) + "'"
        self.assertEqual(sample_body(rec), request)
        self.assertEqual(rec["examples"][0]["input"]["url"], archive)
        rec["input_schema"]["properties"]["url"]["example"] = "https://example.org/other"
        self.assertEqual(sample_body(rec)["url"], archive)
        exa = json.loads((ROOT / "catalog/models/exa/contents.json").read_text(encoding="utf-8"))
        self.assertEqual(sample_body(exa)["ids"], exa["input_schema"]["properties"]["ids"]["example"])
        self.assertTrue(sample_body(exa)["text"])

    def test_documented_alternatives_are_not_individually_required(self):
        from build_catalog import sample_body
        props = {"image_url": {"type": "string"}, "url": {"type": "string"},
                 "limit": {"type": "integer", "minimum": 1}}
        rec = {"type": "api", "input_schema": {"required": [], "properties": props}}
        for body in ({"image_url": "https://example.org/image.png"}, {"url": "product", "limit": 2}):
            rec["readme"] = "curl -d '" + json.dumps(body) + "'"
            self.assertEqual(sample_body(rec), body)
        for bad in ({"other": 2}, {"limit": False}, {"limit": 0}, {"image_url": "<image_url>"}):
            rec["readme"] = "curl -d '" + json.dumps({"url": "x", **bad}) + "'"
            self.assertEqual(sample_body(rec), {})
        rec["examples"] = [{"input": {}}]
        props["targets"] = {"type": "array", "items": {"type": "object"}}
        body = {"targets": [{"domain": "example.org"}]}
        rec["readme"] = "curl -d '" + json.dumps(body) + "'"
        self.assertEqual(sample_body(rec), body)
        rec["examples"] = [{"input": {"url": "preferred"}}]
        self.assertEqual(sample_body(rec), {"url": "preferred"})

    def test_credential_like_metadata_blocks_publication_without_logging_value(self):
        from build_catalog import build_record
        marker = "key-" + "a1" * 16
        review = {"flags": {}, "dropped_outputs": 0}
        raw = {"type": "api", "name": "demo/search", "model_card": {"readme": "Example " + marker}}
        build_record(raw, review)
        self.assertIn("possible credential in record", review["flags"][raw["name"]])
        self.assertNotIn(marker, json.dumps(review))

    def test_bing_image_example_and_readme_stay_in_sync(self):
        from build_catalog import build_record, sample_body
        old = "https://upload.wikimedia.org/wikipedia/commons/thumb/a/a7/Camponotus_flavomarginatus_ant.jpg/320px-Camponotus_flavomarginatus_ant.jpg"
        from build_catalog import CONFIG, sample_value
        fixed = CONFIG["quickstart_images"]["google/lens"]
        self.assertTrue(fixed.startswith("https://static.sandbase.ai/examples/"))
        self.assertEqual(sample_value("url", {"example": "https://i.imgur.com/HBrB8p0.png"},
                                      {"name": "google/lens"}, {}), fixed)
        thumbnail = old.replace("/320px-", "/500px-")
        for url, expected in [(old, fixed), (thumbnail, fixed), (fixed, fixed), ("https://example.org/new.jpg", "https://example.org/new.jpg")]:
            schema = {"type": "object", "required": ["image_url"],
                      "properties": {"image_url": {"type": "string", "example": url}}}
            raw = {"type": "api", "name": "bing/reverse-image", "model_card": {"readme": f"See {url}"},
                   "unified_schema": {"components": {"schemas": {"GenerationRequest": schema}}}}
            rec = build_record(raw, {"flags": {}, "dropped_outputs": 0})
            self.assertEqual(sample_body(rec)["image_url"], expected)
            self.assertEqual(rec["readme"], f"See {expected}")

    def test_lookup_ids_are_explicit_placeholders(self):
        from build_catalog import snippets_run
        for field in ("property_token", "rank_key"):
            body = {"model": "demo/test", field: "sample-id"}
            text = "\n".join(snippets_run(body["model"], body))
            self.assertEqual(text.count(f"<{field}>"), 5)
            self.assertNotIn("sample-id", text)
            self.assertEqual(body[field], "sample-id")

    def test_published_run_requests_match_field_types(self):
        import shlex

        def check(value, field, path):
            kind = field.get("type")
            types = {"array": (list,), "object": (dict,), "integer": (int,),
                     "number": (int, float), "boolean": (bool,), "string": (str,)}
            if isinstance(kind, str) and kind in types:
                self.assertIn(type(value), types[kind], path)
            if "enum" in field:
                self.assertIn(value, field["enum"], path)
            if type(value) in (int, float):
                from decimal import Decimal
                for key, compare in (("minimum", self.assertGreaterEqual), ("maximum", self.assertLessEqual),
                                     ("exclusiveMinimum", self.assertGreater), ("exclusiveMaximum", self.assertLess)):
                    if type(field.get(key)) in (int, float):
                        compare(value, field[key], path)
                if field.get("multipleOf"):
                    self.assertEqual(Decimal(str(value)) % Decimal(str(field["multipleOf"])), 0, path)
            if isinstance(value, (str, list)):
                unit = "Length" if isinstance(value, str) else "Items"
                self.assertGreaterEqual(len(value), field.get("min" + unit, 0), path)
                self.assertLessEqual(len(value), field.get("max" + unit, len(value)), path)
            if isinstance(value, dict):
                self.assertFalse(set(field.get("required") or []) - value.keys(), path)
                for key, child in value.items():
                    check(child, (field.get("properties") or {}).get(key) or {}, f"{path}.{key}")
            if isinstance(value, list) and isinstance(field.get("items"), dict):
                for child in value:
                    check(child, field["items"], path + "[]")

        for row in json.loads((ROOT / "catalog/index.json").read_text(encoding="utf-8"))["models"]:
            if row["type"] in ("embedding", "llm"):
                continue
            record = json.loads((ROOT / row["record"]).read_text(encoding="utf-8"))
            doc = (ROOT / row["record"].replace("catalog/", "docs/", 1)).with_suffix(".md")
            section = doc.read_text(encoding="utf-8").split("## Call it\n", 1)[1]
            command = section.split("```bash\n", 1)[1].split("\n```", 1)[0]
            args = shlex.split(command)
            body = json.loads(args[args.index("-d") + 1])
            self.assertEqual(body.pop("model"), row["name"])
            check(body, record.get("input_schema") or {}, row["name"])
            if "cookie" in body:
                self.assertIn("Private session data", section.split("```bash", 1)[0])

    def test_alternative_inputs_remain_grouped(self):
        from build_catalog import input_rules
        rule = input_rules({"anyOf": [{"required": ["prompt", "image"]}, {"required": ["draft_id"]}]})[0]
        self.assertIn("prompt + image or draft_id", rule["en"])
        self.assertIn("prompt + image 或 draft_id", rule["zh"])
        self.assertEqual(input_rules({"anyOf": [{"required": ["x"], "not": {}}]}), [])

    def test_index_matches_record_requirements(self):
        from build_catalog import input_rules
        index = json.loads((ROOT / "catalog/index.json").read_text(encoding="utf-8"))
        for row in index["models"]:
            record = json.loads((ROOT / row["record"]).read_text(encoding="utf-8"))
            required = (record.get("input_schema") or {}).get("required") or None
            self.assertEqual(row.get("required_inputs"), required, row["name"])
            rules = input_rules(record.get("input_schema") or {})
            self.assertEqual(row.get("input_rules", []), rules, row["name"])
            if rules:
                doc = (ROOT / row["record"].replace("catalog/", "docs/", 1)).with_suffix(".md")
                quickstart = doc.read_text(encoding="utf-8").split("## Call it", 1)[1].split("```bash", 1)[0]
                for rule in rules:
                    self.assertIn(rule["en"], quickstart)
                    self.assertTrue(rule["zh"])


class AssistantIndexTest(unittest.TestCase):
    def test_exa_search_preview_before_live_examples(self):
        import build_catalog
        record = json.loads((ROOT / "catalog/models/exa/search.json").read_text(encoding="utf-8"))
        link = "https://sandbaseai.github.io/cli/?model=exa%2Fsearch#preview"
        for page in (build_catalog.render_md(record, "exa"), (ROOT / "docs/models/exa/search.md").read_text(encoding="utf-8")):
            self.assertLess(page.index(link), page.index("## Call it"))
        self.assertNotIn(link, build_catalog.render_md(dict(record, name="exa/other"), "exa"))


    def test_embedding_schema_fallback(self):
        import build_catalog
        raw = {"name": "demo/vector", "type": "embedding", "model_card": {}}
        review = {"flags": {}, "dropped_outputs": 0}
        schema = build_catalog.build_record(raw, review)["input_schema"]
        self.assertEqual(schema["required"], ["input"])
        self.assertEqual(schema["properties"]["input"]["oneOf"],
                         [{"type": "string"}, {"type": "array", "items": {"type": "string"}}])
        upstream = {"type": "object", "properties": {"input": {"type": "string", "maxLength": 48}}}
        raw["unified_schema"] = {"components": {"schemas": {"GenerationRequest": upstream}}}
        self.assertEqual(build_catalog.build_record(raw, review)["input_schema"], upstream)

    def test_embedding_routes(self):
        spec = json.loads((ROOT / "openapi/sandbase.openapi.json").read_text(encoding="utf-8"))
        schema = spec["paths"]["/v1/embeddings"]["post"]["requestBody"]["content"]["application/json"]["schema"]
        self.assertEqual(set(schema["required"]), {"model", "input"})
        index = json.loads((ROOT / "catalog/index.json").read_text(encoding="utf-8"))
        names = {r["name"] for r in index["models"] if r["type"] == "embedding" and r.get("status") != "coming_soon"}
        self.assertEqual(set(schema["properties"]["model"]["examples"]), names)
        for row in index["models"]:
            if row["name"] in names:
                record = json.loads((ROOT / row["record"]).read_text(encoding="utf-8"))
                self.assertIn("input", row["required_inputs"])
                self.assertEqual(record["input_schema"]["required"], row["required_inputs"])
                self.assertIn("input", record["input_schema"]["properties"])
        self.assertTrue(names.isdisjoint(spec["components"]["schemas"]["RunRequest"]["discriminator"]["mapping"]))


    def test_record_lookup_in_assistant_index(self):
        import tempfile
        from unittest.mock import patch
        import build_catalog

        with tempfile.TemporaryDirectory() as directory, patch.object(build_catalog, "OUT", Path(directory)):
            build_catalog.write_llms_txt({"count": 1, "models": [{"vendor": "demo", "type": "llm"}]})
            guide = (Path(directory) / "llms.txt").read_text(encoding="utf-8")
            self.assertIn("`record`", guide)
            self.assertIn("catalog --client codex", guide)
            for locale in ("", "zh/"):
                self.assertIn(f"/cli/{locale}#connect", guide)
                self.assertIn(f"/cli/{locale}api-quota/#http-503", guide)
            self.assertIn("POST /v1/embeddings", guide)
            for repo, folder, names in (
                ("cli", "handbook", ("first-client", "price-check")),
                ("sandbase", "docs/guides", ("media-selection", "semantic-search")),
            ):
                for name in names:
                    for suffix in (".md", ".zh-CN.md"):
                        self.assertIn(f"https://raw.githubusercontent.com/sandbaseai/{repo}/main/{folder}/{name}{suffix}", guide)
            self.assertIn("--show bing/reverse-image --tool-name", guide)
            self.assertNotIn("Every non-LLM", guide)
            for target in ("/cli/catalog/", "/cli/zh/catalog/", "free-chat.md", "free-chat.zh-CN.md"):
                self.assertIn(target, guide)
            self.assertNotIn("catalog/models/<name>.json", guide)


class FreeIndexTest(unittest.TestCase):
    def test_free_chat_price_links_match_offline_examples(self):
        import build_catalog
        for name, section in build_catalog.FREE_CHAT_SECTIONS.items():
            record = json.loads((ROOT / catalog_record_path(name)).read_text(encoding="utf-8"))
            page = ROOT / "docs/models" / (model_file_stem(name) + ".md")
            text = page.read_text(encoding="utf-8")
            self.assertLess(text.index("Free model eligibility"), text.index("## Call it"))
            for suffix in ("", ".zh-CN"):
                guide = f"docs/guides/free-chat{suffix}.md"
                self.assertIn(f"](../../../{guide}#{section})", text)
                body = (ROOT / guide).read_text(encoding="utf-8")
                block = body.split("### " + section.capitalize() + "\n", 1)[1].split("\n##", 1)[0]
                self.assertIn(f"python3 examples/python/check_free_chat.py --model {name}\n", block)
                lang = "zh/" if suffix else ""
                help_url = f"https://sandbaseai.github.io/cli/{lang}free-models/?model={quote(name, safe='')}#http-402"
                self.assertLess(block.index(help_url), block.index(" --send"))
            for other in (dict(record, status="coming_soon"), dict(record, name=name[:-5])):
                generated = build_catalog.render_md(other, "deepseek")
                self.assertNotIn("Free model eligibility", generated)
                self.assertNotIn("free-chat.md#", generated)

    def test_free_image_preserves_suffix_in_billing_help(self):
        import build_catalog
        name = "sandbase/upscale-image-air:free"
        record = json.loads((ROOT / catalog_record_path(name)).read_text(encoding="utf-8"))
        page = ROOT / "docs/models" / (model_file_stem(name) + ".md")
        for text in (page.read_text(encoding="utf-8"), build_catalog.render_md(record, "sandbase")):
            self.assertLess(text.index("Removing it can select a paid model"), text.index("## Call it"))
            self.assertNotIn("free-chat.md#", text)
            for lang in ("", "zh/"):
                self.assertIn(f"https://sandbaseai.github.io/cli/{lang}free-models/?model={quote(name, safe='')}#http-402", text)
        paid = json.loads((ROOT / catalog_record_path(name[:-5])).read_text(encoding="utf-8"))
        self.assertNotIn("Free model eligibility", build_catalog.render_md(paid, "sandbase"))

    def test_free_index_matches_published_rows(self):
        import build_catalog
        from tempfile import TemporaryDirectory
        from unittest.mock import patch
        index = json.loads((ROOT / "catalog/index.json").read_text(encoding="utf-8"))
        with TemporaryDirectory() as directory, patch.object(build_catalog, "OUT", Path(directory)):
            output = Path(directory) / "catalog/free.json"
            output.parent.mkdir()
            build_catalog.write_free_index(index)
            self.assertEqual(output.read_bytes(), (ROOT / "catalog/free.json").read_bytes())
            index["models"] = [{"name": "a:free-preview"}, {"name": "b", "free_quota": 100}]
            build_catalog.write_free_index(index)
            self.assertEqual(json.loads(output.read_text(encoding="utf-8"))["models"], [])


class BrowseIndexTest(unittest.TestCase):
    def test_platform_paths_and_example_payloads(self):
        import shlex
        import build_catalog
        names = ["Minimax", "MiniMax", "minimax-2", "README", "CON"]
        stems = build_catalog.platform_stems(names)
        self.assertEqual(stems, build_catalog.platform_stems(reversed(names)))
        self.assertEqual(stems["Minimax"], "minimax")
        self.assertEqual(stems["minimax-2"], "minimax-2")
        self.assertEqual(len(set(stems.values())), len(names))
        self.assertNotIn("readme", stems.values())
        self.assertNotIn("con", stems.values())
        for kind, route, key in [("llm", "chat/completions", "messages"),
                                 ("embedding", "embeddings", "input"), ("api", "run", "query")]:
            value = "user's query " * 100
            rec = {"type": kind, "name": "example/test", "examples": [{"input": {"query": value}}]}
            endpoint, body = build_catalog.platform_body(rec)
            args = shlex.split("\n".join(build_catalog.curl_lines(endpoint, body, platform=True)))
            payload = json.loads(args[args.index("-d") + 1])
            self.assertEqual(endpoint, route)
            self.assertEqual(payload["model"], rec["name"])
            self.assertTrue(payload[key])
            if kind == "api":
                self.assertEqual(payload[key], value)

    def test_platform_examples_skip_planned_models(self):
        import tempfile
        from unittest.mock import patch
        import build_catalog

        base = dict(type="llm", vendor="Demo", pricing={}, description="")
        rows = [dict(base, name="demo/a", status="coming_soon"),
                dict(base, name="demo/b", tags=["coming-soon"]),
                dict(base, name="demo/c")]
        with tempfile.TemporaryDirectory() as tmp, patch.object(build_catalog, "OUT", Path(tmp)):
            for count in (2, 3):
                build_catalog.write_platform_pages({r["name"]: r for r in rows[:count]}, "test")
                page = (Path(tmp) / "docs/platforms/demo.md").read_text(encoding="utf-8")
                self.assertEqual(page.count("**Coming soon**"), 2)
                self.assertIn(f"{count - 2} available · 2 coming soon", page)
                if count == 2:
                    self.assertNotIn("```bash", page)
                    self.assertNotIn("#filters=", page)
                else:
                    self.assertIn('"model": "demo/c"', page)
                    self.assertIn("#filters=q=demo%2Fc", page)

    def test_category_links_reach_each_platform_once(self):
        from build_catalog import readme_categories, platform_stems
        rows = json.loads((ROOT / "catalog/index.json").read_text(encoding="utf-8"))["models"]
        cfg = json.loads((ROOT / "config/categories.json").read_text(encoding="utf-8"))
        groups = readme_categories([r for r in rows if r["type"] == "api"], cfg)
        stems = platform_stems(row["vendor"] for row in rows)
        expected = {stems[v]: cat for cat, counts in groups.items() for v in counts}
        directory = (ROOT / "docs/platforms/README.md").read_text(encoding="utf-8")
        seen = []
        for section in directory.split('<a name="category-')[1:]:
            cat = section.split('"')[0]
            self.assertIn(f"](#category-{cat})", directory)
            for stem in re.findall(r"^\| .*?\]\(([^)]+)\.md\) \|", section, re.M):
                self.assertEqual(expected.get(stem, "models"), cat, stem)
                seen.append(stem)
        self.assertCountEqual(seen, stems.values())
        for file in ("README.md", "README.zh-CN.md"):
            readme = (ROOT / file).read_text(encoding="utf-8")
            links = re.findall(r"docs/platforms/README.md#category-([a-z]+)", readme)
            self.assertCountEqual(links, set(expected.values()))

    def test_model_provider_shortcuts_include_mixed_platforms(self):
        from build_catalog import platform_stems
        rows = json.loads((ROOT / "catalog/index.json").read_text(encoding="utf-8"))["models"]
        models = {row["vendor"] for row in rows if row["type"] != "api"}
        data = {row["vendor"] for row in rows if row["type"] == "api"}
        stems = platform_stems(models | data)
        root = ROOT / "docs/platforms"
        intro = (root / "README.md").read_text(encoding="utf-8").split("| Category |")[0]
        links = re.findall(r"\]\(([^/)]+)\.md#([a-z-]+)\)", intro)
        self.assertCountEqual([stem for stem, _ in links], [stems[v] for v in models & data])
        for stem, anchor in links:
            page = (root / f"{stem}.md").read_text(encoding="utf-8")
            self.assertNotIn(anchor, ("data-apis", "quick-start"))
            self.assertIn(f"](#{anchor})", page)
        if models & data and models - data:
            self.assertIn(f"[{len(models - data)} more · 其他模型提供商](#category-models)", intro)

    def test_platform_spelling_variants_link_to_separate_listings(self):
        from collections import Counter, defaultdict
        from build_catalog import md_escape, platform_stems
        root = ROOT / "docs/platforms"
        counts = Counter(r["vendor"] for r in json.loads((ROOT / "catalog/index.json").read_text(encoding="utf-8"))["models"])
        stems = platform_stems(counts)
        groups = defaultdict(set)
        for vendor in counts:
            groups[vendor.casefold()].add(vendor)
        for vendor in counts:
            others = groups[vendor.casefold()] - {vendor}
            page = (root / f"{stems[vendor]}.md").read_text(encoding="utf-8")
            self.assertEqual("Also listed under" in page, bool(others), vendor)
            for name in others:
                self.assertIn(f"[{md_escape(name)} ({counts[name]})]({stems[name]}.md)", page)

    def test_platform_search_links_match_vendor_counts(self):
        from collections import Counter
        rows = json.loads((ROOT / "catalog/index.json").read_text(encoding="utf-8"))["models"]
        directory = (ROOT / "docs/platforms/README.md").read_text(encoding="utf-8")
        for vendor, count in Counter(row["vendor"] for row in rows).items():
            query = quote(f'platform:"{vendor}"', safe="")
            link = f"[Search {count}](https://sandbaseai.github.io/cli/catalog/#filters=q={query})"
            chinese = f"[中文搜索](https://sandbaseai.github.io/cli/zh/catalog/#filters=q={query})"
            self.assertEqual(directory.count(f"{link} · {chinese}"), 1, vendor)

    def test_platform_category_shortcuts_match_snapshot(self):
        from build_catalog import platform_category
        root = ROOT / "docs/platforms"
        directory = (root / "README.md").read_text(encoding="utf-8")
        rows = json.loads((ROOT / "catalog/index.json").read_text(encoding="utf-8"))["models"]
        kinds = {row["name"]: row["type"] for row in rows}
        for page in root.glob("*.md"):
            content = page.read_text(encoding="utf-8")
            ids = re.findall(r"\[`([^`]+)`\]\(\.\./models/", content)
            categories = {kinds[name] for name in ids}
            if len(categories) < 2:
                continue
            for kind in categories:
                label = platform_category(kind)
                anchor = label.lower().replace(" ", "-")
                expected = [name for name in ids if kinds[name] == kind]
                title = f"{label} ({len(expected)})"
                self.assertIn(f"[{title}]({page.name}#{anchor})", directory)
                self.assertIn(f"[{title}](#{anchor})", content)
                section = content.split(f"## {label}\n", 1)[1].split("\n## ", 1)[0]
                self.assertEqual(re.findall(r"\[`([^`]+)`\]\(\.\./models/", section), sorted(expected))
            if "api" in categories:
                self.assertIn("models and data APIs", content.splitlines()[0])

    def test_platform_index_reaches_every_model_once(self):
        import shlex
        root = ROOT / "docs/platforms"
        pages = re.findall(r"\]\(([^/)]+\.md)\)", (root / "README.md").read_text(encoding="utf-8"))
        self.assertEqual(len(pages), len(set(pages)))
        from build_catalog import planned_model
        index = json.loads((ROOT / "catalog/index.json").read_text(encoding="utf-8"))
        upcoming = {row["name"] for row in index["models"] if planned_model(row)}
        eligible = {row["name"] for row in index["models"] if row["price"].get("free_quota")}
        names = []
        for page in pages:
            content = (root / page).read_text(encoding="utf-8")
            rows = re.findall(r"\[`([^`]+)`\]\(\.\./models/([^)]+)\)", content)
            for line in content.splitlines():
                if line.startswith("| [`"):
                    name = line.split("`")[1]
                    query = "?model=" + quote(name, safe="")
                    self.assertEqual(f"](https://sandbaseai.github.io/cli/{query}#inspect)" in line,
                                     name not in upcoming, name)
                    self.assertEqual(f"[Free quota](https://sandbaseai.github.io/cli/api-quota/{query})" in line,
                                     name in eligible, name)
            available = [name for name, _ in rows if name not in upcoming]
            if available:
                args = shlex.split(content.split("```bash\n", 1)[1].split("\n```", 1)[0])
                body = json.loads(args[args.index("-d") + 1])
                self.assertEqual(body["model"], available[0], page)
                intro = content.split("```bash", 1)[0]
                preview = "https://sandbaseai.github.io/cli/catalog/#filters=q=" + quote(body["model"], safe="")
                self.assertIn(f"]({preview})", intro, page)
                self.assertIn("may incur charges", intro, page)
            else:
                self.assertNotIn("```bash", content)
            for name, target in rows:
                model = ROOT / "docs/models" / target
                self.assertTrue(model.is_file(), target)
                backlink = re.search(r"\[Platform directory\]\(([^)]+)\)", model.read_text(encoding="utf-8"))
                self.assertIsNotNone(backlink, target)
                self.assertEqual((model.parent / backlink.group(1)).resolve(), root / page)
                names.append(name)
        self.assertCountEqual(names, [row["name"] for row in index["models"]])

    def test_llm_navigation_excludes_planned_entries(self):
        from build_catalog import capability_links, browse_row
        model = dict(name="demo/chat", type="llm", tags=["vision"], price={}, modes=["sync"], description="")
        rows = [model, dict(model, status="coming_soon"), dict(model, tags=["vision", "coming-soon"])]
        links = "\n".join(capability_links(rows))
        self.assertIn("[Vision (1)](https://sandbaseai.github.io/cli/catalog/#filters=q=vision%20models)", links)
        self.assertIn("[视觉 (1)](https://sandbaseai.github.io/cli/zh/catalog/#filters=q=" + quote("视觉"), links)
        self.assertNotIn("Reasoning", links)
        paths = {"demo/chat": "demo/chat"}
        self.assertIn("| Vision |", browse_row(model, paths))
        for row in rows[1:]:
            self.assertIn("**Coming soon**", browse_row(row, paths))
            self.assertNotIn("Vision", browse_row(row, paths))

    def test_comparison_links_require_distinct_rates_in_one_unit(self):
        from build_catalog import browser_links
        rows = [{"name": "demo/a:free", "price": {"usd_per_million_tokens": {"input": 0, "output": 0}}},
                {"name": "demo/b", "price": {"usd_per_million_tokens": {"input": 1, "output": 0}}},
                {"name": "demo/c", "price": {"usd_per_call": 1}}]
        links = browser_links("llm", rows)
        self.assertIn("type=llm&free=1", links)
        self.assertIn("type=llm&sort=input", links)
        self.assertNotIn("sort=output", links)
        self.assertNotIn("sort=call", links)

    def test_price_coverage_counts_models_instead_of_distinct_rates(self):
        from build_catalog import browser_links
        prices = [{"usd_per_call": value} for value in (0, 1, 1, False, -1, float("inf"))]
        prices.append({"usd_reference": 0.2})
        rows = [{"name": f"demo/{i}", "price": price} for i, price in enumerate(prices)]
        links = browser_links("audio", rows)
        self.assertIn("Compare USD per call (3 of 7)", links)
        self.assertIn("/zh/search/#speech", links)
        self.assertNotIn(" of ", browser_links("audio", rows[:3]))
        self.assertNotIn("sort=call", browser_links("audio", rows[1:]))

    def test_shared_quota_directory_matches_catalog(self):
        from collections import Counter
        from build_catalog import md_escape, platform_stems, quota_directory
        index = json.loads((ROOT / "catalog/index.json").read_text(encoding="utf-8"))
        models = index["models"]
        stems = model_file_stems(row["name"] for row in models)
        vendors = platform_stems(row.get("vendor") or "Other" for row in models)
        text = (ROOT / "docs/browse/free-quota.md").read_text(encoding="utf-8")
        self.assertEqual(text, quota_directory(index, stems))
        self.assertIn("sandbase balance", text)
        self.assertIn(f"{index['free_quota']['daily_calls_per_org']} free calls per day", text)
        expected = [row for row in models if row["type"] == "api" and row["price"].get("free_quota") is True]
        self.assertCountEqual(re.findall(r"\[`([^`]+)`\]\(\.\./models/", text), [r["name"] for r in expected])
        directory = (ROOT / "docs/platforms/README.md").read_text(encoding="utf-8")
        eligible = Counter(vendors[row.get("vendor") or "Other"] for row in expected)
        self.assertEqual(directory.count("quota-eligible]"), len(eligible))
        for stem, count in eligible.items():
            line = next(line for line in directory.splitlines() if f"]({stem}.md)" in line)
            self.assertIn(f"[{count} quota-eligible](../browse/free-quota.md#quota-{stem})", line)
        for row in expected:
            name = row["name"]
            self.assertIn(f"](../models/{stems[name]}.md)", text)
            suffix = "api-quota/?model=" + quote(name, safe="")
            entry = next(line for line in text.splitlines() if line.startswith(f"| [`{name}`]"))
            for prefix in ("", "zh/"):
                self.assertIn("/cli/" + prefix + suffix + ")", entry)
            doc = (ROOT / f"docs/models/{stems[name]}.md").read_text(encoding="utf-8")
            for prefix in ("", "zh/"):
                self.assertIn("/cli/" + prefix + suffix + ")", doc)
            stem = vendors[row.get("vendor") or "Other"]
            self.assertIn(f'<a name="quota-{stem}"></a>', text)
            self.assertIn(f"free-quota.md#quota-{stem}", (ROOT / f"docs/platforms/{stem}.md").read_text(encoding="utf-8"))
            self.assertIn(md_escape(row["display_name"]), entry)
            query = quote(row["vendor"] + " free API", safe="")
            self.assertIn(f"/cli/zh/catalog/#filters=q={query})", text)
            for field in row.get("required_inputs") or []:
                self.assertIn(f"`{field}`", entry)

    def test_browse_pages_cover_all_models_once(self):
        import tempfile
        from unittest.mock import patch
        import build_catalog

        index = json.loads((ROOT / "catalog/index.json").read_text(encoding="utf-8"))
        stems = model_file_stems(row["name"] for row in index["models"])
        with tempfile.TemporaryDirectory() as directory, patch.object(build_catalog, "OUT", Path(directory)):
            from urllib.parse import parse_qs, urlsplit
            prices = json.loads((ROOT / "catalog/text-prices.json").read_text(encoding="utf-8"))
            build_catalog.write_browse_index(index, stems, prices["models"])
            estimates = []
            rows = {row["name"]: row for row in index["models"]}
            docs = Path(directory) / "docs"
            summary = (docs / "INDEX.md").read_text(encoding="utf-8")
            directory = (ROOT / "docs/platforms/README.md").read_text(encoding="utf-8")
            groups = re.findall(r"platforms/README.md#category-([a-z]+)\) \| ([0-9,]+) \| ([0-9,]+) \|", summary)
            apis = [row for row in rows.values() if row["type"] == "api"]
            self.assertEqual(sum(int(count.replace(",", "")) for _, count, _ in groups), len(apis))
            self.assertEqual(sum(int(count.replace(",", "")) for _, _, count in groups),
                             len({row["vendor"] for row in apis}))
            for key, _, count in groups:
                self.assertIn(f'<a name="category-{key}"></a>', directory)
                self.assertIn(f"](#category-{key}) | {count} |", directory)
            navigation = summary.split("\n## ", 1)[0]
            free = sum(name.endswith(":free") for name in rows)
            quota = sum(row["type"] == "api" and row["price"].get("free_quota") is True for row in rows.values())
            if free:
                self.assertIn(f"[{free:,} ending in `:free`]", navigation)
                for lang in ("", "zh/"):
                    self.assertIn(f"cli/{lang}catalog/#filters=free=1)", navigation)
            if quota:
                self.assertIn(f"[{quota:,} APIs share one daily quota per organization]", navigation)
                self.assertIn("超额可能收费", navigation)
            for kind in {row["type"] for row in index["models"]}:
                count = sum(row["type"] == kind for row in index["models"])
                self.assertIn(f"| [{kind}](#{kind}) | {count:,} |", navigation)
                for prefix in ("", "zh/"):
                    self.assertIn(f"](https://sandbaseai.github.io/cli/{prefix}catalog/#filters=type={kind})", navigation)
            found = []
            for target in re.findall(r"\]\((browse/[^)]+\.md)\)", summary):
                if target == "browse/free-quota.md":
                    self.assertTrue((docs / target).is_file())
                    continue
                page = docs / target
                text = page.read_text(encoding="utf-8")
                kind = page.stem.rsplit("-", 1)[0]
                route = f"https://sandbaseai.github.io/cli/catalog/#filters=type={kind}"
                self.assertIn(f"]({route})", text)
                self.assertIn(f"]({route})", summary)
                for prefix in ("", "zh/"):
                    guide = f"https://sandbaseai.github.io/cli/{prefix}api-quota/"
                    self.assertEqual(guide in text, kind == "api")
                    if kind == "api":
                        self.assertIn(guide, summary)
                self.assertIn("Snapshot prices in USD", text)
                tutorial = {"embedding": "semantic-search", "llm": "free-chat",
                            "audio": "media-selection", "image": "media-selection", "video": "media-selection"}.get(kind)
                if tutorial:
                    section = summary.split(f"## {kind}\n", 1)[1].split("\n## ", 1)[0]
                    for suffix in (".md", ".zh-CN.md"):
                        target = f"guides/{tutorial}{suffix}"
                        self.assertIn(f"]({target})", section)
                        self.assertIn(f"](../{target})", text)
                        body = (ROOT / "docs" / target).read_text(encoding="utf-8")
                        self.assertIn(f"](../INDEX.md#{kind})", body)
                if kind == "embedding":
                    for prefix in ("", "zh/"):
                        guide = f"https://sandbaseai.github.io/cli/{prefix}search/#embeddings"
                        self.assertIn(guide, summary)
                        self.assertIn(guide, text)
                    self.assertNotIn(" / 0 per 1M tok", text)
                    self.assertIn("per 1M input tokens", text)
                if "per 1M tok" in text:
                    self.assertIn("input / output per million tokens", text)
                if "Previous page" in text or "Next page" in text:
                    self.assertIn(f"Page {int(page.stem.rsplit('-', 1)[1])} of ", text)
                for link in ("../platforms/README.md", "../guides/offline-catalog.md"):
                    self.assertIn(f"]({link})", text)
                    self.assertTrue((ROOT / "docs/browse" / link).is_file())
                links = re.findall(r"\]\(\.\./models/([^)]+)\.md\)", text)
                self.assertTrue(0 < len(links) <= 150)
                found.extend(links)
                for sibling in re.findall(r"\]\(([^/)]+\.md)\)", text):
                    self.assertTrue((page.parent / sibling).is_file(), sibling)
                for line in text.splitlines():
                    if line.startswith("| [`"):
                        name = line.split("`")[1]
                        row = rows[name]
                        query = "?model=" + quote(name, safe="")
                        self.assertEqual(f"](https://sandbaseai.github.io/cli/{query}#inspect)" in line,
                                         not build_catalog.planned_model(row), name)
                        self.assertEqual(f"[Free quota](https://sandbaseai.github.io/cli/api-quota/{query})" in line,
                                         bool(row["price"].get("free_quota")), name)
                    match = re.search(r"\[Estimate\]\(([^)]+)\)", line)
                    if match:
                        link = urlsplit(match[1])
                        self.assertEqual(link.path, "/cli/text-cost/")
                        name = line.split("`")[1]
                        self.assertEqual(parse_qs(link.query), {"model": [name], "input": ["1000"], "output": ["200"]})
                        self.assertEqual(parse_qs(link.fragment), {"catalog": [prices["generated_at"]]})
                        estimates.append(name)
            self.assertCountEqual(estimates, prices["models"].keys())
            for prefix in ("", "zh/"):
                self.assertIn(f"/cli/{prefix}text-cost/?input=1000&output=200#compare&catalog=", summary)
            self.assertCountEqual(found, stems.values())


if __name__ == "__main__":
    unittest.main()
