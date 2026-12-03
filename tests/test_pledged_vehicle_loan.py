import json
import subprocess
import sys
import unittest
from pathlib import Path
from civil_pleadings.examples import example_values
from civil_pleadings.templates import get_template, render
from civil_pleadings.pledged_vehicle_loan import EXAMPLE


class PledgedVehicleLoanTests(unittest.TestCase):
    def test_detail_and_document_order(self):
        text = '\n'.join(part for _, part in EXAMPLE)
        for phrase in ('26 July 2020', '1 August 2020', 'UGX 16,000,000', '20% per annum', 'retained possession', 'sold the vehicle', 'Annexure A', 'AFFIDAVIT IN SUPPORT', 'COMMISSIONER FOR OATHS', 'SUMMARY OF EVIDENCE', 'LIST OF WITNESSES', 'LIST OF DOCUMENTS', 'LIST OF AUTHORITIES'):
            self.assertIn(phrase, text)
        self.assertNotIn('UAN 404W', text)
        self.assertLess(text.index('SUMMARY PLAINT'), text.index('AFFIDAVIT IN SUPPORT'))
        self.assertLess(text.index('AFFIDAVIT IN SUPPORT'), text.index('SUMMARY OF EVIDENCE'))
        slug = 'pledged-vehicle-loan-plaint'
        template = get_template(slug)
        self.assertEqual(template, json.loads(Path('docs/templates', slug + '.json').read_text()))
        headings = [section['heading'] for section in template['sections']]
        self.assertLess(headings.index('Prayer and close'), headings.index('Evidence caption'))
        self.assertNotIn('{{', render(slug, example_values(slug)))

    def test_site_and_pdf(self):
        subprocess.run([sys.executable, 'scripts/build_site.py'], check=True)
        slug = 'pledged-vehicle-loan-plaint'
        page = Path('_site/guides', slug + '.html').read_text()
        self.assertIn('<h1>Plaint: friendly loan secured by a vehicle</h1>', page)
        worked = page[page.index('id="worked-example"'):]
        self.assertLess(worked.index('SUMMARY PLAINT'), worked.index('SUMMARY OF EVIDENCE'))
        for phrase in ('UGX 16,000,000', 'Annexure A', 'AFFIDAVIT IN SUPPORT', 'LIST OF DOCUMENTS'):
            self.assertIn(phrase, worked)
        self.assertTrue(Path('_site/pdf', slug + '.pdf').exists())
