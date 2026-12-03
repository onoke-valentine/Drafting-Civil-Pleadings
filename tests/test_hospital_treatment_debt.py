import json
import subprocess
import sys
import unittest
from pathlib import Path

from civil_pleadings.hospital_treatment_debt import EXAMPLE
from civil_pleadings.examples import example_values
from civil_pleadings.templates import get_template, render


class HospitalTreatmentDebtTests(unittest.TestCase):
    def test_plaint_and_template(self):
        text = '\n'.join(part for _, part in EXAMPLE)
        for phrase in ('PLAINT', '9 August 2021', '10 August 2021', 'UGX 82,604,494', 'Annexure A', 'Annexure B', 'Annexure C', 'Annexure D', 'from the date of judgment'):
            self.assertIn(phrase, text)
        for name in ('MUGABE', 'LABEJA', 'TORRES', 'INTERNATIONAL HOSPITAL'):
            self.assertNotIn(name, text.upper())
        slug = 'hospital-treatment-debt-plaint'
        template = get_template(slug)
        self.assertEqual(template, json.loads(Path('docs/templates', slug + '.json').read_text()))
        self.assertIn('authorization', template['fields'])
        self.assertNotIn('{{', render(slug, example_values(slug)))

    def test_site_and_pdf(self):
        subprocess.run([sys.executable, 'scripts/build_site.py'], check=True)
        slug = 'hospital-treatment-debt-plaint'
        page = Path('_site/guides', slug + '.html').read_text()
        self.assertIn('UGX 82,604,494', page)
        self.assertTrue(Path('_site/pdf', slug + '.pdf').exists())
