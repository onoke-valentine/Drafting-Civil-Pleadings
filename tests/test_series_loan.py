import json
import subprocess
import sys
import unittest
from pathlib import Path
from civil_pleadings.examples import example_values
from civil_pleadings.series_loan import EXAMPLE
from civil_pleadings.templates import get_template, render


class SeriesLoanTests(unittest.TestCase):
    def test_details_and_template(self):
        text = '\n'.join(part for _, part in EXAMPLE)
        for phrase in ('UGX 42,200,000', 'series of transactions', 'thirty days', '28%', '[interest period to be specified]', '[annexure mark]', 'AFFIDAVIT IN SUPPORT OF SUMMARY ENDORSED PLAINT', 'COMMISSIONER FOR OATHS', 'LIST OF WITNESSES', 'LIST OF DOCUMENTS', 'LIST OF AUTHORITIES'):
            self.assertIn(phrase, text)
        for name in ('NIMIES', 'SEKIGUDDE', 'NANKYA'):
            self.assertNotIn(name, text.upper())
        self.assertLess(text.index('SUMMARY ENDORSED PLAINT'), text.index('AFFIDAVIT IN SUPPORT'))
        self.assertLess(text.index('AFFIDAVIT IN SUPPORT'), text.index('SUMMARY OF EVIDENCE'))
        slug = 'series-loan-summary-plaint'
        template = get_template(slug)
        self.assertEqual(template, json.loads(Path('docs/templates', slug + '.json').read_text()))
        self.assertNotIn('{{', render(slug, example_values(slug)))
        self.assertIn('transactions and repayment terms', template['fields'])

    def test_site_and_pdf(self):
        subprocess.run([sys.executable, 'scripts/build_site.py'], check=True)
        slug = 'series-loan-summary-plaint'
        page = Path('_site/guides', slug + '.html').read_text()
        self.assertIn('<h1>Plaint: loans in a series</h1>', page)
        worked = page[page.index('id="worked-example"'):]
        self.assertLess(worked.index('SUMMARY ENDORSED PLAINT'), worked.index('AFFIDAVIT IN SUPPORT'))
        self.assertLess(worked.index('AFFIDAVIT IN SUPPORT'), worked.index('SUMMARY OF EVIDENCE'))
        self.assertIn('UGX 42,200,000', worked)
        self.assertTrue(Path('_site/pdf', slug + '.pdf').exists())
