import json
import subprocess
import sys
import unittest
from pathlib import Path
from civil_pleadings.interim_administrators_opposition import EXAMPLE
from civil_pleadings.examples import example_values
from civil_pleadings.templates import get_template, render


class InterimAdministratorsOppositionTests(unittest.TestCase):
    def test_opposition_template(self):
        text = '\n'.join(part for _, part in EXAMPLE)
        for phrase in ('AFFIDAVIT IN REPLY', 'interim administrators', 'stay of execution', 'letters of administration', 'intermeddled', 'escrow', 'AFFIRMED at'):
            self.assertIn(phrase, text)
        self.assertLess(text.index('AFFIDAVIT IN REPLY'), text.index('AFFIRMED at'))
        for name in ('KYAMANYWA', 'NYANGOMA', 'MUGASA', 'FATINA', 'JANAT', 'JAMILAH', 'FAISAL', 'HAMZAH', 'HABIB', 'MAGDA', 'SHARIFA', 'KINYARA', 'KABEGA', 'RUJUMBA', 'MUGISHA'):
            self.assertNotIn(name, text)
        slug = 'interim-administrators-opposition'
        template = get_template(slug)
        self.assertEqual(template, json.loads(Path('docs/templates', slug + '.json').read_text()))
        self.assertIn('interim administrators', template['title'])
        self.assertNotIn('{{', render(slug, example_values(slug)))

    def test_site_and_pdf(self):
        subprocess.run([sys.executable, 'scripts/build_site.py'], check=True)
        slug = 'interim-administrators-opposition'
        page = Path('_site/guides', slug + '.html').read_text()
        worked = page[page.index('id="worked-example"'):]
        self.assertLess(worked.index('AFFIDAVIT IN REPLY'), worked.index('AFFIRMED at'))
        self.assertTrue(Path('_site/pdf', slug + '.pdf').exists())


if __name__ == '__main__':
    unittest.main()
