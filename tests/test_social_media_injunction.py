import json
import subprocess
import sys
import unittest
from pathlib import Path
from civil_pleadings.social_media_injunction import EXAMPLE
from civil_pleadings.examples import example_values
from civil_pleadings.templates import get_template, render


class SocialMediaInjunctionTests(unittest.TestCase):
    def test_motion_affidavit_and_template(self):
        text = '\n'.join(part for _, part in EXAMPLE)
        for phrase in ('NOTICE OF MOTION', 'AFFIDAVIT IN SUPPORT OF THE APPLICATION', 'TikTok', 'Civil Suit No. 287 of 2026', 'Miscellaneous Application No. 154 of 2026', '25 August 2026', 'Annexure A Series', 'Annexure K Series', 'SWORN', 'COMMISSIONER FOR OATHS'):
            self.assertIn(phrase, text)
        self.assertLess(text.index('NOTICE OF MOTION'), text.index('AFFIDAVIT IN SUPPORT'))
        for name in ('KIRUMIRA', 'KALUNGI', 'MIYINGO', 'BENSON', 'OPWONYA', 'MAYANJA', 'KASASA', 'NALUKOLONGO'):
            self.assertNotIn(name, text.upper())
        slug = 'social-media-interim-injunction-motion'
        template = get_template(slug)
        self.assertEqual(template, json.loads(Path('docs/templates', slug + '.json').read_text()))
        self.assertIn('impugned publications', template['fields'])
        self.assertNotIn('{{', render(slug, example_values(slug)))

    def test_site_and_pdf(self):
        subprocess.run([sys.executable, 'scripts/build_site.py'], check=True)
        slug = 'social-media-interim-injunction-motion'
        page = Path('_site/guides', slug + '.html').read_text()
        worked = page[page.index('id="worked-example"'):]
        self.assertLess(worked.index('NOTICE OF MOTION'), worked.index('AFFIDAVIT IN SUPPORT'))
        self.assertIn('Civil Suit No. 287 of 2026', worked)
        self.assertTrue(Path('_site/pdf', slug + '.pdf').exists())
