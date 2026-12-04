import json
import subprocess
import sys
import unittest
from pathlib import Path

from civil_pleadings.catalog import TEMPLATES
from civil_pleadings.examples import example_values
from civil_pleadings.templates import get_template, render, COURT_ISSUED
import civil_pleadings.stay_execution_opposition_submissions as stay_execution_opposition_submissions

OPPOSITION_BANNED = ['OTTO', 'VICENT', 'PEZHATHUMMOOTTIL', 'WILSON TOM', 'MWEBEMBEZI', 'Mwebembezi',
                     'Almond Advocates', 'ALMOND', 'SHREE GANESH', 'ENTEBBE ROAD', 'Entebbe Road',
                     '0777912102', '0782552966', 'richardmwebembezisolicitors', '206420',
                     'MEN-00', '405 of 2020', '95 of 2024', '194 of 2026', '035 of 2018',
                     '10,338', 'PIT-TEK', 'PIT TEK', 'OKELLO', 'AJOK', 'SIMAYO', 'ODONG',
                     'Odongo & Co', 'KAYONGO', 'Kayongo', 'Kiprotich', 'KIPROTICH', 'Queens Avenue',
                     'AKENA', 'Okiror', 'GULU', 'Gulu', '009 of 2010', '068 of 2020', '064/2020']

BATCH = [
    ('stay-execution-opposition-submissions', stay_execution_opposition_submissions,
     ['THE RESPONDENT\'S SUBMISSIONS IN OPPOSITION TO THE APPLICATION FOR STAY OF EXECUTION PENDING APPEAL',
      'section 79', 'Order 43 rule 1', 'Order 43 rule 4(3)',
      'notice of appeal', 'Acaye Jenesio', 'Lawrence Musiitwa', 'Umeme Limited',
      'Order 5 rule 19(2)', 'Order 49 rule 2', 'fruits of the judgment', 'dismissed with costs'],
     OPPOSITION_BANNED),
]


def joined(module):
    return ('\n'.join(text for _, text, _ in module.SECTIONS) + '\n'
            + '\n'.join(text for _, text in module.EXAMPLE))


class DriveBatch05Tests(unittest.TestCase):
    def test_all_registered(self):
        for slug, _, _, _ in BATCH:
            self.assertIn(slug, TEMPLATES, slug)

    def test_required_content(self):
        for slug, module, phrases, _ in BATCH:
            text = joined(module)
            for phrase in phrases:
                self.assertIn(phrase, text, (slug, phrase))

    def test_caption_first(self):
        allowed = {'Caption'}
        for slug, module, _, _ in BATCH:
            headings = [heading for heading, _, _ in module.SECTIONS]
            self.assertIn(headings[0], allowed, slug)

    def test_not_court_issued(self):
        for slug, _, _, _ in BATCH:
            self.assertNotIn(slug, COURT_ISSUED)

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
