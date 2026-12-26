"""Run the public CLI against a small offline catalog."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


class CatalogSearchTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        self.script = root / "examples/python/import_catalog.py"
        self.script.parent.mkdir(parents=True)
        self.script.write_bytes((Path(__file__).resolve().parents[1] / "examples/python/import_catalog.py").read_bytes())
        rows = [
            dict(name="demo/tool", display_name="Demo", description="Exa Search alternative"),
            dict(name="exa/search", display_name="Exa Search", description="Neural queries"),
        ]
        for row in rows:
            row.update(type="api", tags=["web"], vendor="Example", price={}, record="missing.json")
        (root / "catalog").mkdir()
        (root / "catalog/index.json").write_text(json.dumps(dict(models=rows, count=2, generated_at="test")))

    def invoke(self, *args):
        return subprocess.run([sys.executable, str(self.script), *args], text=True, capture_output=True)

    def test_exact_title_first(self):
        result = self.invoke("--search", "EXA  Search", "--limit", "1")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("exa/search", result.stdout)
        self.assertNotIn("demo/tool", result.stdout)

    def test_cross_field_search(self):
        result = self.invoke("--search", "web neural Example")
        self.assertIn("1 of 2", result.stdout)
        self.assertIn("exa/search", result.stdout)

    def test_recovery(self):
        self.assertIn("exa/search", self.invoke("--show", "exa/serch").stderr)
        self.assertIn("--remote", self.invoke("--show", "exa/search").stderr)
        self.assertIn("Catalog types: api", self.invoke("--type", "apis").stderr)
        self.assertEqual(self.invoke("--limit", "-1").returncode, 2)

    def test_remote_gzip_and_plain_json(self):
        import gzip
        import io
        import runpy
        from unittest.mock import patch

        load = runpy.run_path(str(self.script))["load"]
        payload = json.dumps({"title": "Search" * 12000}).encode()
        for encoding, data in [("gzip", gzip.compress(payload)), ("identity", payload)]:
            with self.subTest(encoding=encoding):
                response = io.BytesIO(data)
                response.headers = {"Content-Encoding": encoding}
                with patch("urllib.request.urlopen", return_value=response) as fetch, \
                        patch("sys.stderr", new_callable=io.StringIO) as err, \
                        patch.object(err, "isatty", return_value=True), \
                        patch("sys.stdout", new_callable=io.StringIO) as out:
                    self.assertEqual(load("catalog/index.json", True), json.loads(payload))
                    self.assertEqual(fetch.call_args.args[0].get_header("Accept-encoding"), "gzip")
                    self.assertIn("Fetching catalog/index.json", err.getvalue())
                    self.assertIn(f"{len(data):,} bytes", err.getvalue())
                    self.assertEqual(out.getvalue(), "")
