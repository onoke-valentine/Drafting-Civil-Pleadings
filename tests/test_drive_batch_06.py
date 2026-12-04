import json
import subprocess
import sys
import unittest
from pathlib import Path

from civil_pleadings.catalog import TEMPLATES
from civil_pleadings.examples import example_values
from civil_pleadings.templates import get_template, render
import civil_pleadings.judicial_review_notice_motion as judicial_review_notice_motion

JR_BANNED = ['NTINDA', 'Ntinda', 'RWAKAZAIRWE', 'Rwakazairwe', 'KAFEERO', 'Kafeero',
             'KCCA', 'KAMPALA CAPITAL CITY', 'MAKERERE', 'Makerere', 'CONVOCATION', 'Convocation',
             'UNIVERSITY COUNCIL', 'Gem Advocates', 'Kirungi', '0292 of 2026', '0295 of 2026',
             '0296 of 2026', 'NTINDA NEW MARKET', '1805736', '1804036', '1793399']

BATCH = [
    ('judicial-review-notice-motion', judicial_review_notice_motion,
     ['NOTICE OF MOTION', 'section 37 of the Judicature Act', 'Judicature (Judicial Review) Rules, 2009',
      'certiorari', 'ultra vires', 'natural justice', 'legitimate expectation',
      'exhausted', 'without unreasonable delay', 'COUNSEL FOR THE APPLICANTS', 'costs of this application'],
     JR_BANNED),
]


def joined(module):
    return ('\n'.join(text for _, text, _ in module.SECTIONS) + '\n'
            + '\n'.join(text for _, text in module.EXAMPLE))


class DriveBatch06Tests(unittest.TestCase):
    def test_all_registered(self):
        for slug, _, _, _ in BATCH:
            self.assertIn(slug, TEMPLATES, slug)

    def test_required_content(self):
        for slug, module, required, _ in BATCH:
            text = joined(module)
            for phrase in required:
                self.assertIn(phrase, text, (slug, phrase))

    def test_caption_first(self):
        for slug, module, _, _ in BATCH:
            self.assertTrue(module.SECTIONS[0][1].startswith('THE REPUBLIC OF UGANDA'), slug)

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
