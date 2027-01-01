import runpy
import unittest
from pathlib import Path

checker = runpy.run_path(str(Path(__file__).resolve().parents[1] / "examples/python/check_example.py"))


class CheckExampleTests(unittest.TestCase):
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
