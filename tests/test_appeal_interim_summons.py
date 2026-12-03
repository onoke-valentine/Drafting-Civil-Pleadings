import json
import subprocess
import sys
import unittest
from pathlib import Path
from civil_pleadings.appeal_interim_summons import EXAMPLE
from civil_pleadings.examples import example_values
from civil_pleadings.templates import get_template, render


class AppealInterimSummonsTests(unittest.TestCase):
    def test_summons_affidavit_and_template(self):
        text = '\n'.join(part for _, part in EXAMPLE)
        for phrase in ('CHAMBER SUMMONS (EX PARTE)', 'AFFIDAVIT IN SUPPORT OF CHAMBER SUMMONS', 'SUMMARY OF EVIDENCE', '11 April 2022', '20 April 2022', '22 April 2022', '27 April 2022', 'UGX 127,280,000', 'Annexures AA and AB', 'Annexures AC and AD', 'security', 'COMMISSIONER FOR OATHS'):
            self.assertIn(phrase, text)
        self.assertLess(text.index('CHAMBER SUMMONS (EX PARTE)'), text.index('AFFIDAVIT IN SUPPORT'))
        self.assertLess(text.index('AFFIDAVIT IN SUPPORT'), text.index('SUMMARY OF EVIDENCE'))
        for name in ('STIRLING', 'BESIGWA', 'RAHMAN', 'MUTAAWE'):
            self.assertNotIn(name, text.upper())
        slug = 'appeal-interim-stay-summons'
        template = get_template(slug)
        self.assertEqual(template, json.loads(Path('docs/templates', slug + '.json').read_text()))
        self.assertIn('timing and security', template['fields'])
        self.assertNotIn('{{', render(slug, example_values(slug)))

    def test_site_and_pdf(self):
        subprocess.run([sys.executable, 'scripts/build_site.py'], check=True)
        slug = 'appeal-interim-stay-summons'
        page = Path('_site/guides', slug + '.html').read_text()
        worked = page[page.index('id="worked-example"'):]
        self.assertLess(worked.index('CHAMBER SUMMONS (EX PARTE)'), worked.index('AFFIDAVIT IN SUPPORT'))
        self.assertLess(worked.index('AFFIDAVIT IN SUPPORT'), worked.index('SUMMARY OF EVIDENCE'))
        self.assertIn('UGX 127,280,000', worked)
        self.assertTrue(Path('_site/pdf', slug + '.pdf').exists())
