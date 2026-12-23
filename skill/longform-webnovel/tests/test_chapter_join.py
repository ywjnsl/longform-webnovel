import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import chapter_join as join
import draft_checkpoint as dc
from chapter_length import validate_slice
from chapter_cut import export_slices
from webnovel_io import content_char_count


class JoinTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.stage = self.root / 'stage'
        (self.root / 'chapters').mkdir()
        self.one = self.root / 'chapters/第0001章-旧.txt'
        self.two = self.root / 'chapters/第0002章-新.txt'
        self.one.write_text('他收好了旧船票。' * 60, encoding='utf8')
        self.two.write_text('她递来一张新船票。' * 60, encoding='utf8')
        self.note = '旧票已经收好，所以她取出一张新票交给他。'

    def test_noise_and_dialogue(self):
        for text in ['风停了。\n。\n他站起来了。', '着。\n\n吧。\n你。\n嗯\n嗯', '好。\n嗯\n。\n他', '嗯。吧。哦。']:
            with self.subTest(text=text), self.assertRaises(ValueError):
                join.require_clean(text, '稿件')
        for text in ['“嗯。”\n\n“好。”\n“走！”', '他不敢。\n停。\n好。', '一。\n二。\n三。', '```\n。\n```']:
            join.require_clean(text, '正常')

    def test_tail_cannot_be_exported_or_saved_even_if_long_enough(self):
        head = '星。' * 2500
        tail = '她答应了。\r\n嗯\r\n。\r\n他'
        with self.assertRaises(ValueError):
            validate_slice({}, head + tail, head, tail)
        with self.assertRaises(ValueError):
            export_slices(self.one, self.root/'head', self.root/'tail', head + tail, len(head))
        self.assertFalse((self.root/'head').exists())
        with self.assertRaises(ValueError):
            validate_slice({}, '嗯\n哦\n啊', '嗯\n哦\n啊', '', 'volume', '本卷结束')

    def test_tail_repair_keeps_original_and_cannot_just_be_approved(self):
        (self.root/'project.json').write_text(json.dumps({'lastCommittedChapter': 1, 'storyMode':'serial'}))
        raw = self.root/'raw'
        tail = self.root/'tail'
        tail.write_bytes('她刚刚上船。'.encode())
        raw.write_bytes(self.one.read_bytes() + tail.read_bytes())
        dc.save(self.root, 1, raw, self.one, tail)
        folder = dc.checkpoint_dir(self.root, 1)
        working = folder / 'tail-working.md'
        working.write_bytes('哦。\n嗯。\n吧。'.encode())
        self.assertEqual(dc.inspect(self.root)[0]['status'], 'review-required')
        with self.assertRaises(ValueError):
            dc.confirm(self.root, self.note)
        working.write_bytes('她拿出船票。'.encode())
        with self.assertRaises(ValueError):
            dc.require_working_tail(self.root, 1)
        self.assertEqual(dc.confirm(self.root, self.note)['status'], 'ready')
        dc.require_working_tail(self.root, 1)
        self.assertEqual((folder / 'tail.md').read_bytes(), tail.read_bytes())

    def test_window_and_hashes_both_directions(self):
        view = join.pair(self.root, 2)
        for key in ('previous','opening'):
            self.assertEqual(content_char_count(view[key]), 300)
        with self.assertRaises(ValueError):
            join.check_staged(self.root, [2], 2)
        with self.assertRaises(ValueError):
            join.confirm(self.root, self.stage, 2, '并不存在的对白', '一张新船票', self.note)
        receipt = join.confirm(self.root, self.stage, 2, '收好了旧船票', '一张新船票', self.note)
        join.check_reading(view, receipt)
        for path in (self.one, self.two):
            original = path.read_bytes()
            path.write_bytes(original + '另起一句。'.encode())
            with self.assertRaises(ValueError):
                join.check_reading(join.pair(self.root,2), receipt)
            path.write_bytes(original)

    def test_unquoted_single_tail_at_threshold(self):
        first = '甲。' * 2498 + '\n好。\n'
        with self.assertRaisesRegex(ValueError, 'single-edge'):
            validate_slice({}, first + '嗯\n', first, '嗯\n')
        self.assertEqual(join.findings(first)[0]['severity'], 'review')
        self.assertEqual(join.findings('我。\n事情还要从那年说起。'), [])
        self.assertEqual(join.findings('“嗯。”'), [])

    def test_cross_boundary_run(self):
        self.one.write_bytes('他收好了旧船票。\n停。\n嗯'.encode())
        self.two.write_bytes('吧。\n她递来一张新船票。'.encode())
        with self.assertRaisesRegex(ValueError, 'single-line-run'):
            join.confirm(self.root, self.stage, 2, '收好了旧船票', '一张新船票', self.note)

    def test_bad_final_cannot_be_passed_by_a_review(self):
        self.one.write_bytes('他收好了旧船票。\n。'.encode())
        with self.assertRaisesRegex(ValueError, 'orphan-punctuation'):
            join.check_staged(self.root, [1], 1)
