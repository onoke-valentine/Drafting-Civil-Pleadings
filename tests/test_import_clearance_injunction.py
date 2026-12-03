import json
import subprocess
import sys
import unittest
from pathlib import Path
from civil_pleadings.examples import example_values
from civil_pleadings.import_clearance_injunction import EXAMPLE
from civil_pleadings.templates import get_template, render


class ImportClearanceTests(unittest.TestCase):
    def test_application_and_affidavit(self):
        text = '\n'.join(part for _, part in EXAMPLE)
        for phrase in ('CHAMBER SUMMONS', '11 March 2022', '30 June 2022', 'Tanzania', 'VAT of 18%', 'temporary injunction', 'AFFIDAVIT IN SUPPORT OF CHAMBER SUMMONS', 'Managing Director', 'irreparable loss', 'COMMISSIONER FOR OATHS', '[Documents to be identified]'):
            self.assertIn(phrase, text)
        for name in ('MEISER', 'LOONJA', 'MUSHAGARA'):
            self.assertNotIn(name, text.upper())
        self.assertLess(text.index('CHAMBER SUMMONS'), text.index('AFFIDAVIT IN SUPPORT'))
        self.assertLess(text.index('AFFIDAVIT IN SUPPORT'), text.index('SUMMARY OF EVIDENCE'))
        slug = 'import-clearance-injunction'
        template = get_template(slug)
        self.assertEqual(template, json.loads(Path('docs/templates', slug + '.json').read_text()))
        self.assertNotIn('{{', render(slug, example_values(slug)))
        self.assertIn('permit expiry and effect', template['fields'])

    def test_site_and_pdf(self):
        subprocess.run([sys.executable, 'scripts/build_site.py'], check=True)
        slug = 'import-clearance-injunction'
        page = Path('_site/guides', slug + '.html').read_text()
        self.assertIn('<h1>Chamber summons: import clearance injunction</h1>', page)
        worked = page[page.index('id="worked-example"'):]
        self.assertLess(worked.index('CHAMBER SUMMONS'), worked.index('AFFIDAVIT IN SUPPORT'))
        self.assertLess(worked.index('AFFIDAVIT IN SUPPORT'), worked.index('SUMMARY OF EVIDENCE'))
        self.assertIn('30 June 2022', worked)
        self.assertTrue(Path('_site/pdf', slug + '.pdf').exists())
