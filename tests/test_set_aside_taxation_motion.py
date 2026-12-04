import json
import subprocess
import sys
import unittest
from pathlib import Path
from civil_pleadings.set_aside_taxation_motion import EXAMPLE
from civil_pleadings.examples import example_values
from civil_pleadings.templates import get_template, render


class SetAsideTaxationMotionTests(unittest.TestCase):
    def test_motion_affidavit_and_template(self):
        text = '\n'.join(part for _, part in EXAMPLE)
        for phrase in ('AMENDED NOTICE OF MOTION', 'AFFIDAVIT IN SUPPORT OF AMENDED NOTICE OF MOTION', 'Taxation Application No. 97 of 2025', 'Miscellaneous Cause No. 15 of 2025', '28th August 2025', 'malaria', '29th August 2025', 'Taxation Appeal No. 11 of 2025', 'Order 9 rule 23(1)', 'Annexure A', 'Annexure D', 'SWORN', 'COMMISSIONER FOR OATHS'):
            self.assertIn(phrase, text)
        self.assertLess(text.index('AMENDED NOTICE OF MOTION'), text.index('AFFIDAVIT IN SUPPORT'))
        for name in ('BYAMUGISHA', 'ALBERT', 'J. B.', 'INSURANCE REGULATORY', 'INSURANCE', 'EADB', 'NILE AVENUE', 'AMPEIRE', 'KINOBE', 'NAKADAMA'):
            self.assertNotIn(name, text.upper())
        slug = 'set-aside-taxation-dismissal-motion'
        template = get_template(slug)
        self.assertEqual(template, json.loads(Path('docs/templates', slug + '.json').read_text()))
        self.assertIn('sufficient cause', template['fields'])
        self.assertNotIn('{{', render(slug, example_values(slug)))

    def test_site_and_pdf(self):
        subprocess.run([sys.executable, 'scripts/build_site.py'], check=True)
        slug = 'set-aside-taxation-dismissal-motion'
        page = Path('_site/guides', slug + '.html').read_text()
        worked = page[page.index('id="worked-example"'):]
        self.assertLess(worked.index('AMENDED NOTICE OF MOTION'), worked.index('AFFIDAVIT IN SUPPORT'))
        self.assertIn('Taxation Application No. 97 of 2025', worked)
        self.assertTrue(Path('_site/pdf', slug + '.pdf').exists())
