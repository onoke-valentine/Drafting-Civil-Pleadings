import json
import subprocess
import sys
import unittest
from pathlib import Path
from civil_pleadings.amend_motion_application import EXAMPLE
from civil_pleadings.examples import example_values
from civil_pleadings.templates import get_template, render


class AmendMotionApplicationTests(unittest.TestCase):
    def test_application_affidavit_and_template(self):
        text = '\n'.join(part for _, part in EXAMPLE)
        for phrase in ('CHAMBER SUMMONS', 'AFFIDAVIT IN SUPPORT OF APPLICATION', 'SUMMARY OF EVIDENCE', 'UGX 18,650,000', 'default judgment', 'ruling has not been delivered', 'Annexures A and B', 'COMMISSIONER FOR OATHS'):
            self.assertIn(phrase, text)
        self.assertLess(text.index('CHAMBER SUMMONS'), text.index('AFFIDAVIT IN SUPPORT OF APPLICATION'))
        self.assertLess(text.index('AFFIDAVIT IN SUPPORT OF APPLICATION'), text.index('SUMMARY OF EVIDENCE'))
        for name in ('KAYONDE', 'KAYONDO', 'KASOZI', 'MUNGI', 'DMK'):
            self.assertNotIn(name, text.upper())
        slug = 'amend-motion-chamber-summons'
        template = get_template(slug)
        self.assertEqual(template, json.loads(Path('docs/templates', slug + '.json').read_text()))
        self.assertIn('fresh or supplementary affidavit', template['safety'])
        self.assertNotIn('{{', render(slug, example_values(slug)))

    def test_site_and_pdf(self):
        subprocess.run([sys.executable, 'scripts/build_site.py'], check=True)
        slug = 'amend-motion-chamber-summons'
        page = Path('_site/guides', slug + '.html').read_text()
        worked = page[page.index('id="worked-example"'):]
        self.assertLess(worked.index('CHAMBER SUMMONS'), worked.index('AFFIDAVIT IN SUPPORT OF APPLICATION'))
        self.assertLess(worked.index('AFFIDAVIT IN SUPPORT OF APPLICATION'), worked.index('SUMMARY OF EVIDENCE'))
        self.assertIn('UGX 18,650,000', worked)
        self.assertTrue(Path('_site/pdf', slug + '.pdf').exists())
