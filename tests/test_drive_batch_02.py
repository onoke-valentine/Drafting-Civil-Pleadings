import json
import subprocess
import sys
import unittest
from pathlib import Path

from civil_pleadings.catalog import TEMPLATES
from civil_pleadings.examples import example_values
from civil_pleadings.templates import get_template, render
import civil_pleadings.notice_of_withdrawal as now
import civil_pleadings.taxation_application as ta
import civil_pleadings.taxation_opposition_submissions as tos
import civil_pleadings.taxation_rejoinder_submissions as trs
import civil_pleadings.preliminary_points_of_law_submissions as pplos
import civil_pleadings.constitutional_notice_of_presentation as cnop

BATCH = [
    ('notice-of-withdrawal', now,
     ['NOTICE OF WITHDRAWAL', 'withdraw', 'DRAWN & FILED BY'],
     ['CHIRAHIRA', 'KABBANGI']),
    ('taxation-application', ta,
     ['MISCELLANEOUS APPLICATION FOR TAXATION', 'TAKE NOTICE', 'Certificate of Taxation', 'AFFIDAVIT IN SUPPORT', 'COMMISSIONER FOR OATHS'],
     ['094 OF 2026', '20 October']),
    ('taxation-opposition-submissions', tos,
     ['ARGUMENTS IN OPPOSITION TO BILL OF COSTS', 'preliminary objections', 'OPPOSED', 'NIL'],
     ['National Forestry', 'NATIONAL FORESTRY', 'Premchand']),
    ('taxation-rejoinder-submissions', trs,
     ['REJOINDER', 'ECCMIS', 'instruction fees', 'commissioning'],
     ['CHEMORE', 'FRM']),
    ('preliminary-points-of-law-submissions', pplos,
     ['PRELIMINARY POINTS OF LAW', 'Order 6 rule 28', 'creature of statute', 'cause of action', 'taxing Act'],
     ['KICKS', 'NAKIBALI']),
    ('constitutional-notice-of-presentation', cnop,
     ['NOTICE OF PRESENTATION', 'ATTORNEY GENERAL', 'seven (7) days', 'REGISTRAR'],
     ['CHEMORE', 'COA-00-CV-CPC-0001-2024']),
]


def joined(module):
    return ('\n'.join(text for _, text, _ in module.SECTIONS) + '\n'
            + '\n'.join(text for _, text in module.EXAMPLE))


class DriveBatch02Tests(unittest.TestCase):
    def test_all_registered(self):
        for slug, _, _, _ in BATCH:
            self.assertIn(slug, TEMPLATES, slug)

    def test_required_content(self):
        for slug, module, phrases, _ in BATCH:
            text = joined(module)
            for phrase in phrases:
                self.assertIn(phrase, text, (slug, phrase))

    def test_caption_first(self):
        for slug, module, _, _ in BATCH:
            headings = [heading for heading, _, _ in module.SECTIONS]
            self.assertIn(headings[0], {'Caption', 'Motion caption'}, slug)

    def test_anonymized(self):
        for slug, module, _, banned in BATCH:
            text = joined(module)
            for name in banned:
                self.assertNotIn(name, text, (slug, name))

    def test_templates_json_in_sync(self):
        for slug, _, _, _ in BATCH:
            self.assertEqual(get_template(slug),
                             json.loads(Path('docs', 'templates', slug + '.json').read_text(encoding='utf-8')))

    def test_example_renders_clean(self):
        for slug, _, _, _ in BATCH:
            self.assertNotIn('{{', render(slug, example_values(slug)))

    def test_site_builds(self):
        subprocess.run([sys.executable, 'scripts/build_site.py'], check=True)


if __name__ == '__main__':
    unittest.main()
