import json
import subprocess
import sys
import unittest
from pathlib import Path
from civil_pleadings.set_aside_non_service_submissions import EXAMPLE
from civil_pleadings.examples import example_values
from civil_pleadings.templates import get_template, render


class SetAsideNonServiceSubmissionsTests(unittest.TestCase):
    def test_set_aside_non_service_submissions_template(self):
        text = '\n'.join(part for _, part in EXAMPLE)
        for phrase in ('WRITTEN SUBMISSIONS', 'sufficient cause', 'substituted service', 'Article 28', 'Order 6 rule 7', 'ex parte'):
            self.assertIn(phrase, text)
        self.assertIn('fraud', text.lower())
        self.assertIn('Ongom', text)
        self.assertLess(text.index('WRITTEN SUBMISSIONS'), text.index('We so pray'))
        for name in ('KAKWANDO', 'KAKURU', 'KAMUGIRA', 'BIRUNGI', 'MUHUMUZA', 'MUHEREZA', 'MWEBESA', 'PRISM', 'MUWUMBA', 'NSUBUGA'):
            self.assertNotIn(name, text)
        slug = 'set-aside-non-service-submissions'
        template = get_template(slug)
        self.assertEqual(template, json.loads(Path('docs/templates', slug + '.json').read_text()))
        self.assertIn('setting aside', template['title'].lower())
        self.assertNotIn('{{', render(slug, example_values(slug)))

    def test_site_and_pdf(self):
        subprocess.run([sys.executable, 'scripts/build_site.py'], check=True)
        slug = 'set-aside-non-service-submissions'
        page = Path('_site/guides', slug + '.html').read_text()
        worked = page[page.index('id="worked-example"'):]
        self.assertLess(worked.index('WRITTEN SUBMISSIONS'), worked.index('We so pray'))
        self.assertTrue(Path('_site/pdf', slug + '.pdf').exists())


if __name__ == '__main__':
    unittest.main()
