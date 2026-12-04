import json
import subprocess
import sys
import unittest
from pathlib import Path
from civil_pleadings.reinstate_appeal_submissions import EXAMPLE
from civil_pleadings.examples import example_values
from civil_pleadings.templates import get_template, render


class ReinstateAppealSubmissionsTests(unittest.TestCase):
    def test_submissions_template(self):
        text = '\n'.join(part for _, part in EXAMPLE)
        for phrase in ('RESPONDENT\u2019S WRITTEN SUBMISSIONS', 'sufficient cause', 'Florence Nabatanzi v Noome Einsobedde', 'Order 3 rule 4 of the Civil Procedure Rules', 'Rule 24 of the Judicature (Court of Appeal) Rules', 'Civil Application No.'):
            self.assertIn(phrase, text)
        self.assertLess(text.index('RESPONDENT\u2019S WRITTEN SUBMISSIONS'), text.index('DATED at'))
        for name in ('MAGADU', 'KAYONGO', 'MOFOBI', 'MODIBO', 'NABUENYA', 'MULALIRA', 'BARISHAKI', 'BYABAKAA', 'KANSIIME'):
            self.assertNotIn(name, text)
        slug = 'reinstate-appeal-submissions'
        template = get_template(slug)
        self.assertEqual(template, json.loads(Path('docs/templates', slug + '.json').read_text()))
        self.assertIn('opposition', template['title'].lower())
        self.assertNotIn('{{', render(slug, example_values(slug)))

    def test_site_and_pdf(self):
        subprocess.run([sys.executable, 'scripts/build_site.py'], check=True)
        slug = 'reinstate-appeal-submissions'
        page = Path('_site/guides', slug + '.html').read_text()
        worked = page[page.index('id="worked-example"'):]
        self.assertLess(worked.index('RESPONDENT\u2019S WRITTEN SUBMISSIONS'), worked.index('DATED at'))
        self.assertTrue(Path('_site/pdf', slug + '.pdf').exists())


if __name__ == '__main__':
    unittest.main()
