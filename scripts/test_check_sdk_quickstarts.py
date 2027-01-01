"""Offline regressions for Windows compatibility in check_sdk_quickstarts.py."""
from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

import check_sdk_quickstarts as csq


class CheckSdkQuickstartsTests(unittest.TestCase):
    def test_binary_path_uses_exe_suffix_on_windows_only(self):
        work = Path("work")
        self.assertEqual(csq.binary_path(work, "check", os_name="nt"), work / "check.exe")
        self.assertEqual(csq.binary_path(work, "example", os_name="nt"), work / "example.exe")
        self.assertEqual(csq.binary_path(work, "check", os_name="posix"), work / "check")
        self.assertEqual(csq.binary_path(work, "example", os_name="posix"), work / "example")

    def test_resolve_command_maps_python3_on_windows_only(self):
        cmd = 'python3 -c "from sandbase import SandBase; print(SandBase.__name__)"'
        win_args = csq.resolve_command(cmd, os_name="nt", executable="C:\\Python\\python.exe")
        self.assertEqual(
            win_args,
            ["C:\\Python\\python.exe", "-c", "from sandbase import SandBase; print(SandBase.__name__)"],
        )
        posix_args = csq.resolve_command(cmd, os_name="posix", executable="/usr/bin/python3.12")
        self.assertEqual(posix_args[0], "python3")

        node_cmd = 'node --input-type=module -e "import { SandBase } from \'./dist/index.js\'; console.log(SandBase.name)"'
        self.assertEqual(csq.resolve_command(node_cmd, os_name="nt", executable="C:\\Python\\python.exe")[0], "node")

    def test_resolve_command_parses_sdk_installation_checks(self):
        for sdk, expected_bin in (("python", "custom-python"), ("typescript", "node"), ("go", "go")):
            readme = (csq.SDK / sdk / "README.md").read_text(encoding="utf-8")
            section = readme.split("## Check your installation", 1)[1]
            command = section.split("```bash\n", 1)[1].split("\n```", 1)[0]
            args = csq.resolve_command(command, os_name="nt", executable=expected_bin)
            self.assertEqual(args[0], expected_bin)

    def test_stage_dist_copies_without_symlinks(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            src = root / "src-dist"
            dst = root / "work" / "dist"
            src.mkdir(parents=True)
            (src / "index.js").write_text("export class SandBase {}\n", encoding="utf-8")

            csq.stage_dist(src, dst)

            self.assertTrue(dst.is_dir())
            self.assertFalse(dst.is_symlink())
            self.assertEqual((dst / "index.js").read_text(encoding="utf-8"), "export class SandBase {}\n")


if __name__ == "__main__":
    unittest.main()
