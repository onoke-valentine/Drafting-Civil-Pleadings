import json
import subprocess
import sys
import unittest
from pathlib import Path

from civil_pleadings.catalog import TEMPLATES
from civil_pleadings.examples import example_values
from civil_pleadings.templates import get_template, render
import civil_pleadings.review_of_decree_motion as review_of_decree_motion
import civil_pleadings.election_petition_expunge_affidavits_submissions as election_petition_expunge_affidavits_submissions

REVIEW_BANNED = ['KLA-00-CV-MA-0692-2026', 'KAW-00-CV-MA-0079-2026', 'Kania', 'Kirungi']
EXPUNGE_BANNED = ['Uhuru', 'Kayondo', 'Katabu', 'Tebyasa', 'Nambi Tower', 'Kitawuluzi',
                  'EXPUNGE-0017', '0017 of 2026', 'Salim']

BATCH = [
    ('review-of-decree-motion', review_of_decree_motion,
     ['NOTICE OF MOTION', 'Order 46 rules 1, 2, 4 and 8', 'section 82',
      'discovery of new and important evidence', 'mistake or error apparent on the face of the record',
      'Re Nakivubo Chemists', 'AFFIDAVIT IN SUPPORT', 'SUMMARY OF EVIDENCE',
      'DRAWN AND FILED BY'],
     REVIEW_BANNED),
    ('election-petition-expunge-affidavits-submissions', election_petition_expunge_affidavits_submissions,
     ['WRITTEN SUBMISSIONS IN SUPPORT OF THE APPLICATION', 'Local Governments Act',
      'Parliamentary Elections (Election Petitions) Rules', 'Order 6 rule 2',
      'Article 28', 'Bakireke', 'Mutembuli Yusuf', 'ECCMIS', 'expunge'],
     EXPUNGE_BANNED),
]


def joined(module):
    return ('\n'.join(text for _, text, _ in module.SECTIONS) + '\n'
            + '\n'.join(text for _, text in module.EXAMPLE))


class DriveBatch10Tests(unittest.TestCase):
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
