import json
import subprocess
import sys
import unittest
from pathlib import Path
from civil_pleadings.reinstatement_motion import EXAMPLE
from civil_pleadings.examples import example_values
from civil_pleadings.templates import get_template, render


class ReinstatementMotionTests(unittest.TestCase):
    def test_motion_affidavit_summary_and_template(self):
        text = '\n'.join(part for _, part in EXAMPLE)
        for phrase in ('NOTICE OF MOTION', 'AFFIDAVIT IN SUPPORT', 'SUMMARY OF EVIDENCE', 'Civil Suit No. 136 of 2020', '26 February 2026', 'UGX 62,616,500', 'Annexure A', 'SWORN', 'COMMISSIONER FOR OATHS'):
            self.assertIn(phrase, text)
        self.assertLess(text.index('NOTICE OF MOTION'), text.index('AFFIDAVIT IN SUPPORT'))
        self.assertLess(text.index('AFFIDAVIT IN SUPPORT'), text.index('SUMMARY OF EVIDENCE'))
        for name in ('CHIMS', 'BAALE', 'KITAYIMBWA', 'MBEIZA', 'NAMUBIRU', 'NAMULI', 'SOZI', 'NAIGAGA', 'BENSON', 'DEKLERK', 'NAMANYA'):
            self.assertNotIn(name, text.upper())
        slug = 'reinstatement-dismissed-suit-motion'
        template = get_template(slug)
        self.assertEqual(template, json.loads(Path('docs/templates', slug + '.json').read_text()))
        self.assertIn('sufficient cause', template['fields'])
        self.assertNotIn('{{', render(slug, example_values(slug)))

    def test_site_and_pdf(self):
        subprocess.run([sys.executable, 'scripts/build_site.py'], check=True)
        slug = 'reinstatement-dismissed-suit-motion'
        page = Path('_site/guides', slug + '.html').read_text()
        worked = page[page.index('id="worked-example"'):]
        self.assertLess(worked.index('NOTICE OF MOTION'), worked.index('AFFIDAVIT IN SUPPORT'))
        self.assertIn('UGX 62,616,500', worked)
        self.assertTrue(Path('_site/pdf', slug + '.pdf').exists())
