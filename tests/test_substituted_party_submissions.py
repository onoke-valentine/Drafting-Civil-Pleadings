import json
import subprocess
import sys
import unittest
from pathlib import Path
from civil_pleadings.substituted_party_submissions import EXAMPLE
from civil_pleadings.examples import example_values
from civil_pleadings.templates import get_template, render


class SubstitutedPartySubmissionsTests(unittest.TestCase):
    def test_submissions_template(self):
        text = '\n'.join(part for _, part in EXAMPLE)
        for phrase in ('WRITTEN SUBMISSIONS', 'IN THE COURT OF APPEAL OF UGANDA', 'Rule 97', 'rule 52(2)', 'Section 218 of the Succession Act', 'Civil Application No. 0569 of 2024', 'letters of administration'):
            self.assertIn(phrase, text)
        self.assertLess(text.index('WRITTEN SUBMISSIONS'), text.index('DATED at'))
        for name in ('ELIBA', 'ATIM', 'MAGOMU', 'ORECH', 'SEMAKULA', 'KABOGOZA', 'WAKINYA', 'LUSWATA', 'MWESIGYE', 'DIVIS', 'KIIRA', '106', '99 of 2018', '246 of 2020'):
            self.assertNotIn(name, text)
        slug = 'substituted-party-submissions'
        template = get_template(slug)
        self.assertEqual(template, json.loads(Path('docs/templates', slug + '.json').read_text()))
        self.assertIn('substitut', template['title'].lower())
        self.assertNotIn('{{', render(slug, example_values(slug)))

    def test_site_and_pdf(self):
        subprocess.run([sys.executable, 'scripts/build_site.py'], check=True)
        slug = 'substituted-party-submissions'
        page = Path('_site/guides', slug + '.html').read_text()
        worked = page[page.index('id="worked-example"'):]
        self.assertLess(worked.index('WRITTEN SUBMISSIONS'), worked.index('DATED at'))
        self.assertTrue(Path('_site/pdf', slug + '.pdf').exists())


if __name__ == '__main__':
    unittest.main()
