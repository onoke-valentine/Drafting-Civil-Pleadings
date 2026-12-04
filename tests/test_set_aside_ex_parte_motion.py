import json
import subprocess
import sys
import unittest
from pathlib import Path
from civil_pleadings.set_aside_ex_parte_motion import EXAMPLE
from civil_pleadings.examples import example_values
from civil_pleadings.templates import get_template, render


class SetAsideExParteMotionTests(unittest.TestCase):
    def test_motion_affidavit_and_template(self):
        text = '\n'.join(part for _, part in EXAMPLE)
        for phrase in ('NOTICE OF MOTION', 'AFFIDAVIT IN SUPPORT', 'Civil Suit No. 77 of 2023', 'Order 9 rule 27', '3rd day of September 2026', 'ECCMIS', '29th to 30th September 2026', '1st day of October 2026', 'Annexure A', 'Annexure D', 'SWORN', 'COMMISSIONER FOR OATHS'):
            self.assertIn(phrase, text)
        self.assertLess(text.index('NOTICE OF MOTION'), text.index('AFFIDAVIT IN SUPPORT'))
        for name in ('DIAMOND', 'TIAN TANG', 'OPIO', 'TULYAZALWA', 'ARCADIA', 'BYAMUKAMA', 'KWOBA', 'MWONDHA', 'MUKONO'):
            self.assertNotIn(name, text.upper())
        slug = 'set-aside-ex-parte-motion'
        template = get_template(slug)
        self.assertEqual(template, json.loads(Path('docs/templates', slug + '.json').read_text()))
        self.assertIn('ex parte', template['title'])
        self.assertNotIn('{{', render(slug, example_values(slug)))

    def test_site_and_pdf(self):
        subprocess.run([sys.executable, 'scripts/build_site.py'], check=True)
        slug = 'set-aside-ex-parte-motion'
        page = Path('_site/guides', slug + '.html').read_text()
        worked = page[page.index('id="worked-example"'):]
        self.assertLess(worked.index('NOTICE OF MOTION'), worked.index('AFFIDAVIT IN SUPPORT'))
        self.assertIn('Civil Suit No. 77 of 2023', worked)
        self.assertTrue(Path('_site/pdf', slug + '.pdf').exists())
