from __future__ import annotations

import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPTS = Path(__file__).resolve().parents[1] / 'scripts'
sys.path.insert(0, str(SCRIPTS))
import performance_feedback as feedback
from webnovel_io import CURRENT_PROJECT_SCHEMA


def sample(**changes):
    return dict({
        'schemaVersion': 1, 'platform': '测试平台', 'windowStart': '2026-01-01',
        'windowEnd': '2026-01-07', 'recommendationStatus': 'normal',
        'impressions': 400, 'reads': 40,
    }, **changes)


def diagnose(**changes):
    return feedback.diagnose(sample(**changes), 100, 30, .05, .50)


class FeedbackTests(unittest.TestCase):
    def test_legacy_diagnostics(self):
        self.assertEqual(diagnose()['stage'], 'no-demonstrated-bottleneck')
        self.assertNotIn('milestones', diagnose())
        self.assertEqual(diagnose(impressions=80, reads=1)['stage'], 'insufficient-exposure')
        self.assertEqual(diagnose(reads=1)['stage'], 'entry-conversion')
        self.assertEqual(diagnose(reads=22)['stage'], 'insufficient-reading-sample')
        self.assertEqual(diagnose(completedReads=2)['stage'], 'reading-retention')
        self.assertEqual(diagnose(completedReads=32, likes=0, comments=0, bookshelves=0)['stage'],
                         'payoff-expression')

    def test_recommendation_precedes_conversion(self):
        for status in ('initial', 'limited'):
            self.assertEqual(diagnose(reads=1, recommendationStatus=status)['stage'], 'check-recommendation')
            self.assertEqual(diagnose(impressions=12, reads=0, recommendationStatus=status)['stage'],
                             'insufficient-exposure')

    def test_known_time_counts_nonincreasing_even_across_gaps(self):
        for changes in ({'readers15s': 41}, {'readers15s': 7, 'readers30s': None, 'readers60s': 9},
                        {'readers30s': 4, 'readers60s': 5}, {'bottomReaders': 41}, {'bottomReaders': -1},
                        {'readers15s': True}, {'readers60s': 1.5}, {'coreEmotion': []},
                        {'recommendationStatus': []}, {'completedReads': 41}):
            with self.subTest(changes=changes):
                self.assertTrue(feedback.validate(sample(**changes)))

    def test_bottom_is_not_completion_or_a_time_bucket(self):
        changes = dict(readers15s=13, readers30s=None, readers60s=2, bottomReaders=9)
        self.assertFalse(feedback.validate(sample(**changes)))
        result = diagnose(**changes)
        self.assertIsNone(result['completionRate'])
        self.assertEqual(result['stage'], 'no-demonstrated-bottleneck')
        self.assertEqual(result['milestones']['bottomReaders']['shareOfReads'], .225)
        self.assertIsNone(result['milestones']['readers30s']['shareOfReads'])
        point = diagnose(reads=0, readers15s=0)['milestones']['readers15s']
        self.assertEqual(point, {'count': 0, 'shareOfReads': None})

    def test_publication_cutoff_uses_platform_local_clock(self):
        for stamp, cutoff in [('2026-01-08', '24:00'), ('2026-01-07T12:01', '12:00'),
                              ('2026-01-07T10:00Z', '12:00'), ('bad', None), ('2026-01-02', '24:99')]:
            with self.subTest(stamp=stamp):
                self.assertTrue(feedback.validate(sample(publishedAt=stamp, cutoffTime=cutoff)))
        self.assertFalse(feedback.validate(sample(publishedAt='2026-01-07T23:59:59', cutoffTime='24:00')))
        self.assertFalse(feedback.validate(sample(publishedAt='2025-12-30', cutoffTime='11:00')))


