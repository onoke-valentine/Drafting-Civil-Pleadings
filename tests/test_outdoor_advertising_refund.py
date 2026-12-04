import json
import subprocess
import sys
import unittest
from pathlib import Path
from civil_pleadings.outdoor_advertising_refund import EXAMPLE
from civil_pleadings.examples import example_values
from civil_pleadings.templates import get_template, render


class OutdoorAdvertisingRefundTests(unittest.TestCase):
    def test_example_and_template(self):
        text = '\n'.join(part for _, part in EXAMPLE)
        self.assertLess(text.index('PLAINT'), text.index('SUMMARY OF EVIDENCE'))
        for phrase in ('UGX 1,004,020,000', '2008', '11 January 2019', 'Article 152', 'Annexures P1 and P2', 'Annexures AA1 and AA2', 'to be reconciled', '25%'):
            self.assertIn(phrase, text)
        for name in ('MAJESTIC VENTURES', 'MARKETING INFORMATION SYSTEM', 'EMORU'):
            self.assertNotIn(name, text.upper())
        slug = 'outdoor-advertising-refund-plaint'
        self.assertEqual(get_template(slug), json.loads(Path('docs/templates', slug + '.json').read_text()))
        self.assertNotIn('{{', render(slug, example_values(slug)))

    def test_site_and_pdf(self):
        subprocess.run([sys.executable, 'scripts/build_site.py'], check=True)
        slug = 'outdoor-advertising-refund-plaint'
        page = Path('_site/guides', slug + '.html').read_text()
        worked = page[page.index('id="worked-example"'):]
        self.assertLess(worked.index('PLAINT'), worked.index('SUMMARY OF EVIDENCE'))
        self.assertTrue(Path('_site/pdf', slug + '.pdf').exists())
