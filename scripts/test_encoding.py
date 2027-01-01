"""Offline regressions for explicit UTF-8 encoding across Python scripts."""
from __future__ import annotations

import ast
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def is_binary_mode(call: ast.Call, mode_arg_index: int) -> bool:
    mode = None
    if len(call.args) > mode_arg_index:
        arg = call.args[mode_arg_index]
        if isinstance(arg, ast.Constant) and isinstance(arg.value, str):
            mode = arg.value
    for kw in call.keywords:
        if kw.arg == "mode" and isinstance(kw.value, ast.Constant) and isinstance(kw.value.value, str):
            mode = kw.value.value
    return bool(mode and "b" in mode)


def find_encoding_issues(path: Path) -> list[str]:
    source = path.read_text(encoding="utf-8")
    tree = ast.parse(source, filename=str(path))
    rel = path.relative_to(ROOT).as_posix()
    issues: list[str] = []

    for node in ast.walk(tree):
        if not isinstance(node, ast.Call):
            continue
        kw_names = {kw.arg for kw in node.keywords if kw.arg}

        if isinstance(node.func, ast.Attribute):
            attr = node.func.attr
            if attr in ("read_text", "write_text"):
                if "encoding" not in kw_names:
                    issues.append(f"{rel}:{node.lineno}: .{attr}() missing encoding=")
                if attr == "write_text" and "newline" in kw_names:
                    issues.append(f"{rel}:{node.lineno}: .write_text(newline=...) requires Python 3.10+")
            elif attr == "open":
                if isinstance(node.func.value, ast.Name) and node.func.value.id == "Image":
                    continue
                if not is_binary_mode(node, 0) and "encoding" not in kw_names:
                    issues.append(f"{rel}:{node.lineno}: .open() missing encoding=")
            elif attr in ("run", "Popen", "check_output"):
                if ("text" in kw_names or "universal_newlines" in kw_names) and "encoding" not in kw_names:
                    issues.append(f"{rel}:{node.lineno}: subprocess.{attr}() missing encoding=")
        elif isinstance(node.func, ast.Name) and node.func.id == "open":
            if not is_binary_mode(node, 1) and "encoding" not in kw_names:
                issues.append(f"{rel}:{node.lineno}: open() missing encoding=")

    return issues


class EncodingTests(unittest.TestCase):
    def test_scripts_and_examples_specify_utf8_encoding(self):
        targets = (
            sorted((ROOT / "scripts").glob("*.py"))
            + sorted((ROOT / "examples").rglob("*.py"))
        )
        issues: list[str] = []
        for path in targets:
            issues.extend(find_encoding_issues(path))
        self.assertEqual(issues, [], "\n".join(issues))


if __name__ == "__main__":
    unittest.main()
