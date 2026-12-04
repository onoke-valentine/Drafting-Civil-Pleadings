import json
import subprocess
import sys
import unittest
from pathlib import Path
from civil_pleadings.stay_execution_submissions import EXAMPLE
from civil_pleadings.examples import example_values
from civil_pleadings.templates import get_template, render


class StayExecutionSubmissionsTests(unittest.TestCase):
    def test_submissions_template(self):
        text = '\n'.join(part for _, part in EXAMPLE)
        for phrase in ('WRITTEN SUBMISSIONS IN SUPPORT', 'IN THE COURT OF APPEAL OF UGANDA', 'Sengendo', 'Order 43 rule 4(3)', 'Civil Appeal No. [NUMBER] of 2026', 'WHEREFORE'):
            self.assertIn(phrase, text)
        self.assertLess(text.index('WRITTEN SUBMISSIONS IN SUPPORT'), text.index('WHEREFORE'))
        for name in ('NYIRABAKUNZI', 'MBONIMPA', 'MUGISHA', 'DOREEN', 'SERUSHAGO', 'STANDARD CHARTERED', 'OMONGOLE', '0211', '2238', '0711', '1248'):
            self.assertNotIn(name, text.upper())
        slug = 'stay-execution-submissions'
        template = get_template(slug)
        self.assertEqual(template, json.loads(Path('docs/templates', slug + '.json').read_text()))
        self.assertIn('submissions', template['title'].lower())
        self.assertNotIn('{{', render(slug, example_values(slug)))

    def test_site_and_pdf(self):
        subprocess.run([sys.executable, 'scripts/build_site.py'], check=True)
        slug = 'stay-execution-submissions'
        page = Path('_site/guides', slug + '.html').read_text()
        worked = page[page.index('id="worked-example"'):]
        self.assertLess(worked.index('WRITTEN SUBMISSIONS IN SUPPORT'), worked.index('WHEREFORE'))
        self.assertTrue(Path('_site/pdf', slug + '.pdf').exists())


if __name__ == '__main__':
    unittest.main()
