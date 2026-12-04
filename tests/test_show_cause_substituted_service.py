import json
import subprocess
import sys
import unittest
from pathlib import Path
from civil_pleadings.show_cause_substituted_service import EXAMPLE
from civil_pleadings.examples import example_values
from civil_pleadings.templates import get_template, render


class ShowCauseSubstitutedServiceTests(unittest.TestCase):
    def test_motion_affidavit_and_template(self):
        text = '\n'.join(part for _, part in EXAMPLE)
        for phrase in ('NOTICE OF MOTION', 'AFFIDAVIT IN SUPPORT OF NOTICE OF MOTION', 'Miscellaneous Application No. 420 of 2019', 'Notice to Show Cause', 'court notice board', 'New Vision', 'Daily Monitor', 'Annexure A', 'Annexure B', 'SWORN', 'COMMISSIONER FOR OATHS', 'dates to be verified'):
            self.assertIn(phrase, text)
        self.assertLess(text.index('NOTICE OF MOTION'), text.index('AFFIDAVIT IN SUPPORT'))
        for name in ('SUSAN', 'KAKIBONA', 'KALINZI', 'BABIRYE', 'ARINAITWE', 'YONASAN', 'PEARL', 'SEKAANA'):
            self.assertNotIn(name, text.upper())
        slug = 'show-cause-substituted-service-motion'
        template = get_template(slug)
        self.assertEqual(template, json.loads(Path('docs/templates', slug + '.json').read_text()))
        self.assertIn('service attempts', template['fields'])
        self.assertNotIn('{{', render(slug, example_values(slug)))

    def test_site_and_pdf(self):
        subprocess.run([sys.executable, 'scripts/build_site.py'], check=True)
        slug = 'show-cause-substituted-service-motion'
        page = Path('_site/guides', slug + '.html').read_text()
        worked = page[page.index('id="worked-example"'):]
        self.assertLess(worked.index('NOTICE OF MOTION'), worked.index('AFFIDAVIT IN SUPPORT'))
        self.assertIn('Miscellaneous Application No. 420 of 2019', worked)
        self.assertTrue(Path('_site/pdf', slug + '.pdf').exists())
