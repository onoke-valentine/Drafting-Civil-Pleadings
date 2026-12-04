import json
import subprocess
import sys
import unittest
from pathlib import Path
from civil_pleadings.shareholder_derivative_injunction import EXAMPLE
from civil_pleadings.examples import example_values
from civil_pleadings.templates import get_template, render


class ShareholderDerivativeInjunctionTests(unittest.TestCase):
    def test_summons_affidavit_and_template(self):
        text = '\n'.join(part for _, part in EXAMPLE)
        for phrase in ('CHAMBER SUMMONS', 'AFFIDAVIT IN SUPPORT OF THE CHAMBER SUMMONS', 'derivative suit', 'operations account', '40%', 'UGX 1,101,346,290', 'UGX 300,000,000', 'Miscellaneous Cause No. 302 of 2026', '28th day of April 2025', 'Annexure A', 'Annexure E', 'SWORN', 'COMMISSIONER FOR OATHS'):
            self.assertIn(phrase, text)
        self.assertLess(text.index('CHAMBER SUMMONS'), text.index('AFFIDAVIT IN SUPPORT'))
        for name in ('LUMINOUS', 'QUINTESSENTIAL', 'SSEMPEREZA', 'CLABANE', 'HABIB', 'SEWAVA', 'NAMAKAJO', 'CRANE', 'EQUITY', '1036202349942'):
            self.assertNotIn(name, text.upper())
        slug = 'shareholder-derivative-injunction-summons'
        template = get_template(slug)
        self.assertEqual(template, json.loads(Path('docs/templates', slug + '.json').read_text()))
        self.assertIn('unauthorised withdrawals', template['fields'])
        self.assertNotIn('{{', render(slug, example_values(slug)))

    def test_site_and_pdf(self):
        subprocess.run([sys.executable, 'scripts/build_site.py'], check=True)
        slug = 'shareholder-derivative-injunction-summons'
        page = Path('_site/guides', slug + '.html').read_text()
        worked = page[page.index('id="worked-example"'):]
        self.assertLess(worked.index('CHAMBER SUMMONS'), worked.index('AFFIDAVIT IN SUPPORT'))
        self.assertIn('Miscellaneous Cause No. 302 of 2026', worked)
        self.assertTrue(Path('_site/pdf', slug + '.pdf').exists())
