import json
import subprocess
import sys
import unittest
from pathlib import Path
from civil_pleadings.respondent_reply_affidavit import EXAMPLE
from civil_pleadings.examples import example_values
from civil_pleadings.templates import get_template, render


class RespondentReplyAffidavitTests(unittest.TestCase):
    def test_affidavit_template(self):
        text = '\n'.join(part for _, part in EXAMPLE)
        for phrase in ('AFFIDAVIT IN REPLY', 'strict proof', 'preliminary points of law', 'abuse of the process', 'AFFIRMED at', 'purchase'):
            self.assertIn(phrase, text)
        self.assertLess(text.index('AFFIDAVIT IN REPLY'), text.index('AFFIRMED at'))
        for name in ('MATSIKO', 'BAROT', 'KIIZA', 'BYAMUGISHA', 'RUYONDO', 'KABASINGUZI'):
            self.assertNotIn(name, text)
        slug = 'respondent-reply-affidavit'
        template = get_template(slug)
        self.assertEqual(template, json.loads(Path('docs/templates', slug + '.json').read_text()))
        self.assertIn('affidavit in reply', template['title'].lower())
        self.assertNotIn('{{', render(slug, example_values(slug)))

    def test_site_and_pdf(self):
        subprocess.run([sys.executable, 'scripts/build_site.py'], check=True)
        slug = 'respondent-reply-affidavit'
        page = Path('_site/guides', slug + '.html').read_text()
        worked = page[page.index('id="worked-example"'):]
        self.assertLess(worked.index('AFFIDAVIT IN REPLY'), worked.index('AFFIRMED at'))
        self.assertTrue(Path('_site/pdf', slug + '.pdf').exists())


if __name__ == '__main__':
    unittest.main()
