import json
import subprocess
import sys
import unittest
from pathlib import Path
from civil_pleadings.examples import example_values
from civil_pleadings.interdiction_injunction import EXAMPLE
from civil_pleadings.templates import get_template, render


class InterdictionInjunctionTests(unittest.TestCase):
    def test_summons_and_affidavit(self):
        text = '\n'.join(part for _, part in EXAMPLE)
        for phrase in ('CHAMBER SUMMONS', 'Order 41 rule 2', 'temporary injunction', 'pending disposal of the main cause', 'AFFIDAVIT IN SUPPORT OF CHAMBER SUMMONS', 'Annexure A', 'Annexure B', 'fair hearing', 'my lawyers have advised me', 'irreparable damage', 'more inconvenienced', 'COMMISSIONER FOR OATHS'):
            self.assertIn(phrase, text)
        for identifying in ('NYEKO', 'ATWINE', 'BYANYIMA'):
            self.assertNotIn(identifying, text.upper())
        self.assertLess(text.index('CHAMBER SUMMONS'), text.index('AFFIDAVIT IN SUPPORT'))
        slug = 'interdiction-injunction-summons'
        template = get_template(slug)
        self.assertEqual(template, json.loads(Path('docs/templates', slug + '.json').read_text()))
        self.assertNotIn('{{', render(slug, example_values(slug)))
        self.assertIn('interdiction letter annexure', template['fields'])

    def test_site_and_pdf(self):
        subprocess.run([sys.executable, 'scripts/build_site.py'], check=True)
        slug = 'interdiction-injunction-summons'
        page = Path('_site/guides', slug + '.html').read_text()
        self.assertIn('<h1>Chamber summons: temporary injunction against interdiction</h1>', page)
        worked = page[page.index('id="worked-example"'):]
        self.assertLess(worked.index('CHAMBER SUMMONS'), worked.index('AFFIDAVIT IN SUPPORT'))
        self.assertIn('Annexure B', worked)
        self.assertTrue(Path('_site/pdf', slug + '.pdf').exists())
