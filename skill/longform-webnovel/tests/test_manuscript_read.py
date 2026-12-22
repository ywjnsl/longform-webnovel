from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPTS))

from manuscript_read import locate, window


class ManuscriptReadTests(unittest.TestCase):
    def test_no_lookahead(self):
        def excerpt():
            yield "旧事\n"
            yield "\n"
            yield "  后来。\n"
            self.fail("Requested text past the reading boundary")

        self.assertEqual(window(excerpt(), 2, 3), "2\t\n3\t  后来。")

    def test_end_of_file_and_invalid_ranges(self):
        self.assertEqual(window(["结尾"], 1, 50), "1\t结尾")
        for start, through in ((0, 1), (3, 2), (2, 3)):
            with self.subTest(start=start), self.assertRaises(ValueError):
                window(["首行"], start, through)

    def test_exact_repeated_overlapping_and_absent(self):
        lines = ["🔔哈哈哈。\n", "\n", "哈哈！"]
        self.assertEqual(locate(lines, ["哈哈", "哈!", "哈！"]), {
            "哈哈": [(1, 2), (1, 3), (3, 1)], "哈!": [], "哈！": [(3, 2)]})
        for quotes in ([], [" "], ["前\n后"], ["前\r后"]):
            with self.assertRaises(ValueError):
                locate(lines, quotes)

    def test_standalone_cli_no_project_or_edits(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "独立稿.txt"
            original = "\ufeff一封信。\r\n\r\n没有署名。".encode()
            path.write_bytes(original)

            def run(*args):
                return subprocess.run([sys.executable, str(SCRIPTS / "manuscript_read.py"), str(path), *args],
                                      capture_output=True, encoding="utf-8")

            self.assertEqual(run("--through", "1").stdout, "1\t一封信。\n")
            self.assertEqual(run("--start", "3", "--through", "4").stdout, "3\t没有署名。\n")
            found = run("--locate", "一封信", "署名")
            self.assertEqual(found.returncode, 0)
            self.assertEqual(json.loads(found.stdout), {"一封信": [[1, 1]], "署名": [[3, 3]]})
            missing = run("--locate", "署名", "无署名")
            self.assertEqual(missing.returncode, 1)
            self.assertEqual(json.loads(missing.stdout)["无署名"], [])
            for args in ((), ("--start", "1"), ("--through", "1", "--locate", "署名"),
                         ("--start", "2", "--locate", "署名")):
                rejected = run(*args)
                self.assertEqual(rejected.returncode, 2)
                self.assertEqual(rejected.stdout, "")
            self.assertEqual(path.read_bytes(), original)
            self.assertEqual(list(Path(tmp).iterdir()), [path])
