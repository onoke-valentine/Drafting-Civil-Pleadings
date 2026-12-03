import json
import subprocess
import sys
import unittest
from pathlib import Path
from civil_pleadings.examples import example_values
from civil_pleadings.garnishee_application import EXAMPLE
from civil_pleadings.templates import get_template, render


class GarnisheeApplicationTests(unittest.TestCase):
    def test_details_template_and_anonymity(self):
        text = '\n'.join(part for _, part in EXAMPLE)
        for phrase in ('CHAMBER SUMMONS (EX PARTE)', 'Order 23 rules 1(1) and 10', '21 August 2020', 'UGX 10,393,400', 'order nisi', 'certificate of taxation', 'Annexure A', 'information I have received from my counsel', 'COMMISSIONER FOR OATHS'):
            self.assertIn(phrase, text)
        for identifying in ('9030012750330', 'STANBIC', 'YOSHINO', 'MAYIMBA'):
            self.assertNotIn(identifying, text.upper())
        self.assertLess(text.index('CHAMBER SUMMONS'), text.index('AFFIDAVIT IN SUPPORT'))
        slug = 'garnishee-chamber-summons'
        template = get_template(slug)
        self.assertEqual(template, json.loads(Path('docs/templates', slug + '.json').read_text()))
        self.assertNotIn('{{', render(slug, example_values(slug)))
        self.assertIn('amount unsatisfied and source of information', template['fields'])

    def test_site_and_pdf(self):
        subprocess.run([sys.executable, 'scripts/build_site.py'], check=True)
        slug = 'garnishee-chamber-summons'
        page = Path('_site/guides', slug + '.html').read_text()
        self.assertIn('<h1>Chamber summons: garnishee order nisi</h1>', page)
        worked = page[page.index('id="worked-example"'):]
        self.assertLess(worked.index('CHAMBER SUMMONS'), worked.index('AFFIDAVIT IN SUPPORT'))
        self.assertIn('UGX 10,393,400', worked)
        self.assertTrue(Path('_site/pdf', slug + '.pdf').exists())
