import json
import subprocess
import sys
import unittest
from pathlib import Path
from civil_pleadings.fatal_security_shooting import EXAMPLE
from civil_pleadings.examples import example_values
from civil_pleadings.templates import get_template, render


class FatalSecurityTests(unittest.TestCase):
    def test_example_and_template(self):
        text = '\n'.join(part for _, part in EXAMPLE)
        for phrase in ('11 October 2021', '14 October 2021', '15 October 2021', 'UGX 302,400,000', 'UGX 268,800,000', 'Annexure F', 'SUMMONS TO FILE A DEFENCE', 'period prescribed', 'to be particularised'):
            self.assertIn(phrase, text)
        for name in ('ONYANGO', 'KAPERE', 'WABUYU', 'NYACHWO'):
            self.assertNotIn(name, text.upper())
        slug = 'fatal-security-shooting-plaint'
        self.assertEqual(get_template(slug), json.loads(Path('docs/templates', slug + '.json').read_text()))
        self.assertNotIn('{{', render(slug, example_values(slug)))

    def test_site_and_pdf(self):
        subprocess.run([sys.executable, 'scripts/build_site.py'], check=True)
        slug = 'fatal-security-shooting-plaint'
        page = Path('_site/guides', slug + '.html').read_text()
        self.assertIn('SUMMONS TO FILE A DEFENCE', page)
        self.assertTrue(Path('_site/pdf', slug + '.pdf').exists())
