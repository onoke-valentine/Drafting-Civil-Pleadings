import json
import subprocess
import sys
import unittest
from pathlib import Path
from civil_pleadings.security_costs_appeal_motion import EXAMPLE
from civil_pleadings.examples import example_values
from civil_pleadings.templates import get_template, render


class SecurityCostsAppealMotionTests(unittest.TestCase):
    def test_motion_affidavit_and_template(self):
        text = '\n'.join(part for _, part in EXAMPLE)
        for phrase in ('NOTICE OF MOTION', 'AFFIDAVIT IN SUPPORT OF APPLICATION', 'CIVIL APPEAL NO. [NUMBER] OF 2024', 'IN THE COURT OF APPEAL OF UGANDA', 'Rules 2(2)', 'S.I. 13-10', 'further security', 'UGX 9,000,000', 'SWORN', 'COMMISSIONER FOR OATHS'):
            self.assertIn(phrase, text)
        self.assertLess(text.index('NOTICE OF MOTION'), text.index('AFFIDAVIT IN SUPPORT'))
        for name in ('NANTUMBWE', 'SERUNKUUMA', 'BULUNO', 'PAULINE', 'MITAWANA', 'SIMON', 'MUBENDE', 'KASUMBA', 'KUGONZA', '1235', '7112', '1128'):
            self.assertNotIn(name, text.upper())
        slug = 'security-costs-appeal-motion'
        template = get_template(slug)
        self.assertEqual(template, json.loads(Path('docs/templates', slug + '.json').read_text()))
        self.assertIn('Notice of motion', template['title'])
        self.assertNotIn('{{', render(slug, example_values(slug)))

    def test_site_and_pdf(self):
        subprocess.run([sys.executable, 'scripts/build_site.py'], check=True)
        slug = 'security-costs-appeal-motion'
        page = Path('_site/guides', slug + '.html').read_text()
        worked = page[page.index('id="worked-example"'):]
        self.assertLess(worked.index('NOTICE OF MOTION'), worked.index('AFFIDAVIT IN SUPPORT'))
        self.assertIn('CIVIL APPEAL NO. [NUMBER] OF 2024', worked)
        self.assertTrue(Path('_site/pdf', slug + '.pdf').exists())


if __name__ == '__main__':
    unittest.main()
