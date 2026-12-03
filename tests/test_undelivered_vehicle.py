import json
import subprocess
import sys
import unittest
from pathlib import Path
from civil_pleadings.undelivered_vehicle import EXAMPLE
from civil_pleadings.templates import get_template, render
from civil_pleadings.examples import example_values


class UndeliveredVehicleTests(unittest.TestCase):
    def test_detailed_plaint_precedes_evidence(self):
        slug = 'undelivered-vehicle-plaint'
        text = '\n'.join(body for _, body in EXAMPLE)
        for phrase in ('24 December 2021', '30 March 2022', 'UGX 25,000,000', 'transport business', 'Annexure A', 'Annexure B', 'market value', 'commercial rate', 'court rate', 'LIST OF WITNESSES', 'LIST OF DOCUMENTS', 'LIST OF AUTHORITIES'):
            self.assertIn(phrase, text)
        self.assertLess(text.index('\nPLAINT'), text.index('SUMMARY OF EVIDENCE'))
        self.assertNotIn('UBC 352A', text)
        self.assertNotIn('{{', render(slug, example_values(slug)))
        structure = get_template(slug)
        headings = [item['heading'] for item in structure['sections']]
        self.assertLess(headings.index('Prayer and close'), headings.index('Evidence caption'))
        self.assertEqual(json.loads(Path('docs/templates', slug + '.json').read_text()), structure)

    def test_site_title_and_order(self):
        subprocess.run([sys.executable, 'scripts/build_site.py'], check=True)
        slug = 'undelivered-vehicle-plaint'
        page = Path('_site/guides', slug + '.html').read_text()
        self.assertIn('<h1>Plaint: undelivered motor vehicle</h1>', page)
        body = page[page.index('id="worked-example"'):]
        self.assertLess(body.index('\nPLAINT</div>'), body.index('SUMMARY OF EVIDENCE'))
        for phrase in ('24 December 2021', '30 March 2022', 'Annexure A', 'Annexure B', 'LIST OF WITNESSES'):
            self.assertIn(phrase, body)
        self.assertTrue(Path('_site/pdf', slug + '.pdf').exists())
