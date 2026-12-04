import json
import subprocess
import sys
import unittest
from pathlib import Path
from civil_pleadings.land_sale_balance import EXAMPLE
from civil_pleadings.examples import example_values
from civil_pleadings.templates import get_template, render


class LandSaleBalanceTests(unittest.TestCase):
    def test_example_and_template(self):
        text = '\n'.join(part for _, part in EXAMPLE)
        self.assertLess(text.index('PLAINT UNDER SUMMARY'), text.index('SUMMARY OF EVIDENCE'))
        for phrase in ('5 February 2022', 'UGX 400,000,000', 'UGX 65,000,000', 'one month', 'Annexure A', 'to be verified', 'AFFIDAVIT VERIFYING PLAINT', 'COMMISSIONER FOR OATHS'):
            self.assertIn(phrase, text)
        for name in ('KALUNGI', 'SENTONGO', 'SSEMADALI'):
            self.assertNotIn(name, text.upper())
        slug = 'land-sale-balance-summary-plaint'
        self.assertEqual(get_template(slug), json.loads(Path('docs/templates', slug + '.json').read_text()))
        self.assertNotIn('{{', render(slug, example_values(slug)))

    def test_site_and_pdf(self):
        subprocess.run([sys.executable, 'scripts/build_site.py'], check=True)
        slug = 'land-sale-balance-summary-plaint'
        page = Path('_site/guides', slug + '.html').read_text()
        worked = page[page.index('id="worked-example"'):]
        self.assertLess(worked.index('PLAINT UNDER SUMMARY'), worked.index('SUMMARY OF EVIDENCE'))
        self.assertIn('AFFIDAVIT VERIFYING PLAINT', worked)
        self.assertTrue(Path('_site/pdf', slug + '.pdf').exists())
