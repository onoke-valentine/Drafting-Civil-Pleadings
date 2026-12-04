import json
import subprocess
import sys
import unittest
from pathlib import Path
from civil_pleadings.registrar_appointment import EXAMPLE
from civil_pleadings.examples import example_values
from civil_pleadings.templates import get_template, render


class RegistrarAppointmentTests(unittest.TestCase):
    def test_example_and_template(self):
        text = '\n'.join(part for _, part in EXAMPLE)
        self.assertLess(text.index('PLAINT'), text.index('SUMMARY OF EVIDENCE'))
        for phrase in ('17 August 2021', '5 June 2018', 'UGX 5,581,170', 'UGX 7,750,371', 'UGX 103,729,876', 'UGX 4,678,421', 'amount to be reconciled', 'Annexure B'):
            self.assertIn(phrase, text)
        for name in ('KIGANDA', 'MAKERERE', 'KAWEESA'):
            self.assertNotIn(name, text.upper())
        slug = 'registrar-appointment-plaint'
        self.assertEqual(get_template(slug), json.loads(Path('docs/templates', slug + '.json').read_text()))
        self.assertNotIn('{{', render(slug, example_values(slug)))

    def test_site_and_pdf(self):
        subprocess.run([sys.executable, 'scripts/build_site.py'], check=True)
        slug = 'registrar-appointment-plaint'
        page = Path('_site/guides', slug + '.html').read_text()
        worked = page[page.index('id="worked-example"'):]
        self.assertLess(worked.index('PLAINT'), worked.index('SUMMARY OF EVIDENCE'))
        self.assertTrue(Path('_site/pdf', slug + '.pdf').exists())
