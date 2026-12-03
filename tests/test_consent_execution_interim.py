import json
import subprocess
import sys
import unittest
from pathlib import Path
from civil_pleadings.consent_execution_interim import EXAMPLE
from civil_pleadings.examples import example_values
from civil_pleadings.templates import get_template, render


class ConsentExecutionInterimTests(unittest.TestCase):
    def test_motion_affidavit_and_template(self):
        text = '\n'.join(part for _, part in EXAMPLE)
        for phrase in ('NOTICE OF MOTION', 'AFFIDAVIT IN SUPPORT OF THE NOTICE OF MOTION', 'UGX 480,000,000', '29 April 2021', '6 May 2021', '11 March 2022', '28 March 2022', 'year to be verified', 'duration to be specified', 'Annexure A', 'Annexures D and E', 'Annexure J', 'COMMISSIONER FOR OATHS'):
            self.assertIn(phrase, text)
        self.assertLess(text.index('NOTICE OF MOTION'), text.index('AFFIDAVIT IN SUPPORT'))
        for name in ('MWERU', 'ANATOLIA', 'KYESWA', 'HAGUMA', 'SPARROW'):
            self.assertNotIn(name, text.upper())
        slug = 'consent-execution-interim-motion'
        template = get_template(slug)
        self.assertEqual(template, json.loads(Path('docs/templates', slug + '.json').read_text()))
        self.assertIn('interim stay and duration', template['fields'])
        self.assertNotIn('{{', render(slug, example_values(slug)))

    def test_site_and_pdf(self):
        subprocess.run([sys.executable, 'scripts/build_site.py'], check=True)
        slug = 'consent-execution-interim-motion'
        page = Path('_site/guides', slug + '.html').read_text()
        worked = page[page.index('id="worked-example"'):]
        self.assertLess(worked.index('NOTICE OF MOTION'), worked.index('AFFIDAVIT IN SUPPORT'))
        self.assertIn('UGX 480,000,000', worked)
        self.assertTrue(Path('_site/pdf', slug + '.pdf').exists())
