import json
import subprocess
import sys
import unittest
from pathlib import Path
from civil_pleadings.stay_execution_opposition import EXAMPLE
from civil_pleadings.examples import example_values
from civil_pleadings.templates import get_template, render


class StayExecutionOppositionTests(unittest.TestCase):
    def test_opposition_template(self):
        text = '\n'.join(part for _, part in EXAMPLE)
        for phrase in ('RESPONDENT\u2019S AFFIDAVIT IN OPPOSITION', 'bank guarantee', 'decree', 'SWORN at'):
            self.assertIn(phrase, text)
        self.assertIn('stay', text.lower())
        self.assertLess(text.index('RESPONDENT\u2019S AFFIDAVIT IN OPPOSITION'), text.index('SWORN at'))
        for name in ('TUMWINE', 'NANGUMYA', 'RUYADYA', 'KEITIRIMA', 'SSERUNKUMA', 'KIYINGI', 'MUHUMAZA', 'MUWEMA'):
            self.assertNotIn(name, text)
        slug = 'stay-execution-opposition'
        template = get_template(slug)
        self.assertEqual(template, json.loads(Path('docs/templates', slug + '.json').read_text()))
        self.assertIn('opposition', template['title'].lower())
        self.assertNotIn('{{', render(slug, example_values(slug)))

    def test_site_and_pdf(self):
        subprocess.run([sys.executable, 'scripts/build_site.py'], check=True)
        slug = 'stay-execution-opposition'
        page = Path('_site/guides', slug + '.html').read_text()
        worked = page[page.index('id="worked-example"'):]
        self.assertLess(worked.index('RESPONDENT\u2019S AFFIDAVIT IN OPPOSITION'), worked.index('SWORN at'))
        self.assertTrue(Path('_site/pdf', slug + '.pdf').exists())


if __name__ == '__main__':
    unittest.main()
