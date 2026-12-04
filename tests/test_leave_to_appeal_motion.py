import json
import subprocess
import sys
import unittest
from pathlib import Path
from civil_pleadings.leave_to_appeal_motion import EXAMPLE
from civil_pleadings.examples import example_values
from civil_pleadings.templates import get_template, render


class LeaveToAppealMotionTests(unittest.TestCase):
    def test_motion_affidavit_and_template(self):
        text = '\n'.join(part for _, part in EXAMPLE)
        for phrase in ('NOTICE OF MOTION', 'AFFIDAVIT IN SUPPORT OF NOTICE OF MOTION', '28 February 2022', 'Administration Cause No. 608 of 2007', 'Civil Suit No. 1010 of 1996', 'Crown Agents', 'amount to be verified', 'year to be verified', 'COMMISSIONER FOR OATHS', 'SWORN'):
            self.assertIn(phrase, text)
        self.assertLess(text.index('NOTICE OF MOTION'), text.index('AFFIDAVIT IN SUPPORT'))
        for name in ('KIWANUKA', 'MUYIRA', 'HOSEA', 'SEMWOGGERE', 'SHONUBI', 'MUSOKE', 'NAMBAYO', 'NAKISONGE'):
            self.assertNotIn(name, text.upper())
        slug = 'leave-to-appeal-ruling-motion'
        template = get_template(slug)
        self.assertEqual(template, json.loads(Path('docs/templates', slug + '.json').read_text()))
        self.assertIn('dissatisfaction and proposed grounds', template['fields'])
        self.assertNotIn('{{', render(slug, example_values(slug)))

    def test_site_and_pdf(self):
        subprocess.run([sys.executable, 'scripts/build_site.py'], check=True)
        slug = 'leave-to-appeal-ruling-motion'
        page = Path('_site/guides', slug + '.html').read_text()
        worked = page[page.index('id="worked-example"'):]
        self.assertLess(worked.index('NOTICE OF MOTION'), worked.index('AFFIDAVIT IN SUPPORT'))
        self.assertIn('Administration Cause No. 608 of 2007', worked)
        self.assertTrue(Path('_site/pdf', slug + '.pdf').exists())
