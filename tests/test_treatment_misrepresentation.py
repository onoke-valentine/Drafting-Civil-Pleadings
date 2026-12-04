import json
import subprocess
import sys
import unittest
from pathlib import Path
from civil_pleadings.treatment_misrepresentation import EXAMPLE
from civil_pleadings.examples import example_values
from civil_pleadings.templates import get_template, render


class TreatmentMisrepresentationTests(unittest.TestCase):
    def test_example_and_template(self):
        text = '\n'.join(part for _, part in EXAMPLE)
        for phrase in ('six months', 'June 2021', 'UGX 100,000,000', 'Annexure E', 'PARTICULARS OF NEGLIGENT OR FRAUDULENT MISREPRESENTATION', 'SUMMARY OF EVIDENCE', 'LIST OF AUTHORITIES', 'Interest at court rate'):
            self.assertIn(phrase, text)
        for name in ('NATA', 'ODYEK', 'ANGOLE', 'ELAND'):
            self.assertNotIn(name, text.upper())
        slug = 'treatment-misrepresentation-plaint'
        self.assertEqual(get_template(slug), json.loads(Path('docs/templates', slug + '.json').read_text()))
        self.assertNotIn('{{', render(slug, example_values(slug)))

    def test_site_and_pdf(self):
        subprocess.run([sys.executable, 'scripts/build_site.py'], check=True)
        slug = 'treatment-misrepresentation-plaint'
        page = Path('_site/guides', slug + '.html').read_text()
        self.assertIn('SUMMARY OF EVIDENCE', page)
        self.assertIn('Plaint: treatment misrepresentation', page)
        self.assertTrue(Path('_site/pdf', slug + '.pdf').exists())
