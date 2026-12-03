import json
import subprocess
import sys
import unittest
from pathlib import Path
from civil_pleadings.execution_service_summons import EXAMPLE
from civil_pleadings.examples import example_values
from civil_pleadings.templates import get_template, render


class ExecutionServiceSummonsTests(unittest.TestCase):
    def test_summons_affidavit_and_template(self):
        text = '\n'.join(part for _, part in EXAMPLE)
        for phrase in ('CHAMBER SUMMONS (EX PARTE)', 'AFFIDAVIT IN SUPPORT OF THE APPLICATION', 'SUMMARY OF EVIDENCE', '18 March 2022', '19 March 2022', 'September 2018', 'neighbours', 'telephone numbers', 'Annexure A', 'COMMISSIONER FOR OATHS', 'time for service'):
            self.assertIn(phrase.lower(), text.lower())
        self.assertLess(text.index('CHAMBER SUMMONS'), text.index('AFFIDAVIT IN SUPPORT'))
        self.assertLess(text.index('AFFIDAVIT IN SUPPORT'), text.index('SUMMARY OF EVIDENCE'))
        for name in ('KAKIBONA', 'KALINZI', 'BABIRYE', 'ARINAITWE', 'NUWAMANYA'):
            self.assertNotIn(name, text.upper())
        slug = 'execution-substituted-service-summons'
        template = get_template(slug)
        self.assertEqual(template, json.loads(Path('docs/templates', slug + '.json').read_text()))
        self.assertIn('inquiries and disclosed sources', template['fields'])
        self.assertNotIn('{{', render(slug, example_values(slug)))

    def test_site_and_pdf(self):
        subprocess.run([sys.executable, 'scripts/build_site.py'], check=True)
        slug = 'execution-substituted-service-summons'
        page = Path('_site/guides', slug + '.html').read_text()
        worked = page[page.index('id="worked-example"'):]
        self.assertLess(worked.index('CHAMBER SUMMONS'), worked.index('AFFIDAVIT IN SUPPORT'))
        self.assertLess(worked.index('AFFIDAVIT IN SUPPORT'), worked.index('SUMMARY OF EVIDENCE'))
        self.assertIn('19 March 2022', worked)
        self.assertTrue(Path('_site/pdf', slug + '.pdf').exists())
