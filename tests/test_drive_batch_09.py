import json
import subprocess
import sys
import unittest
from pathlib import Path

from civil_pleadings.catalog import TEMPLATES
from civil_pleadings.examples import example_values
from civil_pleadings.templates import get_template, render
import civil_pleadings.distress_for_rent_certificate_motion as distress_for_rent_certificate_motion
import civil_pleadings.tenant_lockout_re_entry_motion as tenant_lockout_re_entry_motion

DISTRESS_BANNED = ['KAWUKI', 'Kawuki', 'KATABAZI', 'Katabazi', 'BASOITA', 'Basoita',
                   'Bainho', 'Jingo', 'Ssempijja', 'MINAKI', 'Minaki', 'Kato Tonny',
                   'SSEKAMANYA', 'Ssekmanya', 'KIBERU', 'Kiberu', 'LUWAGA', 'Luwaga',
                   'MIRHAN', 'Matovu', 'Kateregga', 'MUTUNDWE', 'Mutundwe', 'Mbaawo',
                   'MUKIBI', 'Mukibi', 'NAMUGERERE', 'MUWONGE', 'Muwonge', 'NAKITTO',
                   'Nakitto', 'NAKAYIZA', 'Nakayiza', 'NATETE', 'Natette', 'Lubaga',
                   'KITA-KA']
LOCKOUT_BANNED = ['SENTONGO', 'Sentongo', 'SSEGAWA', 'Ssegawa', 'KCCA', 'Bodaboda',
                  'Crimson', 'Rubaga', 'martys road', 'Martyn']

BATCH = [
    ('distress-for-rent-certificate-motion', distress_for_rent_certificate_motion,
     ['NOTICE OF MOTION (EX PARTE)', 'Distress for Rent (Bailiffs) Act',
      'Order 52 rules 1 and 3', 'special certificate to levy distress',
      'rent arrears', 'DRAWN AND FILED BY'],
     DISTRESS_BANNED),
    ('tenant-lockout-re-entry-motion', tenant_lockout_re_entry_motion,
     ['NOTICE OF MOTION', 'Judicature Act', 'section 98 of the Civil Procedure Act',
      'order of re-entry', 'quiet possession', 'temporary injunction',
      'DRAWN AND FILED BY'],
     LOCKOUT_BANNED),
]


def joined(module):
    return ('\n'.join(text for _, text, _ in module.SECTIONS) + '\n'
            + '\n'.join(text for _, text in module.EXAMPLE))


class DriveBatch09Tests(unittest.TestCase):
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
