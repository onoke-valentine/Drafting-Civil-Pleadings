import json
import subprocess
import sys
import unittest
from pathlib import Path
from civil_pleadings.agency_marketing_refund import EXAMPLE
from civil_pleadings.examples import example_values
from civil_pleadings.templates import get_template, render


class AgencyMarketingTests(unittest.TestCase):
    def test_example_and_template(self):
        text = '\n'.join(part for _, part in EXAMPLE)
        for phrase in ('18 September 2020', 'UGX 90,980,000', 'clause B and schedule 4', 'monthly accountability', 'Annexure A', 'Annexure B', 'Annexure C', 'Annexure D', '25%'):
            self.assertIn(phrase, text)
        for name in ('MAKERERE', 'BANKSHIRE', 'RE/MAX', 'ARCADIA'):
            self.assertNotIn(name, text.upper())
        slug = 'agency-marketing-refund-plaint'
        self.assertEqual(get_template(slug), json.loads(Path('docs/templates', slug + '.json').read_text()))
        self.assertNotIn('{{', render(slug, example_values(slug)))

    def test_site_and_pdf(self):
        subprocess.run([sys.executable, 'scripts/build_site.py'], check=True)
        slug = 'agency-marketing-refund-plaint'
        page = Path('_site/guides', slug + '.html').read_text()
        self.assertIn('UGX 90,980,000', page)
        self.assertTrue(Path('_site/pdf', slug + '.pdf').exists())
