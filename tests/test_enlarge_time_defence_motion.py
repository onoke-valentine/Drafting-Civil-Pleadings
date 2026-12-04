import json
import subprocess
import sys
import unittest
from pathlib import Path
from civil_pleadings.enlarge_time_defence_motion import EXAMPLE
from civil_pleadings.examples import example_values
from civil_pleadings.templates import get_template, render


class EnlargeTimeDefenceMotionTests(unittest.TestCase):
    def test_motion_affidavit_and_template(self):
        text = '\n'.join(part for _, part in EXAMPLE)
        for phrase in ('NOTICE OF MOTION', 'AFFIDAVIT IN SUPPORT OF APPLICATION', 'CIVIL SUIT NO. [NUMBER] OF 2026', 'section 98 of the Civil Procedure Act', 'Order 51 rule 6', 'summons for directions', 'Written Statement of Defence', 'Annexure C', 'SWORN', 'COMMISSIONER FOR OATHS'):
            self.assertIn(phrase, text)
        self.assertLess(text.index('NOTICE OF MOTION'), text.index('AFFIDAVIT IN SUPPORT'))
        for name in ('DIANA', 'MALIZA', 'KAWUKI', 'NEW VISION', 'SOZI', 'TUFNELL', 'KAMWOKYA', 'MAGEZI', 'DETERGENTS', '107'):
            self.assertNotIn(name, text.upper())
        slug = 'enlarge-time-defence-motion'
        template = get_template(slug)
        self.assertEqual(template, json.loads(Path('docs/templates', slug + '.json').read_text()))
        self.assertIn('Notice of motion', template['title'])
        self.assertNotIn('{{', render(slug, example_values(slug)))

    def test_site_and_pdf(self):
        subprocess.run([sys.executable, 'scripts/build_site.py'], check=True)
        slug = 'enlarge-time-defence-motion'
        page = Path('_site/guides', slug + '.html').read_text()
        worked = page[page.index('id="worked-example"'):]
        self.assertLess(worked.index('NOTICE OF MOTION'), worked.index('AFFIDAVIT IN SUPPORT'))
        self.assertIn('CIVIL SUIT NO. [NUMBER] OF 2026', worked)
        self.assertTrue(Path('_site/pdf', slug + '.pdf').exists())


if __name__ == '__main__':
    unittest.main()
