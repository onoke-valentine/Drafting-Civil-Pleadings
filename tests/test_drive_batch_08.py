import json
import subprocess
import sys
import unittest
from pathlib import Path

from civil_pleadings.catalog import TEMPLATES
from civil_pleadings.examples import example_values
from civil_pleadings.templates import get_template, render
import civil_pleadings.vehicle_seizure_release_motion as vehicle_seizure_release_motion
import civil_pleadings.mental_health_adjudication_motion as mental_health_adjudication_motion
import civil_pleadings.nira_disclosure_motion as nira_disclosure_motion

VEHICLE_BANNED = ['Greenwheels', 'greenwheels', 'KAYUNGA', 'Kayunga', 'JAMIRU', 'Jamiru',
                  'NAMANDA', 'Namanda', 'UMA295LU', 'LB4KODCK', 'Fortbe', 'Kisiki',
                  'Bukeere', 'Mukono District', 'Okumu', 'OKUMU']
MENTAL_HEALTH_BANNED = ['HAMIDU', 'Hamidude', 'LWAKASAIJJA', 'Lwakasaijja', 'ODWERI', 'Odweri',
                        'MUKONO', 'Mukono', 'Butabika', 'BUTABIKA', 'KALISA', 'Kalisa',
                        'AMAL', 'Nakisozi', 'Kalunga']
NIRA_BANNED = ['BATAMULIZA', 'Batamuliza', 'Tandeka', 'EFULAYIMU', 'Kabayiza', 'KABAYIZA',
               'BINIKIRIRO', 'SEMBABULE', 'Mawogola', 'MAWOGOLA', '1699', '1840052',
               'Barani Advocates', 'Tumusiime']

BATCH = [
    ('vehicle-seizure-release-motion', vehicle_seizure_release_motion,
     ['NOTICE OF MOTION (EX PARTE)', 'section 98 of the Civil Procedure Act',
      'Order 52 rules 1 to 3', 'TAKE NOTICE', 'handed over',
      'authorised agent', 'police station', 'chassis number'],
     VEHICLE_BANNED),
    ('mental-health-adjudication-motion', mental_health_adjudication_motion,
     ['NOTICE OF MOTION', 'Mental Health Act, Cap. 308', 'Order 52 rules 1, 2 and 3',
      'person of unsound mind', 'manager', 'diagnosed', 'best interests',
      'Drawn and filed by'],
     MENTAL_HEALTH_BANNED),
    ('nira-disclosure-motion', nira_disclosure_motion,
     ['NOTICE OF MOTION', 'Registration of Persons Act, Cap. 332',
      'NATIONAL IDENTIFICATION AND REGISTRATION AUTHORITY', 'certified copies',
      'SCHEDULE', 'persons schedule', 'solely for use', 'Drawn and filed by'],
     NIRA_BANNED),
]


def joined(module):
    return ('\n'.join(text for _, text, _ in module.SECTIONS) + '\n'
            + '\n'.join(text for _, text in module.EXAMPLE))


class DriveBatch08Tests(unittest.TestCase):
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
