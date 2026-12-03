import json
import subprocess
import sys
import unittest
from pathlib import Path

from civil_pleadings.security_guard_injury import EXAMPLE
from civil_pleadings.examples import example_values
from civil_pleadings.templates import get_template, render


class SecurityGuardInjuryTests(unittest.TestCase):
    def test_plaint_and_template(self):
        text = '\n'.join(part for _, part in EXAMPLE)
        for phrase in ('PLAINT', 'February 2022', 'Attached Hereto and Marked Annexures A and B', 'UGX 120,000', 'UGX 200,000', 'UGX 80,000', 'UGX 110,000', 'UGX 350,000,000', 'UGX 250,000,000', 'UGX 18,000,000', 'vicariously liable', 'day to be verified'):
            self.assertIn(phrase, text)
        for name in ('KAMOCA', 'LUKEMAN', 'MUTAASA', 'SWA'):
            self.assertNotIn(name, text.upper())
        slug = 'security-guard-injury-plaint'
        template = get_template(slug)
        self.assertEqual(template, json.loads(Path('docs/templates', slug + '.json').read_text()))
        self.assertIn('particulars of negligence', template['fields'])
        self.assertNotIn('{{', render(slug, example_values(slug)))

    def test_site_and_pdf(self):
        subprocess.run([sys.executable, 'scripts/build_site.py'], check=True)
        slug = 'security-guard-injury-plaint'
        page = Path('_site/guides', slug + '.html').read_text()
        self.assertIn('UGX 350,000,000', page)
        self.assertTrue(Path('_site/pdf', slug + '.pdf').exists())
