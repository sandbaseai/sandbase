"""Offline regressions for Windows-safe catalog paths and generated links."""
from __future__ import annotations

import json
import re
import subprocess
import sys
import unittest
from pathlib import Path, PurePosixPath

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


class ModelPathTests(unittest.TestCase):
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
            self.assertIn(f"]({relative_record})", doc_file.read_text(encoding="utf-8"))

        docs_index = (ROOT / "docs" / "INDEX.md").read_text(encoding="utf-8")
        for target in re.findall(r"\]\((models/[^)]+\.md)\)", docs_index):
            self.assertTrue((ROOT / "docs" / target).is_file(), target)

        for page in (ROOT / "docs" / "platforms").glob("*.md"):
            content = page.read_text(encoding="utf-8")
            for target in re.findall(r"\]\((\.\./models/[^)]+\.md)\)", content):
                resolved = page.parent.joinpath(*PurePosixPath(target).parts)
                self.assertTrue(resolved.is_file(), f"{page.relative_to(ROOT)} -> {target}")

        for page in (ROOT / "docs" / "models").rglob("*.md"):
            content = page.read_text(encoding="utf-8")
            for target in re.findall(r"\]\(((?:\.\./)+catalog/models/[^)]+\.json)\)", content):
                resolved = page.parent.joinpath(*PurePosixPath(target).parts)
                self.assertTrue(resolved.is_file(), f"{page.relative_to(ROOT)} -> {target}")

    def test_import_example_shows_a_model_with_an_encoded_filename(self):
        model_id = "deepseek/deepseek-v4.1-flash:free"
        result = subprocess.run(
            [sys.executable, str(ROOT / "examples" / "python" / "import_catalog.py"), "--show", model_id],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        details = json.loads(result.stdout.split("\nparameters:", 1)[0])
        self.assertEqual(details["name"], model_id)


class AssistantIndexTest(unittest.TestCase):
    def test_record_lookup_in_assistant_index(self):
        import tempfile
        from unittest.mock import patch
        import build_catalog

        with tempfile.TemporaryDirectory() as directory, patch.object(build_catalog, "OUT", Path(directory)):
            build_catalog.write_llms_txt({"count": 1, "models": [{"vendor": "demo", "type": "llm"}]})
            guide = (Path(directory) / "llms.txt").read_text()
            self.assertIn("`record`", guide)
            self.assertNotIn("catalog/models/<name>.json", guide)


class BrowseIndexTest(unittest.TestCase):
    def test_browse_pages_cover_all_models_once(self):
        import tempfile
        from unittest.mock import patch
        import build_catalog

        index = json.loads((ROOT / "catalog/index.json").read_text(encoding="utf-8"))
        stems = model_file_stems(row["name"] for row in index["models"])
        with tempfile.TemporaryDirectory() as directory, patch.object(build_catalog, "OUT", Path(directory)):
            build_catalog.write_browse_index(index, stems)
            docs = Path(directory) / "docs"
            summary = (docs / "INDEX.md").read_text(encoding="utf-8")
            found = []
            for target in re.findall(r"\]\((browse/[^)]+\.md)\)", summary):
                page = docs / target
                text = page.read_text(encoding="utf-8")
                links = re.findall(r"\]\(\.\./models/([^)]+)\.md\)", text)
                self.assertTrue(0 < len(links) <= 150)
                found.extend(links)
                for sibling in re.findall(r"\]\(([^/)]+\.md)\)", text):
                    self.assertTrue((page.parent / sibling).is_file(), sibling)
            self.assertCountEqual(found, stems.values())


if __name__ == "__main__":
    unittest.main()
