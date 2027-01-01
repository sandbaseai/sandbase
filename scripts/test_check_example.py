import runpy
import subprocess
import sys
import unittest
from pathlib import Path

checker = runpy.run_path(str(Path(__file__).resolve().parents[1] / "examples/python/check_example.py"))


class CheckExampleTests(unittest.TestCase):
    def test_wrong_model_page_is_not_checked(self):
        row = dict(checker["lookup"]("exa/search"), name="exa/search:free")
        with self.assertRaisesRegex(ValueError, "Model ID mismatch"):
            checker["read_example"](row, "python")

    def test_upcoming_index_blocks_older_call_examples(self):
        row = checker["lookup"]("exa/search")
        for marker in ({"status": "coming_soon"}, {"tags": ["coming-soon"]}):
            with self.assertRaisesRegex(ValueError, "Coming soon.*--search exa/ --type api"):
                checker["read_example"]({**row, **marker}, "python")

    def test_compile_only(self):
        checker["check"]("raise AssertionError('must not run')", "python")
        with self.assertRaises(SyntaxError):
            checker["check"]("def invalid(", "python")

    def test_exact_snapshot_record(self):
        for name in ("exa/search", "deepseek/deepseek-v4.1-flash:free"):
            for language in ("python", "js", "go"):
                self.assertIn(name, checker["snippet"](name, language))
        for value in ("../exa/search", "exa/sear", "https://example.org"):
            with self.assertRaisesRegex(ValueError, "Unknown catalog ID"):
                checker["snippet"](value, "python")

    def test_pasted_references_use_the_local_snapshot(self):
        for value in ("docs/models/exa/search.md", "catalog/models/exa/search.json",
                      "./docs/models/exa/search.md", "catalog\\models\\exa\\search.json",
                      "https://github.com/sandbaseai/sandbase/blob/main/docs/models/exa/search.md#call-it",
                      "https://sandbaseai.github.io/cli/zh/sdk-offline/?model=exa%2Fsearch&lang=go#examples",
                      "npx.cmd -y @sandbaseai/cli@latest inspect sandbase_exa_search --client codex",
                      "sandbase inspect exa/search --json", "  「exa/search」  "):
            self.assertEqual(checker["snippet"](value, "python"), checker["snippet"]("exa/search", "python"))
        free = "deepseek/deepseek-v4.1-flash:free"
        link = "https://github.com/sandbaseai/sandbase/blob/main/docs/models/" + free.replace(":", "~3A") + ".md"
        self.assertEqual(checker["snippet"](link, "js"), checker["snippet"](free, "js"))
        for value in ("https://sandbaseai.github.io/cli/?model=exa/search&model=exa/search#inspect",
                      "https://example.org/docs/models/exa/search.md", "sandbase inspect exa/search && echo extra"):
            with self.assertRaisesRegex(ValueError, "Unknown catalog ID"):
                checker["lookup"](value)

    def test_isolated_cli_uses_explicit_language_only(self):
        link = "https://sandbaseai.github.io/cli/sdk-offline/?model=exa%2Fsearch&lang=go#examples"
        result = subprocess.run([sys.executable, "-I", "-X", "utf8", checker["__file__"], link],
                                capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("python", result.stdout)

    def test_tool_names_resolve_only_unique_records(self):
        for name, tool in (("exa/search", "sandbase_exa_search"),
                           ("deepseek/deepseek-v4.1-flash:free", "sandbase_deepseek_deepseek_v4_1_flash_free")):
            self.assertEqual(checker["snippet"](tool, "python"), checker["snippet"](name, "python"))
        rows = [{"name": "demo/a-b"}, {"name": "demo/a_b", "status": "coming_soon"}]
        with self.assertRaisesRegex(ValueError, "Ambiguous MCP tool name"):
            checker["resolve"]("sandbase_demo_a_b", rows)
        with self.assertRaisesRegex(ValueError, "Unknown MCP tool name"):
            checker["resolve"]("sandbase_demo_unknown", rows)
        self.assertEqual(checker["resolve"]("demo/a-b", rows), rows[0])
