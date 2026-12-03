import json
import subprocess
import sys
import unittest
from pathlib import Path
from civil_pleadings.amend_plaint_application import EXAMPLE
from civil_pleadings.examples import example_values
from civil_pleadings.templates import get_template, render


class AmendPlaintTests(unittest.TestCase):
    def test_application_and_affidavit(self):
        text = '\n'.join(part for _, part in EXAMPLE)
        for phrase in ('CHAMBER SUMMONS', 'Order 6 rules 19 and 30', 'leave', 'general damages', 'suspended salary arrears', 'academic transcript', 'advised by my lawyers', 'will not prejudice', 'proposed amended plaint', 'Annexure A', 'COMMISSIONER FOR OATHS', 'SUMMARY OF EVIDENCE'):
            self.assertIn(phrase, text)
        for name in ('ADAKU', 'MAKERERE', 'KAMULEGEYA'):
            self.assertNotIn(name, text.upper())
        self.assertLess(text.index('CHAMBER SUMMONS'), text.index('AFFIDAVIT IN SUPPORT'))
        self.assertLess(text.index('AFFIDAVIT IN SUPPORT'), text.index('SUMMARY OF EVIDENCE'))
        slug = 'amend-plaint-chamber-summons'
        template = get_template(slug)
        self.assertEqual(template, json.loads(Path('docs/templates', slug + '.json').read_text()))
        self.assertNotIn('{{', render(slug, example_values(slug)))
        self.assertIn('proposed amended plaint annexure', template['fields'])

    def test_site_and_pdf(self):
        subprocess.run([sys.executable, 'scripts/build_site.py'], check=True)
        slug = 'amend-plaint-chamber-summons'
        page = Path('_site/guides', slug + '.html').read_text()
        self.assertIn('<h1>Chamber summons: leave to amend a plaint</h1>', page)
        worked = page[page.index('id="worked-example"'):]
        self.assertLess(worked.index('CHAMBER SUMMONS'), worked.index('AFFIDAVIT IN SUPPORT'))
        self.assertLess(worked.index('AFFIDAVIT IN SUPPORT'), worked.index('SUMMARY OF EVIDENCE'))
        self.assertIn('Annexure A', worked)
        self.assertTrue(Path('_site/pdf', slug + '.pdf').exists())
