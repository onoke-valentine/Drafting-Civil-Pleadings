import re
import subprocess
import sys
import unittest
from pathlib import Path
from civil_pleadings.electronic_service_affidavit import EXAMPLE
from civil_pleadings.templates import get_template, render
from civil_pleadings.examples import example_values


class ElectronicServiceAndOrderTest(unittest.TestCase):
    def test_affidavit_and_template(self):
        text = '\n'.join(part for _, part in EXAMPLE)
        for phrase in ('AFFIDAVIT OF SERVICE', '11 September 2026', '11 a.m.', 'tenancy agreement', 'informed by counsel', 'disguised', 'WhatsApp', 'Annexure A', 'Annexure B', 'Annexure C', 'COMMISSIONER FOR OATHS'):
            self.assertIn(phrase, text)
        self.assertNotIn('0702431042', text)
        slug = 'electronic-service-affidavit'
        self.assertGreaterEqual(len(get_template(slug)['sections']), 5)
        self.assertNotIn('{{', render(slug, example_values(slug)))
        self.assertIn('Verify', get_template(slug)['safety'])

    def test_combined_guide_places_plaint_before_evidence(self):
        subprocess.run([sys.executable, 'scripts/build_site.py'], check=True)
        for slug in ('wrongful-arrest-evidence', 'wrongful-arrest-plaint', 'property-rates-evidence', 'property-rates-recovery-plaint', 'vehicle-sale-fraud-evidence', 'vehicle-sale-fraud-plaint', 'two-loan-evidence', 'two-loan-summary-plaint', 'two-loan-verifying-affidavit'):
            page = Path('_site/guides', slug + '.html').read_text()
            # Test visible worked documents, not navigation or annotated templates.
            body = page[page.index('<article class="guide-main">'):]
            self.assertRegex(body, r'<h1>Plaint:')
            self.assertLess(re.search(r'\n\nPLAINT(?:\n|</div>)', body).start(), body.index('SUMMARY OF EVIDENCE'), slug)
