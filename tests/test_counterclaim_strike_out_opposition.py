import json
import subprocess
import sys
import unittest
from pathlib import Path
from civil_pleadings.counterclaim_strike_out_opposition import EXAMPLE
from civil_pleadings.examples import example_values
from civil_pleadings.templates import get_template, render


class CounterclaimStrikeOutOppositionTests(unittest.TestCase):
    def test_counterclaim_strike_out_opposition_template(self):
        text = '\n'.join(part for _, part in EXAMPLE)
        for phrase in ('WRITTEN SUBMISSIONS IN OPPOSITION', 'Order 8 rule', 'Nampera Trading', 'counter-defendants', 'Article 126'):
            self.assertIn(phrase, text)
        for phrase in ('Order 8 rule 8', 'Order 8 rule 9', 'Order 8 rule 10', 'counterclaim', 'costs'):
            self.assertIn(phrase, text)
        self.assertLess(text.index('WRITTEN SUBMISSIONS IN OPPOSITION'), text.index('PRAYERS'))
        for name in ('KAGONA', 'SEMAMBO', 'MASABA', 'LEADMAN', 'ENTEBBE'):
            self.assertNotIn(name, text)
        slug = 'counterclaim-strike-out-opposition'
        template = get_template(slug)
        self.assertEqual(template, json.loads(Path('docs/templates', slug + '.json').read_text()))
        self.assertIn('opposition', template['title'].lower())
        self.assertNotIn('{{', render(slug, example_values(slug)))

    def test_site_and_pdf(self):
        subprocess.run([sys.executable, 'scripts/build_site.py'], check=True)
        slug = 'counterclaim-strike-out-opposition'
        page = Path('_site/guides', slug + '.html').read_text()
        worked = page[page.index('id="worked-example"'):]
        self.assertLess(worked.index('WRITTEN SUBMISSIONS IN OPPOSITION'), worked.index('PRAYERS'))
        self.assertTrue(Path('_site/pdf', slug + '.pdf').exists())


if __name__ == '__main__':
    unittest.main()
