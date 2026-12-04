import json
import subprocess
import sys
import unittest
from pathlib import Path
from civil_pleadings.substituted_service_submissions import EXAMPLE
from civil_pleadings.examples import example_values
from civil_pleadings.templates import get_template, render


class SubstitutedServiceSubmissionsTests(unittest.TestCase):
    def test_submissions_template(self):
        text = '\n'.join(part for _, part in EXAMPLE)
        for phrase in ('WRITTEN SUBMISSIONS', 'IN THE HIGH COURT OF UGANDA', 'rules 1(2)', 'Order 5 rule 18', 'Rashida', 'Namuddu'):
            self.assertIn(phrase, text)
        self.assertLess(text.index('WRITTEN SUBMISSIONS'), text.index('We so pray.'))
        for name in ('WANYAMA', 'OGUTU', 'DIAMOND', 'OPIEMA', 'ONEN', '0137', '0851', '077207', '075268'):
            self.assertNotIn(name, text)
        slug = 'substituted-service-submissions'
        template = get_template(slug)
        self.assertEqual(template, json.loads(Path('docs/templates', slug + '.json').read_text()))
        self.assertIn('submissions', template['title'].lower())
        self.assertNotIn('{{', render(slug, example_values(slug)))

    def test_site_and_pdf(self):
        subprocess.run([sys.executable, 'scripts/build_site.py'], check=True)
        slug = 'substituted-service-submissions'
        page = Path('_site/guides', slug + '.html').read_text()
        worked = page[page.index('id="worked-example"'):]
        self.assertLess(worked.index('WRITTEN SUBMISSIONS'), worked.index('We so pray.'))
        self.assertTrue(Path('_site/pdf', slug + '.pdf').exists())


if __name__ == '__main__':
    unittest.main()
