import json
import subprocess
import sys
import unittest
from pathlib import Path
from civil_pleadings.gps_subscription_plaint import EXAMPLE
from civil_pleadings.examples import example_values
from civil_pleadings.templates import get_template, render


class GPSTrackingTests(unittest.TestCase):
    def test_example_and_template(self):
        text = '\n'.join(part for _, part in EXAMPLE)
        self.assertLess(text.index('PLAINT UNDER SUMMARY'), text.index('SUMMARY OF EVIDENCE'))
        for phrase in ('56 GPS', 'UGX 53,000', 'UGX 71,974,000', '10 April 2019', 'January 2021', 'Annexures C1, C2, C3 and C4', 'to be reconciled', 'SUMMONS IN SUMMARY SUIT ON PLAINT', 'period prescribed'):
            self.assertIn(phrase, text)
        for name in ('BYARUHANGA', 'DOTT SERVICES'):
            self.assertNotIn(name, text.upper())
        slug = 'gps-subscription-summary-plaint'
        self.assertEqual(get_template(slug), json.loads(Path('docs/templates', slug + '.json').read_text()))
        self.assertNotIn('{{', render(slug, example_values(slug)))

    def test_site_and_pdf(self):
        subprocess.run([sys.executable, 'scripts/build_site.py'], check=True)
        slug = 'gps-subscription-summary-plaint'
        page = Path('_site/guides', slug + '.html').read_text()
        worked = page[page.index('id="worked-example"'):]
        self.assertLess(worked.index('PLAINT UNDER SUMMARY'), worked.index('SUMMARY OF EVIDENCE'))
        self.assertIn('SUMMONS IN SUMMARY SUIT', worked)
        self.assertTrue(Path('_site/pdf', slug + '.pdf').exists())