class FeedbackCLITests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.data = self.root / 'snapshot.json'
        self.data.write_text(json.dumps(sample(readers15s=23, readers30s=18, readers60s=6,
                                               bottomReaders=2, openingType='倒叙')), encoding='utf-8')

    def cli(self, *args, code=0):
        p = subprocess.run([sys.executable, str(SCRIPTS / 'performance_feedback.py'), '--input',
                            str(self.data), *args], cwd=self.root, text=True, capture_output=True)
        self.assertEqual(p.returncode, code, p.stderr or p.stdout)
        return json.loads(p.stdout) if p.stdout else None

    def test_account_window_read_only_no_single_story_judgement(self):
        report = self.cli('--account')
        self.assertNotIn('stage', report)
        self.assertEqual(report['scope'], 'account-window')
        self.assertEqual(report['readRate'], .1)
        self.assertEqual(report['milestones']['readers60s']['shareOfReads'], .15)
        self.assertEqual(list(self.root.iterdir()), [self.data])
        self.cli('--account', '--as-of', '2026-01-07', code=2)

    def csv_input(self, lines):
        self.data = self.root / '作品.csv'
        self.data.write_text('发布日期,标题,累计展示,累计阅读,数据状态\n' + lines, encoding='utf-8-sig')

    def test_account_csv_uses_ratio_of_totals_and_excludes_unknown(self):
        self.csv_input('2026-01-08,新作,,,暂不置信\n2026-01-07,同日,1,1,有数字\n'
                       '2026-01-03,旧作,199,9,有数字\n2026-01-02,待核实,99,0,初期推荐，暂不置信\n'
                       '2026-01-01,空白,,,\n2026-01-01,零,0,0,有数字\n')
        self.cli('--account', code=2)
        report = self.cli('--account', '--as-of', '2026-01-07')
        self.assertEqual((report['totalWorks'], report['measurableWorks'], report['afterCutoff'],
                          report['unavailable']), (6, 3, 1, 2))
        self.assertEqual((report['impressions'], report['reads'], report['readRate']), (200, 10, .05))
        self.assertEqual((report['medianImpressions'], report['belowMinImpressions']), (1, 2))
        self.assertNotIn('stage', report)

    def test_csv_empty_sample_is_not_zero_and_invalid_rows_fail(self):
        self.csv_input('2026-01-08,未发布,,,\n')
        report = self.cli('--account', '--as-of', '2026-01-07')
        for key in ('impressions', 'reads', 'readRate', 'medianImpressions'):
            self.assertIsNone(report[key])
        for lines in ['2026-01-01,甲,40,1,\n' * 2, '2026-01-01,乙,1,4,\n', '2026-01-01,丙,1,0\n']:
            self.csv_input(lines)
            self.assertFalse(self.cli('--account', '--as-of', '2026-01-07', code=1)['ok'])

    def test_project_preserves_metadata_and_dry_run_does_not_write(self):
        project = self.root / 'project.json'
        project.write_text(json.dumps({'schemaVersion': CURRENT_PROJECT_SCHEMA}), encoding='utf-8')
        self.cli('--project', '.', '--dry-run')
        self.assertFalse((self.root / 'performance').exists())
        result = self.cli('--project', '.')
        snapshot = self.root / result['snapshot']
        self.assertEqual(json.loads(snapshot.read_text(encoding='utf-8')), json.loads(self.data.read_text(encoding='utf-8')))
        report = (self.root / 'performance/latest-diagnosis.md').read_text(encoding='utf-8')
        self.assertIn('15.00%', report)
        self.assertIn('倒叙', report)
        self.cli('--project', '.')
        self.assertEqual(json.loads(project.read_text(encoding='utf-8'))['performanceFeedback']['snapshotCount'], 1)

    def test_standalone_snapshot_is_idempotent_and_validation_precedes_writes(self):
        story = self.root / '甲.txt'
        story.write_text('测试稿', encoding='utf-8')
        self.cli('--story', story.name, '--dry-run')
        self.assertFalse((self.root / 'performance').exists())
        result = self.cli('--story', story.name)
        self.assertEqual(self.cli('--story', story.name)['snapshot'], result['snapshot'])
        record = json.loads((self.root / result['snapshot']).read_text(encoding='utf-8'))
        self.assertEqual(record['diagnosis']['milestones']['readers30s']['count'], 18)
        self.data.write_text(json.dumps(sample(readers60s=90)), encoding='utf-8')
        self.assertFalse(self.cli('--story', story.name, code=1)['ok'])
        self.assertEqual(len(list((self.root / 'performance').rglob('*.json'))), 1)
