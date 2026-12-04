import json
import subprocess
import sys
import unittest
from pathlib import Path
from civil_pleadings.appeal_strike_out_motion import EXAMPLE
from civil_pleadings.examples import example_values
from civil_pleadings.templates import get_template, render


class AppealStrikeOutMotionTests(unittest.TestCase):
    def test_motion_affidavit_template(self):
        text = '\n'.join(part for _, part in EXAMPLE)
        for phrase in ('NOTICE OF MOTION', 'AFFIDAVIT IN SUPPORT OF THE APPLICATION TO STRIKE OUT THE NOTICE OF APPEAL', 'IN THE COURT OF APPEAL OF UGANDA', 'Rules 82, 84(a)', 'ECCMIS', 'SWORN', 'COMMISSIONER FOR OATHS'):
            self.assertIn(phrase, text)
        self.assertLess(text.index('NOTICE OF MOTION'), text.index('AFFIDAVIT IN SUPPORT'))
        for name in ('MAGANDA', 'BYAKUNO', 'SABIITI', 'TUYIRINGIRE', 'IGANGA', '0695', '331751', 'BATEMA', 'SUILD'):
            self.assertNotIn(name.upper(), text.upper())
        slug = 'appeal-strike-out-motion'
        template = get_template(slug)
        self.assertEqual(template, json.loads(Path('docs/templates', slug + '.json').read_text()))
        self.assertIn('strike out', template['title'].lower())
        self.assertNotIn('{{', render(slug, example_values(slug)))

    def test_site_and_pdf(self):
        subprocess.run([sys.executable, 'scripts/build_site.py'], check=True)
        slug = 'appeal-strike-out-motion'
        page = Path('_site/guides', slug + '.html').read_text()
        worked = page[page.index('id="worked-example"'):]
        self.assertLess(worked.index('NOTICE OF MOTION'), worked.index('AFFIDAVIT IN SUPPORT'))
        self.assertTrue(Path('_site/pdf', slug + '.pdf').exists())


if __name__ == '__main__':
    unittest.main()
