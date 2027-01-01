"""Offline regressions for truncation guards in fetch_catalog.py."""
from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import fetch_catalog


class FetchCatalogTests(unittest.TestCase):
    def test_fetch_listing_accepts_complete_responses(self):
        items = [{"id": "m1", "name": "a/b"}, {"id": "m2", "name": "c/d"}]
        for payload in (items, {"code": 0, "data": items, "total": 2, "has_more": False}):
            with self.subTest(payload=type(payload).__name__):
                with patch.object(fetch_catalog, "get_json", return_value=payload):
                    self.assertEqual(fetch_catalog.fetch_listing("https://example.test", limit=10), items)

    def test_fetch_listing_rejects_empty_or_invalid_payload(self):
        for payload in ([], {"code": 0, "data": []}, {"code": 0, "data": {}}):
            with self.subTest(payload=payload):
                with patch.object(fetch_catalog, "get_json", return_value=payload):
                    with self.assertRaisesRegex(RuntimeError, "empty model list"):
                        fetch_catalog.fetch_listing("https://example.test", limit=10)

    def test_fetch_listing_rejects_hitting_limit(self):
        items = [{"id": f"m{i}", "name": f"v/m{i}"} for i in range(3)]
        with patch.object(fetch_catalog, "get_json", return_value={"code": 0, "data": items}):
            with self.assertRaisesRegex(RuntimeError, "reached limit=3"):
                fetch_catalog.fetch_listing("https://example.test", limit=3)

    def test_fetch_listing_rejects_has_more_or_short_total(self):
        items = [{"id": "m1", "name": "a/b"}]
        with patch.object(fetch_catalog, "get_json", return_value={"code": 0, "data": items, "has_more": True}):
            with self.assertRaisesRegex(RuntimeError, "has_more=true"):
                fetch_catalog.fetch_listing("https://example.test", limit=10)

        with patch.object(fetch_catalog, "get_json", return_value={"code": 0, "data": items, "total": 5}):
            with self.assertRaisesRegex(RuntimeError, "1 of 5"):
                fetch_catalog.fetch_listing("https://example.test", limit=10)

        # Boolean total must not be treated as integer 1 or 0.
        with patch.object(fetch_catalog, "get_json", return_value={"code": 0, "data": items, "total": True}):
            self.assertEqual(fetch_catalog.fetch_listing("https://example.test", limit=10), items)

    def test_fetch_platform_skips_truncated_skill_catalog(self):
        with tempfile.TemporaryDirectory() as td:
            raw = Path(td)
            orig_raw = fetch_catalog.RAW
            fetch_catalog.RAW = raw
            try:
                (raw / "platform.json").write_text("{}", encoding="utf-8")
                warnings: list[str] = []
                pages = [{"data": [{"id": f"skl_{i}", "name": f"s{i}"}], "has_more": True, "last_id": f"skl_{i}"}
                         for i in range(3)]
                with patch.object(fetch_catalog, "SKILLS_MAX_PAGES", 2), \
                     patch.object(fetch_catalog, "get_json", side_effect=pages):
                    fetch_catalog.fetch_platform(warnings)
                self.assertFalse((raw / "platform.json").exists())
                self.assertEqual(len(warnings), 1)
                self.assertIn("truncated", warnings[0])

                warnings = []
                with patch.object(fetch_catalog, "get_json", return_value={"data": [{"id": "skl_1", "name": "Demo"}], "has_more": True, "last_id": ""}):
                    fetch_catalog.fetch_platform(warnings)
                self.assertFalse((raw / "platform.json").exists())
                self.assertEqual(len(warnings), 1)
                self.assertIn("truncated", warnings[0])
            finally:
                fetch_catalog.RAW = orig_raw

    def test_main_exits_nonzero_without_writing_truncated_list(self):
        with tempfile.TemporaryDirectory() as td:
            raw = Path(td)
            orig_raw = fetch_catalog.RAW
            fetch_catalog.RAW = raw
            try:
                with patch.object(fetch_catalog, "fetch_listing", side_effect=RuntimeError("model list reached limit=10000")), \
                     patch.object(sys, "argv", ["fetch_catalog.py"]):
                    rc = fetch_catalog.main()
                self.assertEqual(rc, 1)
                self.assertFalse((raw / "list.json").exists())
            finally:
                fetch_catalog.RAW = orig_raw

    def test_invalid_skill_pages_preserve_previous_snapshot(self):
        first = {"data": [{"id": "s1", "name": "Demo"}], "has_more": True, "last_id": "s1"}
        for page in ({}, {"data": [], "has_more": False}, {"data": [{"id": "s2"}]},
                     {"data": [{"name": "missing ID"}], "has_more": False},
                     {"data": [{"id": "s2", "name": "Demo"}], "has_more": "false"}, first):
            with self.subTest(page=page), tempfile.TemporaryDirectory() as td:
                raw = Path(td)
                with patch.object(fetch_catalog, "RAW", raw), patch.dict("os.environ", {}, clear=True), \
                     patch.object(fetch_catalog, "get_json", side_effect=[first, page]) as get:
                    warnings = []
                    fetch_catalog.fetch_platform(warnings)
                    self.assertEqual(get.call_count, 2)
                    self.assertFalse((raw / "platform.json").exists())
                    self.assertEqual(len(warnings), 1)

    def test_complete_skill_pages_deduplicate_overlapping_entries(self):
        skills = [{"id": "s1", "name": "One"}, {"id": "s2", "name": "Two"}]
        pages = [{"data": skills[:1], "has_more": True, "last_id": "s1"},
                 {"data": skills, "has_more": False}]
        with tempfile.TemporaryDirectory() as td, patch.dict("os.environ", {}, clear=True), \
             patch.object(fetch_catalog, "RAW", Path(td)), patch.object(fetch_catalog, "get_json", side_effect=pages):
            warnings = []
            fetch_catalog.fetch_platform(warnings)
            self.assertEqual(warnings, [])
            self.assertEqual(json.loads((Path(td) / "platform.json").read_text(encoding="utf-8"))["skills"], skills)

    def test_fetch_platform_writes_complete_skill_catalog(self):
        with tempfile.TemporaryDirectory() as td:
            raw = Path(td)
            orig_raw = fetch_catalog.RAW
            fetch_catalog.RAW = raw
            try:
                warnings: list[str] = []
                page = {"data": [{"id": "skl_1", "name": "Demo"}], "has_more": False, "last_id": "skl_1"}
                with patch.object(fetch_catalog, "get_json", return_value=page), \
                     patch.dict("os.environ", {}, clear=False):
                    import os
                    os.environ.pop("SANDBASE_API_KEY", None)
                    fetch_catalog.fetch_platform(warnings)
                self.assertEqual(warnings, [])
                data = json.loads((raw / "platform.json").read_text(encoding="utf-8"))
                self.assertEqual(data["skills"], [{"id": "skl_1", "name": "Demo"}])
            finally:
                fetch_catalog.RAW = orig_raw


if __name__ == "__main__":
    unittest.main()
