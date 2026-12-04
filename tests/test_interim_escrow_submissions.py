import json
import subprocess
import sys
import unittest
from pathlib import Path
from civil_pleadings.interim_escrow_submissions import EXAMPLE
from civil_pleadings.examples import example_values
from civil_pleadings.templates import get_template, render


class InterimEscrowSubmissionsTests(unittest.TestCase):
    def test_submissions_template(self):
        text = '\n'.join(part for _, part in EXAMPLE)
        for phrase in ('APPLICANTS\u2019 WRITTEN SUBMISSIONS', 'escrow account', 'Succession Act', 'letters of administration', 'halted from collecting rent', 'Dr. Diana Kanzira v Herbert Natukunda'):
            self.assertIn(phrase, text)
        self.assertLess(text.index('APPLICANTS\u2019 WRITTEN SUBMISSIONS'), text.index('DATED at'))
        for name in ('NAMUBIRU', 'NANYONJO', 'NALUBEGA', 'SEKAYIBA', 'SSEKA YIBA', 'KIBERU', 'ZZWABWE', 'KIZITO', 'KAZI', 'KII'):
            self.assertNotIn(name, text)
        slug = 'interim-escrow-submissions'
        template = get_template(slug)
        self.assertEqual(template, json.loads(Path('docs/templates', slug + '.json').read_text()))
        self.assertIn('rental proceeds', template['title'])
        self.assertNotIn('{{', render(slug, example_values(slug)))

    def test_site_and_pdf(self):
        subprocess.run([sys.executable, 'scripts/build_site.py'], check=True)
        slug = 'interim-escrow-submissions'
        page = Path('_site/guides', slug + '.html').read_text()
        worked = page[page.index('id="worked-example"'):]
        self.assertLess(worked.index('APPLICANTS\u2019 WRITTEN SUBMISSIONS'), worked.index('DATED at'))
        self.assertTrue(Path('_site/pdf', slug + '.pdf').exists())


if __name__ == '__main__':
    unittest.main()
