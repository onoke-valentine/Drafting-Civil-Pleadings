import json
import subprocess
import sys
import unittest
from pathlib import Path

from civil_pleadings.catalog import TEMPLATES
from civil_pleadings.examples import example_values
from civil_pleadings.templates import get_template, render
import civil_pleadings.human_rights_enforcement_motion as human_rights_enforcement_motion
import civil_pleadings.caveat_removal_motion as caveat_removal_motion

HR_BANNED = ['NAMUDDO', 'Namuddo', 'KALYANGO', 'Kalyango', 'EACOP', 'East African Crude Oil',
             'Luzira', 'Central Police Station', 'Byamugisha', 'Arinaitwe Peter',
             'Moriah Advocates', 'WATTI', 'KWARIJA', 'WATTI RONALD', 'EACOP Project']
CAVEAT_BANNED = ['TABAARO', 'Tabaaro', 'KAIRU', 'Kairu', 'MPUMUDDE', 'Mpumudde', 'MUKOGE',
                 'Mukoge', 'FIXED', 'Mutyabule', 'Jinja Municipality', 'Kairu Thomas']

BATCH = [
    ('human-rights-enforcement-motion', human_rights_enforcement_motion,
     ['NOTICE OF MOTION', 'Article 50', 'Human Rights (Enforcement) Act',
      'general damages', 'exemplary', 'vicariously', 'permanent injunction',
      'COUNSEL FOR THE APPLICANTS', 'costs of this application'],
     HR_BANNED),
    ('caveat-removal-motion', caveat_removal_motion,
     ['NOTICE OF MOTION', 'Registration of Titles Act', 'caveat',
      'Commissioner Land Registration', 'vacate', 'instrument',
      'COUNSEL FOR THE APPLICANTS', 'costs of this application'],
     CAVEAT_BANNED),
]


def joined(module):
    return ('\n'.join(text for _, text, _ in module.SECTIONS) + '\n'
            + '\n'.join(text for _, text in module.EXAMPLE))


class DriveBatch07Tests(unittest.TestCase):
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
