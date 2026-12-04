import json
import subprocess
import sys
import unittest
from pathlib import Path
from civil_pleadings.security_costs_chamber_summons import EXAMPLE
from civil_pleadings.examples import example_values
from civil_pleadings.templates import get_template, render


class SecurityCostsChamberSummonsTests(unittest.TestCase):
    def test_summons_affidavit_summary_and_template(self):
        text = '\n'.join(part for _, part in EXAMPLE)
        for phrase in ('CHAMBER SUMMONS', 'AFFIDAVIT IN SUPPORT', 'SUMMARY OF EVIDENCE', 'UGX 300,000,000', 'foreign party', 'frivolous and not likely to succeed', 'Annexure A', 'DEPOSED', 'COMMISSIONER FOR OATHS', 'number to be verified'):
            self.assertIn(phrase, text)
        self.assertLess(text.index('CHAMBER SUMMONS'), text.index('AFFIDAVIT IN SUPPORT'))
        self.assertLess(text.index('AFFIDAVIT IN SUPPORT'), text.index('SUMMARY OF EVIDENCE'))
        for name in ('MUYANJA', 'DITACO', 'ULUSLARARASI', 'MUTEAHHITLIK', 'ENOTH', 'MUGABI', 'CADER'):
            self.assertNotIn(name, text.upper())
        slug = 'security-costs-chamber-summons'
        template = get_template(slug)
        self.assertEqual(template, json.loads(Path('docs/templates', slug + '.json').read_text()))
        self.assertIn('security amount', template['fields'])
        self.assertNotIn('{{', render(slug, example_values(slug)))

    def test_site_and_pdf(self):
        subprocess.run([sys.executable, 'scripts/build_site.py'], check=True)
        slug = 'security-costs-chamber-summons'
        page = Path('_site/guides', slug + '.html').read_text()
        worked = page[page.index('id="worked-example"'):]
        self.assertLess(worked.index('CHAMBER SUMMONS'), worked.index('AFFIDAVIT IN SUPPORT'))
        self.assertIn('UGX 300,000,000', worked)
        self.assertTrue(Path('_site/pdf', slug + '.pdf').exists())
