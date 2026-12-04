import json
import subprocess
import sys
import unittest
from pathlib import Path
from civil_pleadings.stay_proceedings_motion import EXAMPLE
from civil_pleadings.examples import example_values
from civil_pleadings.templates import get_template, render


class StayProceedingsMotionTests(unittest.TestCase):
    def test_stay_proceedings_motion_template(self):
        text = '\n'.join(part for _, part in EXAMPLE)
        for phrase in ('NOTICE OF MOTION', 'Section 10 of the Judicature Act', 'be stayed pending', 'stay of proceedings', 'abuse of court process', 'rendered', 'SWORN / AFFIRMED'):
            self.assertIn(phrase, text)
        self.assertIn('nugatory', text.lower())
        self.assertLess(text.index('NOTICE OF MOTION'), text.index('SWORN / AFFIRMED'))
        for name in ('PATEL', 'PRAKASH', 'KUMAR', 'NAGGAYI', 'NAKAYIZA', 'NANFUKA', 'MUBIRU', 'KAKANDE', 'MAGUMBA', 'FACTUM', 'MUKONO', 'Kayunga'):
            self.assertNotIn(name, text)
        slug = 'stay-proceedings-motion'
        template = get_template(slug)
        self.assertEqual(template, json.loads(Path('docs/templates', slug + '.json').read_text()))
        self.assertIn('proceedings', template['title'].lower())
        self.assertNotIn('{{', render(slug, example_values(slug)))

    def test_site_and_pdf(self):
        subprocess.run([sys.executable, 'scripts/build_site.py'], check=True)
        slug = 'stay-proceedings-motion'
        page = Path('_site/guides', slug + '.html').read_text()
        worked = page[page.index('id="worked-example"'):]
        self.assertLess(worked.index('NOTICE OF MOTION'), worked.index('SWORN / AFFIRMED'))
        self.assertTrue(Path('_site/pdf', slug + '.pdf').exists())


if __name__ == '__main__':
    unittest.main()
