import json
import subprocess
import sys
import unittest
from pathlib import Path
from civil_pleadings.administrator_pendente_lite_opposition import EXAMPLE
from civil_pleadings.examples import example_values
from civil_pleadings.templates import get_template, render


class AdministratorPendenteLiteOppositionTests(unittest.TestCase):
    def test_opposition_template(self):
        text = '\n'.join(part for _, part in EXAMPLE)
        for phrase in ('AFFIDAVIT IN OPPOSITION', 'Administrator Pendente Lite', 'ultra vires', 'Section 214 of the Succession Act', 'SWORN at', 'strict neutrality'):
            self.assertIn(phrase, text)
        self.assertLess(text.index('AFFIDAVIT IN OPPOSITION'), text.index('SWORN at'))
        for name in ('OPOKA', 'AKELLO', 'NAGAWA', 'KAZAARWE', 'OTEMA', 'LWABI', 'NAMBAYO', 'GEENAROSE'):
            self.assertNotIn(name, text)
        slug = 'administrator-pendente-lite-opposition'
        template = get_template(slug)
        self.assertEqual(template, json.loads(Path('docs/templates', slug + '.json').read_text()))
        self.assertIn('administrator pendente lite', template['title'].lower())
        self.assertNotIn('{{', render(slug, example_values(slug)))

    def test_site_and_pdf(self):
        subprocess.run([sys.executable, 'scripts/build_site.py'], check=True)
        slug = 'administrator-pendente-lite-opposition'
        page = Path('_site/guides', slug + '.html').read_text()
        worked = page[page.index('id="worked-example"'):]
        self.assertLess(worked.index('AFFIDAVIT IN OPPOSITION'), worked.index('SWORN at'))
        self.assertTrue(Path('_site/pdf', slug + '.pdf').exists())


if __name__ == '__main__':
    unittest.main()
