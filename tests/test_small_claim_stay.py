import json
import subprocess
import sys
import unittest
from pathlib import Path

from civil_pleadings.examples import example_values
from civil_pleadings.small_claim_stay import EXAMPLE
from civil_pleadings.templates import get_template, render


class SmallClaimStayTests(unittest.TestCase):
    def test_motion_affidavit_and_template(self):
        text = '\n'.join(part for _, part in EXAMPLE)
        for phrase in ('NOTICE OF MOTION', 'AFFIDAVIT IN SUPPORT OF MOTION', 'SUMMARY OF EVIDENCE', 'UGX 3,450,000', 'without jurisdiction', 'notice to show cause', 'Annexure A', 'Annexure B', 'date to be verified', 'COMMISSIONER FOR OATHS'):
            self.assertIn(phrase, text)
        self.assertLess(text.index('NOTICE OF MOTION'), text.index('AFFIDAVIT IN SUPPORT OF MOTION'))
        self.assertLess(text.index('AFFIDAVIT IN SUPPORT OF MOTION'), text.index('SUMMARY OF EVIDENCE'))
        for name in ('MULANGIRA', 'NABUKWASI', 'RWABWOGO'):
            self.assertNotIn(name, text.upper())
        self.assertNotIn('500 of 2014', text)
        slug = 'small-claim-stay-motion'
        template = get_template(slug)
        self.assertEqual(template, json.loads(Path('docs/templates', slug + '.json').read_text()))
        self.assertNotIn('{{', render(slug, example_values(slug)))
        self.assertIn('prejudice and security', template['fields'])

    def test_site_and_pdf(self):
        subprocess.run([sys.executable, 'scripts/build_site.py'], check=True)
        slug = 'small-claim-stay-motion'
        page = Path('_site/guides', slug + '.html').read_text()
        worked = page[page.index('id="worked-example"'):]
        self.assertLess(worked.index('NOTICE OF MOTION'), worked.index('AFFIDAVIT IN SUPPORT OF MOTION'))
        self.assertLess(worked.index('AFFIDAVIT IN SUPPORT OF MOTION'), worked.index('SUMMARY OF EVIDENCE'))
        self.assertIn('UGX 3,450,000', worked)
        self.assertTrue(Path('_site/pdf', slug + '.pdf').exists())
