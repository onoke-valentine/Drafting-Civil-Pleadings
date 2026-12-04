import json
import subprocess
import sys
import unittest
from pathlib import Path
from civil_pleadings.perimeter_wall_contract import EXAMPLE
from civil_pleadings.examples import example_values
from civil_pleadings.templates import get_template, render


class PerimeterWallTests(unittest.TestCase):
    def test_example_and_template(self):
        text = '\n'.join(part for _, part in EXAMPLE)
        self.assertLess(text.index('PLAINT'), text.index('SUMMARY OF EVIDENCE'))
        for phrase in ('UGX 72,238,710', 'UGX 35,000,000', 'UGX 163,129,886', 'UGX 128,600,620', 'UGX 112,940,919.33', 'Annexures C, D, E, F and G', 'to be reconciled'):
            self.assertIn(phrase, text)
        for name in ('YEFENG', 'NEBECHUKWU', 'OKOYE'):
            self.assertNotIn(name, text.upper())
        slug = 'perimeter-wall-contract-plaint'
        self.assertEqual(get_template(slug), json.loads(Path('docs/templates', slug + '.json').read_text()))
        self.assertNotIn('{{', render(slug, example_values(slug)))

    def test_site_and_pdf(self):
        subprocess.run([sys.executable, 'scripts/build_site.py'], check=True)
        slug = 'perimeter-wall-contract-plaint'
        page = Path('_site/guides', slug + '.html').read_text()
        worked = page[page.index('id="worked-example"'):]
        self.assertLess(worked.index('PLAINT'), worked.index('SUMMARY OF EVIDENCE'))
        self.assertTrue(Path('_site/pdf', slug + '.pdf').exists())
