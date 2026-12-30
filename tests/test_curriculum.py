"""Structural guarantees for both course editions, without browser dependencies."""
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class Curriculum(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.page = (ROOT / 'index.html').read_text()
        cls.book = (ROOT / 'CURRICULUM.md').read_text()
        cls.weeks = json.loads((ROOT / 'course/weeks.json').read_text())
        cls.days = json.loads((ROOT / 'course/days.json').read_text())

    def test_every_chapter_is_reachable_in_both_editions(self):
        for week in self.weeks:
            name = 'week-' + week['number']
            self.assertEqual(self.book.count(f'id="{name}"'), 1)
            self.assertIn(f'](#{name})', self.book)
            for suffix in ['', '-theory', '-days', '-lab', '-pass']:
                self.assertEqual(self.page.count(f'id="{name}{suffix}"'), 1)
            for field in ['question', 'assignment', 'application', 'deliverable', 'criteria', 'bridge']:
                self.assertTrue(week[field].strip())
        for text in [self.book, self.page]:
            self.assertEqual(text.count('<summary>Compare your answer</summary>'), 12)
            self.assertNotRegex(text, r'{{\w+}}')
            self.assertNotIn('course/plan.txt', text)

    def test_daily_records_stay_in_order(self):
        self.assertEqual(len(self.days), 72)
        self.assertEqual(self.page.count('type="checkbox"'), 216)
        self.assertEqual(re.findall(r'id="day-(\d+)"', self.page), list(map(str, range(1, 73))))
        for day in self.days:
            self.assertEqual(len(day['blocks']), 3)
            self.assertTrue(day['evidence'])
            for block in day['blocks']:
                self.assertTrue(block['task'].strip())
        self.assertIn('#day-72', self.page)
        self.assertIn('#week-12-pass', self.page)

    def test_sibling_links_are_pinned(self):
        links = json.loads((ROOT / 'course/links.json').read_text())
        for name, revision in links['revisions'].items():
            self.assertRegex(revision, '^[0-9a-f]{40}$')
            self.assertIn(f'/{name}/blob/{revision}/', self.book)
        for lesson in links['lessons'].values():
            if 'anchor' in lesson:
                self.assertGreater(lesson['line'], 0)

    def test_integrated_inventory_and_time(self):
        inventory = json.loads((ROOT / 'course/links.json').read_text())['lessons']
        assigned = [
            'DK01 DK02 DK03 DK04 DK05 DK06',
            'DK07 DK08 DK10 DK11',
            'DK12 DK13',
            'DK14 DK15 DK16 DK17',
            'DK18 OBS01 OBS02 OBS03 OBS04 OBS05 OBS06 OBS15 TF01 TF02 TF03 TF04 TF05 TF06 TF07',
            'OBS07 OBS08 OBS09 OBS11 OBS12 OBS13 OBS17 AWS01 AWS02 AWS04 AWS05 AWS06 AWS07',
            'DK19 TF08 TF09 TF10 TF11 TF12 TF13 TF14 AWS09 AWS10 AWS12 AWS14 AWS15 AWS16 AWS18 CI01 CI02 CI03 CI04 CI05 CI06 CI07 CI09',
            'DK20 OBS18 TF15 TF16 TF18 CI10 CI11 CI12 CI13 CI14 CI15 CI16 CI17 CI18',
            'DS01 DS02 DS03 DS04 DS05 DS06 DS16 PERF01 PERF02 PERF03 PERF04 PERF05 PERF06 PERF10 PERF12',
            'DS10 DS11 DS13 DS14 DS15 DS20 DS21 PERF08 PERF09 PERF13 PERF15',
            'DS17 DS18 DS19 PERF14 PERF16 PERF17 PERF18 PERF19',
            'DS22 PERF20',
        ]
        for i, keys in enumerate(assigned, 1):
            covered = [k for day in self.days[(i-1)*6:i*6] for b in day['blocks'] for k in b.get('excerpts', [])]
            self.assertCountEqual(covered, keys.split())
            self.assertTrue(all(inventory[k]['week'] == i for k in covered))
        self.assertEqual(sum(len(w.split()) for w in assigned), 117)
        optional = [k for k,v in inventory.items() if 'week' in v and v['week'] is None]
        self.assertEqual(len(optional), 17)
        for k in optional:
            self.assertIn(inventory[k]['label'], self.page.split('id="optional"')[1].split('</section>')[0])
        self.assertEqual(len(re.findall(r'<strong>Budget:</strong>', self.page)), 216)
        self.assertEqual(self.page.count(' · 2 h</strong>')*2, 432)
        for i in range(1, 73):
            self.assertEqual(self.book.count(f'id="day-{i}"'), 1)
            for slot in range(1,4):
                for edition in [self.book, self.page]:
                    self.assertEqual(edition.count(f'id="day-{i}-block-{slot}"'), 1)
        self.assertNotIn('../C-lern/', self.page)
        self.assertIn('../performance-learn/index.html#PERF01-lab', self.page)

    def test_sibling_installed_alias_missing_and_canonical_precedence(self):
        import sys
        import tempfile
        sys.path.insert(0, str(ROOT / 'tools'))
        from check_links import resolve
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            self.assertIsNone(resolve(root, 'perfomance-learn', ['performance-learn']))
            alias = root / 'performance-learn'
            alias.mkdir()
            self.assertEqual(resolve(root, 'perfomance-learn', ['performance-learn']), alias)
            canonical = root / 'perfomance-learn'
            canonical.mkdir()
            self.assertEqual(resolve(root, 'perfomance-learn', ['performance-learn']), canonical)
