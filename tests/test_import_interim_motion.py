import json
import subprocess
import sys
import unittest
from pathlib import Path
from civil_pleadings.examples import example_values
from civil_pleadings.import_interim_motion import EXAMPLE
from civil_pleadings.templates import get_template, render


class ImportInterimMotionTests(unittest.TestCase):
    def test_motion_and_affidavit(self):
        text = '\n'.join(part for _, part in EXAMPLE)
        for phrase in ('NOTICE OF MOTION (EX PARTE)', 'Order 52 rules 1, 2 and 3', '11 March 2022', '30 June 2022', 'Tanzania', 'VAT of 18%', 'bi-monthly returns', 'temporary injunction', 'AFFIDAVIT IN SUPPORT', 'my lawyers', 'COMMISSIONER FOR OATHS', '[Witness name to be verified]'):
            self.assertIn(phrase, text)
        for name in ('AHIMBISIBWE', 'MUSHAGARA', 'AG INVESTMENTS'):
            self.assertNotIn(name, text.upper())
        self.assertLess(text.index('NOTICE OF MOTION'), text.index('AFFIDAVIT IN SUPPORT'))
        self.assertLess(text.index('AFFIDAVIT IN SUPPORT'), text.index('SUMMARY OF EVIDENCE'))
        slug = 'import-clearance-interim-motion'
        template = get_template(slug)
        self.assertEqual(template, json.loads(Path('docs/templates', slug + '.json').read_text()))
        self.assertNotIn('{{', render(slug, example_values(slug)))
        self.assertIn('advice and disclosed source', template['fields'])

    def test_site_and_pdf(self):
        subprocess.run([sys.executable, 'scripts/build_site.py'], check=True)
        slug = 'import-clearance-interim-motion'
        page = Path('_site/guides', slug + '.html').read_text()
        self.assertIn('<h1>Notice of motion: interim import clearance order</h1>', page)
        worked = page[page.index('id="worked-example"'):]
        self.assertLess(worked.index('NOTICE OF MOTION'), worked.index('AFFIDAVIT IN SUPPORT'))
        self.assertLess(worked.index('AFFIDAVIT IN SUPPORT'), worked.index('SUMMARY OF EVIDENCE'))
        self.assertIn('11 March 2022', worked)
        self.assertTrue(Path('_site/pdf', slug + '.pdf').exists())
