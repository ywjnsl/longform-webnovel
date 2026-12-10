from __future__ import annotations

import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SKILL_ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = SKILL_ROOT / "scripts"
sys.path.insert(0, str(SCRIPTS))

from dialogue_audit import analyze, line_metrics


class DialogueAuditTests(unittest.TestCase):
    def test_counts_long_lines_and_multi_period_lines(self) -> None:
        body = "“这是一句足够长的台词，里面连着三处句号。第二处在这里。第三处在这里，最后再多几个字才算真正超过三十。”\n\n“短句。”"
        metrics = line_metrics(body)
        self.assertEqual(2, metrics["dialogueLines"])
        self.assertEqual(1, metrics["longLinesOver30"])
        self.assertEqual(1, metrics["linesWith3PlusPeriods"])

    def test_periods_are_independent_of_length_and_questions(self) -> None:
        self.assertEqual(1, line_metrics("“来。坐。吃。”")["linesWith3PlusPeriods"])
        questions = "“你昨天到底是几点钟从学校回来的？路上究竟有没有遇到刚走的张老师？为什么过了这么久才告诉我？”"
        self.assertEqual(0, line_metrics(questions)["linesWith3PlusPeriods"])

    def test_question_and_official_term_lines(self) -> None:
        body = "“谁改的？”\n\n“这个已经归档，等工号下来再核。”"
        metrics = line_metrics(body)
        self.assertEqual(1, metrics["questionLines"])
        self.assertEqual(1, metrics["officialTermLines"])

    def test_baseline_delta_shows_direction(self) -> None:
        before = "“这是一句很长很长的台词，里面连着三个句号，而且字数还要再长一点才能超过三十个字才行。”"
        after = "“谁改的？”他又点了一下。\n\n“名在陈蔓那儿。”"
        result = analyze(after, before)
        self.assertLess(result["delta"]["longLinesOver30"], 0)
        self.assertEqual(result["delta"]["questionLines"], 1)

    def test_cli_writes_hash_bound_json(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            chapter = root / "chapter.txt"
            chapter.write_text("“短句。”他推开门。\n\n“谁改的？”", encoding="utf-8")
            output = root / "audit.json"
            completed = subprocess.run(
                [sys.executable, str(SCRIPTS / "dialogue_audit.py"), str(chapter), "--output", str(output)],
                check=False,
                capture_output=True,
                text=True,
                encoding="utf-8",
            )
            self.assertEqual(0, completed.returncode, completed.stderr)
            result = json.loads(output.read_text(encoding="utf-8"))
            expected = hashlib.sha256(chapter.read_text(encoding="utf-8").encode("utf-8")).hexdigest()
            self.assertEqual(expected, result["reviewedTextSha256"])
            self.assertEqual("editorial-risk-signals-not-authorship-detection", result["claim"])


if __name__ == "__main__":
    unittest.main()
