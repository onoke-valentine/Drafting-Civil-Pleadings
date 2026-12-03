import json
import subprocess
import sys
import unittest
from pathlib import Path
from civil_pleadings.examples import example_values
from civil_pleadings.performance_contract import EXAMPLE
from civil_pleadings.templates import get_template, render


class PerformanceContractTests(unittest.TestCase):
    def test_particulars_and_order(self):
        text = '\n'.join(part for _, part in EXAMPLE)
        for phrase in ('17 February 2022', '11 March 2022', 'UGX 1,000,000', 'UGX 3,000,000', 'UGX 500,000', 'UGX 9,500,000', 'graphic design and social media advertising to be verified', 'Annexure A', 'Annexure B', 'PARTICULARS OF BREACH', 'PARTICULARS OF SPECIAL DAMAGES', 'LIST OF WITNESSES', 'LIST OF DOCUMENTS', 'LIST OF AUTHORITIES'):
            self.assertIn(phrase, text)
        for name in ('Gravity Omutujju', 'AMBIANCE DISCOTHEQUE'):
            self.assertNotIn(name, text)
        self.assertLess(text.index('\nPLAINT'), text.index('SUMMARY OF EVIDENCE'))
        slug = 'performance-contract-plaint'
        template = get_template(slug)
        self.assertEqual(template, json.loads(Path('docs/templates', slug + '.json').read_text()))
        self.assertNotIn('{{', render(slug, example_values(slug)))
        headings = [section['heading'] for section in template['sections']]
        self.assertLess(headings.index('Prayer and close'), headings.index('Evidence caption'))

    def test_site_and_pdf(self):
        subprocess.run([sys.executable, 'scripts/build_site.py'], check=True)
        slug = 'performance-contract-plaint'
        page = Path('_site/guides', slug + '.html').read_text()
        self.assertIn('<h1>Plaint: missed music performance</h1>', page)
        worked = page[page.index('id="worked-example"'):]
        self.assertLess(worked.index('\nPLAINT</div>'), worked.index('SUMMARY OF EVIDENCE'))
        for phrase in ('UGX 9,500,000', 'Annexure B', 'LIST OF DOCUMENTS'):
            self.assertIn(phrase, worked)
        self.assertTrue(Path('_site/pdf', slug + '.pdf').exists())
