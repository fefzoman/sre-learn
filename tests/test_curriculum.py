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

    def test_three_repository_plan(self):
        plan = (ROOT / 'STUDY-PLAN.md').read_text()
        tracks = json.loads((ROOT / 'course/tracks.json').read_text())
        sources = json.loads((ROOT / 'course/links.json').read_text())['lessons']
        self.assertEqual(len(tracks), 12)
        for i, row in enumerate(tracks):
            anchor = f'id="plan-{i+1:02}"'
            self.assertIn(anchor, self.page)
            self.assertIn(anchor, plan)
            if i < 4:
                self.assertEqual(len(row['focus']), 6)
                self.assertTrue(all(len(day) == 3 for day in row['focus']))
            for name, track in zip(('linux', 'c-learn', 'k8s-learn'), row['tracks'], strict=True):
                self.assertTrue(track['refs'])
                for key in track['refs']:
                    self.assertEqual(sources[key]['name'], name)
        for day, entry in enumerate(self.days, 1):
            self.assertIn(f'(CURRICULUM.md#day-{day})', plan)
            self.assertIn(f'id="day-{day}"', self.book)
            self.assertTrue(any(block['refs'] for block in entry['blocks']))
        for anchor in re.findall(r'\(CURRICULUM.md#([\w-]+)\)', plan):
            self.assertIn(f'id="{anchor}"', self.book)
