import json
import subprocess
import sys
import unittest
from pathlib import Path
from civil_pleadings.default_execution_stay import EXAMPLE
from civil_pleadings.examples import example_values
from civil_pleadings.templates import get_template, render


class DefaultExecutionStayTests(unittest.TestCase):
    def test_motion_affirmation_and_template(self):
        text = '\n'.join(part for _, part in EXAMPLE)
        for phrase in ('NOTICE OF MOTION', 'AFFIDAVIT IN SUPPORT OF NOTICE OF MOTION', '28 February 2022', '15 March 2022', 'UGX 3,000,000', 'date to be verified', 'non-service', 'AFFIRMED', 'COMMISSIONER FOR OATHS'):
            self.assertIn(phrase, text)
        self.assertLess(text.index('NOTICE OF MOTION'), text.index('AFFIDAVIT IN SUPPORT'))
        for name in ('BUSABAALA', 'SERUKEERA', 'SSENDAGO', 'SSEWAYA'):
            self.assertNotIn(name, text.upper())
        slug = 'default-judgment-execution-stay'
        template = get_template(slug)
        self.assertEqual(template, json.loads(Path('docs/templates', slug + '.json').read_text()))
        self.assertIn('payment and disputed balance', template['fields'])
        self.assertNotIn('{{', render(slug, example_values(slug)))

    def test_site_and_pdf(self):
        subprocess.run([sys.executable, 'scripts/build_site.py'], check=True)
        slug = 'default-judgment-execution-stay'
        page = Path('_site/guides', slug + '.html').read_text()
        worked = page[page.index('id="worked-example"'):]
        self.assertLess(worked.index('NOTICE OF MOTION'), worked.index('AFFIDAVIT IN SUPPORT'))
        self.assertIn('UGX 3,000,000', worked)
        self.assertTrue(Path('_site/pdf', slug + '.pdf').exists())
