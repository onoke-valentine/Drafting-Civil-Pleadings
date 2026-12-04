import json
import subprocess
import sys
import unittest
from pathlib import Path

from civil_pleadings.catalog import TEMPLATES
from civil_pleadings.examples import example_values
from civil_pleadings.templates import get_template, render, COURT_ISSUED
import civil_pleadings.eviction_order_application as eviction_order_application
import civil_pleadings.eviction_notice as eviction_notice
import civil_pleadings.bailiff_return_of_warrant_letter as bailiff_return_of_warrant_letter
import civil_pleadings.warrant_of_attachment_sale as warrant_of_attachment_sale

EVICTION_BANNED = ['OWORA', 'NOAH', 'FEIBE', 'NYADOI', 'JWANGA', 'OKACH', 'LAMU CHOW', 'NYAKECHO',
                   'ADIKINI', 'YOSIA OBBO', 'ZAKANI ONO', 'APPOLO', 'YONA ODOI', 'MASINDE', 'DDAMULIRA',
                   'LODOVIC', 'MUKAGA', 'MANDWA', 'WANDERA JOHN', 'BUSOKE', 'AUSI CLEMENT', 'FRED OUMA',
                   'KUNDU', 'HABIBU', 'Kampala Associated Advocates', 'KAMPALA ASSOCIATED ADVOCATES',
                   'Nabisinde', '1156 Folio', 'Bukemba', '061-1999']

BATCH = [
    ('eviction-order-application', eviction_order_application,
     ['APPLICATION FOR AN EVICTION ORDER', 'Constitution (Land Evictions) (Practice) Directions',
      'prescribed Form A', 'prescribed notice', 'warrant of eviction', 'ADVOCATES FOR THE APPLICANTS'],
     EVICTION_BANNED),
    ('eviction-notice', eviction_notice,
     ['NOTICE OF EVICTION', 'Constitution (Land Evictions) (Practice) Directions',
      'court bailiff', 'REGISTRAR', 'household'],
     EVICTION_BANNED),
    ('bailiff-return-of-warrant-letter', bailiff_return_of_warrant_letter,
     ['RETURN OF WARRANT OF ARREST', 'return the warrant', 'renewal of a fresh warrant',
      'Yours faithfully', 'Bailiff of the Court'],
     ['SWIFT AUCTIONEERS', 'Swift Auctioneers', 'MIGADDE', 'dmigadde', 'MUGYERWA', 'KABASINGUZI',
      '0787 195 269', '0704 127 721', '0772 411 102', '0702 421 102', 'Kisozi Complex', 'Nakasero',
      '0-047 of 2025', '167 of 2019']),
    ('warrant-of-attachment-sale', warrant_of_attachment_sale,
     ['WARRANT OF ATTACHMENT AND SALE OF MOVEABLE PROPERTY IN EXECUTION', 'Order 22 rule 40',
      'public auction', 'thirty (30) days', 'MAGISTRATE'],
     ['ITHUBA', 'BENCHMARK TECHNOLOGIES', 'Ainebyona', 'AINEBYONA', 'DAK & Co', 'Baleese', 'Bazilake',
      'ABBA', 'UBP', '316,589,637', 'Neumbe', 'KIDASA', 'Kidasa', 'Buganda Road', 'BUGANDA ROAD']),
]


def joined(module):
    return ('\n'.join(text for _, text, _ in module.SECTIONS) + '\n'
            + '\n'.join(text for _, text in module.EXAMPLE))


class DriveBatch04Tests(unittest.TestCase):
    def test_all_registered(self):
        for slug, _, _, _ in BATCH:
            self.assertIn(slug, TEMPLATES, slug)

    def test_required_content(self):
        for slug, module, phrases, _ in BATCH:
            text = joined(module)
            for phrase in phrases:
                self.assertIn(phrase, text, (slug, phrase))

    def test_caption_first(self):
        allowed = {'Caption', 'Reference and addressee'}
        for slug, module, _, _ in BATCH:
            headings = [heading for heading, _, _ in module.SECTIONS]
            self.assertIn(headings[0], allowed, slug)

    def test_court_issued_flagged(self):
        flagged = {'eviction-notice', 'warrant-of-attachment-sale'}
        self.assertTrue(flagged <= COURT_ISSUED)
        for slug in flagged:
            self.assertIn(slug, COURT_ISSUED)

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
