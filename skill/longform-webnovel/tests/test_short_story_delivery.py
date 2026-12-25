from __future__ import annotations

import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPTS = Path(__file__).resolve().parents[1] / 'scripts'
sys.path.insert(0, str(SCRIPTS))
from short_story_preflight import check


class DeliveryTests(unittest.TestCase):
    def test_short_story_minimum_is_distinct_from_target(self):
        raw = ('雨' * 7999 + '\n1、\n停。').encode()
        self.assertTrue(check(raw, maximum=8000)['ok'])
        self.assertFalse(check(('雨' * 7999).encode())['ok'])
        self.assertFalse(check(raw, minimum=10000)['ok'])
        with self.assertRaisesRegex(ValueError, '8000'):
            check(raw, minimum=7999)
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / '正文.txt'
            path.write_bytes(raw)
            result = subprocess.run([sys.executable, str(SCRIPTS / 'short_story_preflight.py'), str(path),
                                     '--delivery', '--reviewed-sha256', hashlib.sha256(raw).hexdigest()],
                                    text=True, capture_output=True, check=True)
            self.assertEqual(json.loads(result.stdout)['contentChars'], 8000)

    def test_count_and_version(self):
        raw = ('\ufeff《书名》\r\n' + '雨' * 9996 + '\r\n1、\r\n“风‘雪’123 ABC。”').encode()
        digest = hashlib.sha256(raw).hexdigest()
        result = check(raw, 10000, 10000, True, digest)
        self.assertTrue(result['ok'])
        self.assertEqual((result['contentChars'], result['sectionMarkers'], result['warnings']), (10000, 1, []))
        self.assertFalse(check(raw + b'\n', reviewed=digest)['ok'])
        self.assertFalse(check(raw, maximum=10000)['ok'])
        self.assertFalse(check(raw, minimum=12000)['ok'])

    def test_standalone_delivery_requires_same_bytes_but_draft_is_format_only(self):
        raw = ('雨' * 10000 + '\n1、\n雨停了。').encode()
        self.assertEqual(check(raw)['scope'], 'format-only')
        self.assertTrue(check(raw)['ok'])
        self.assertFalse(check(raw, delivery=True)['ok'])
        digest = hashlib.sha256(raw).hexdigest()
        result = check(raw, reviewed=digest, delivery=True)
        self.assertTrue(result['ok'])
        self.assertEqual(result['scope'], 'format-and-version')
        self.assertFalse(check(raw + b'\n', reviewed=digest, delivery=True)['ok'])

    def test_stray_stop_is_a_located_warning_not_a_style_rule(self):
        raw = ('书名\n' + '雨' * 10000 + '\n1、\n二十年了.\n“停了.”\n'
               '值3.14。\n见example.com.\n话没说完...\n照片.jpg').encode()
        result = check(raw, skip_title=True)
        self.assertTrue(result['ok'])
        self.assertEqual([w.split('：')[0] for w in result['warnings']], ['第4行', '第5行'])

    def test_format_errors_and_advisories(self):
        base = '灯' * 10000 + '\n'
        for invalid in ('1、', '2、\n章', '1、\n章\n1、\n章', '1、\n2、\n章',
                        '”写“', '“‘稿”’', '未完……', '几时——', '「话」'):
            with self.subTest(invalid=invalid):
                self.assertFalse(check((base + invalid).encode())['ok'])
        continued = check((base + '1、\n“第一段。\n“第二段。”').encode())
        self.assertTrue(continued['ok'] and continued['warnings'])
        line = '下雨了' * 12
        result = check((base + '1、\n' + line + '\n' + line + '\n【待补】').encode())
        self.assertTrue(result['ok'])
        self.assertEqual(len(result['warnings']), 2)

    def test_index_is_optional_read_only_and_does_not_override_project_checks(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            example = '两个邻居一起经营面馆，接到老客人寄来的汇款单。'
            candidate = root / 'candidate.md'
            candidate.write_text(example, encoding='utf-8')
            idx = root / 'index.jsonl'
            original = '\n'.join(json.dumps(dict(title=status, status=status, premise=example))
                                 for status in ('idea','declined','used','confirmed','drafted'))
            idx.write_text(original, encoding='utf-8')
            project = root / 'book'
            project.mkdir()
            (project / 'project.json').write_text(json.dumps({'title':example}), encoding='utf-8')
            def run(*args):
                p = subprocess.run([sys.executable, str(SCRIPTS / 'story_overlap.py'), '--candidate', str(candidate), *args],
                                   text=True, capture_output=True)
                return p.returncode, json.loads(p.stdout)
            code, hints = run('--short-index', str(idx))
            self.assertEqual(code, 0)
            self.assertEqual([r['status'] for r in hints['shortStoryHints']], ['used','confirmed','drafted'])
            legacy, report = run('--library', str(root))
            self.assertEqual(legacy, 1)
            self.assertNotIn('shortStoryHints', report)
            combined, result = run('--library', str(root), '--short-index', str(idx))
            self.assertEqual(combined, legacy)
            self.assertEqual(result['comparisons'], report['comparisons'])
            self.assertEqual(idx.read_text(encoding='utf-8'), original)
            idx.write_text(original + '\n{', encoding='utf-8')
            code, failure = run('--short-index', str(idx))
            self.assertEqual(code, 1)
            self.assertIn(':6:', failure['error'])
