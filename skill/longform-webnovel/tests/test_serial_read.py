from __future__ import annotations

import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from prose_lint import analyze
from serial_read import excerpt
from validate_project import serial_review_reused, validate_chapter_reviews


class SerialReadTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        for folder in ("chapters", "reviews"):
            (self.root / folder).mkdir()
        self.project = {"storyMode": "serial", "lastCommittedChapter": 2}
        self.save("project.json", self.project)
        self.first = self.root / "chapters/第0001章-未公开.txt"
        self.first.write_bytes("第0001章 未公开\r\n雨。ABC 123！".encode())
        self.second = self.root / "chapters/第0002章-后来.md"
        self.second.write_bytes("# 标题\n天晴。".encode())

    def save(self, name, value):
        (self.root / name).write_text(json.dumps(value), encoding="utf-8")

    def test_cross_boundary_units_and_no_metadata(self):
        (self.root / "reviews/bad.json").write_bytes(b"invalid")
        self.assertEqual(excerpt(self.root, 1, 2, 4), "雨。ABC 123！\n\n天")
        self.assertEqual(excerpt(self.root, 2, 2), "天晴。")

    def test_future_file_unread(self):
        self.second.write_bytes(b"\xff")
        self.assertEqual(excerpt(self.root, 1, 2, 1), "雨")
        self.assertEqual(excerpt(self.root, 1, 1), "雨。ABC 123！")

    def test_invalid_ranges(self):
        for args in ((0, 1), (2, 1), (1, 3), (1, 1, 0)):
            with self.assertRaises(ValueError):
                excerpt(self.root, *args)

    def test_duplicate_gap_empty(self):
        self.first.write_bytes(b"")
        with self.assertRaisesRegex(ValueError, "Empty"):
            excerpt(self.root, 1, 2)
        self.first.rename(self.root / "chapters/第0002章-另稿.txt")
        for n, message in ((1, "Missing"), (2, "Duplicate")):
            with self.assertRaisesRegex(ValueError, message):
                excerpt(self.root, n, n)

    def test_finite_modes(self):
        for mode in ("novella", "fanqie-short-story"):
            self.save("project.json", dict(self.project, storyMode=mode))
            with self.assertRaises(ValueError):
                excerpt(self.root, 1, 1)

    def test_consensus_is_allowed_but_copy_is_detected(self):
        note = "她等了很久。"
        review = {"naturalness": {"diagnosis": note}, "editor": {"strengths": [note]},
                  "reader": {"moments": [{"reaction": note}]}, "resolution": {"notes": note}}
        self.assertTrue(serial_review_reused(review))
        review["reader"]["moments"].append({"reaction": "怕她就此回去了。"})
        self.assertFalse(serial_review_reused(review))
        self.assertFalse(serial_review_reused({}))

    def lint_errors(self, change=None, mode="serial"):
        text = "\n\n".join(f"{name}走到门口。" + "屋檐下的伞还没收。" * 9 for name in "甲乙丙丁")
        self.first.write_bytes(text.encode())
        digest = hashlib.sha256(text.encode()).hexdigest()
        gate = dict(enforceFromChapter=1, editorRequired=False, readerRequired=False,
                    lintRequired=True, naturalnessRequired=True, naturalnessEnforceFromChapter=1,
                    repetitionRequired=True, repetitionEnforceFromChapter=2)
        common = dict(schemaVersion=1, chapter=1, reviewedTextSha256=digest)
        natural = dict(status="pass", diagnosis="人物知道的事没有超出所见。", findings=[],
                       reviewedTextSha256=digest, revision=dict(action="not-needed", notes="保留反复等待。"))
        self.save("reviews/第0001章-review.json", dict(common, naturalness=natural))
        findings = analyze(text, [])["findings"]
        block = next(f for f in findings if f["code"] == "equal-length-paragraph-blocks")
        if change:
            change(block)
        lint = dict(common, status="review", findings=[block],
                    claim="editorial-risk-signals-not-authorship-detection")
        self.save("reviews/第0001章-lint.json", lint)
        errors = []
        validate_chapter_reviews(self.root, dict(storyMode=mode, reviewGate=gate), {1: self.first},
                                 1, {"decisions": []}, errors)
        return errors

    def test_recomputed_evidence(self):
        self.assertEqual(self.lint_errors(), [])

    def test_forged_values_or_different_code(self):
        for update in (dict(count=99), dict(evidence=["paras[1..3]=[99, 99, 99]"]), dict(code="other")):
            self.assertIn("not an exact chapter substring", str(self.lint_errors(lambda f: f.update(update))))

    def test_other_modes_retain_exact_quote_check(self):
        for mode in ("novella", "fanqie-short-story"):
            self.assertIn("not an exact chapter substring", str(self.lint_errors(mode=mode)))
