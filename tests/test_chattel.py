import unittest
from civil_pleadings.templates import get_template, render
from civil_pleadings.examples import example_values
from civil_pleadings.chattel_templates import SUMMONS_EXAMPLE, AFFIDAVIT_EXAMPLE

class ChattelTemplatesTest(unittest.TestCase):
    def test_rag_sections_and_examples(self):
        for slug in ('chattel-originating-summons', 'chattel-supporting-affidavit'):
            template = get_template(slug)
            self.assertGreaterEqual(len(template['sections']), 5)
            self.assertNotIn('{{', render(slug, example_values(slug)))
        affidavit = ' '.join(text for _, text in AFFIDAVIT_EXAMPLE)
        for label in ('A1', 'A2', 'A3', 'B1', 'B2', 'Annexure C', 'D1', 'D2', 'Annexure E', 'Annexure F'):
            self.assertIn(label, affidavit)
        self.assertIn('[year]', ' '.join(text for _, text in SUMMONS_EXAMPLE))

    def test_companion_links_and_full_worked_examples(self):
        from pathlib import Path
        import subprocess
        import sys
        self.assertEqual(get_template('chattel-originating-summons')['related_documents'], ['chattel-supporting-affidavit'])
        self.assertEqual(get_template('chattel-supporting-affidavit')['related_documents'], ['chattel-originating-summons'])
        subprocess.run([sys.executable, 'scripts/build_site.py'], check=True)
        for slug, other in (('chattel-originating-summons', 'chattel-supporting-affidavit'), ('chattel-supporting-affidavit', 'chattel-originating-summons')):
            page = Path('_site/guides', slug + '.html').read_text()
            self.assertIn(other + '.html', page)
            self.assertIn('../templates/' + other + '.json', page)
            self.assertIn('ORIGINATING SUMMONS', page)
            self.assertIn('AFFIDAVIT IN SUPPORT', page)
            self.assertIn('UGX 8,461,972.97', page)
            self.assertIn('Annexure F', page)
            self.assertNotIn('allegedly ignored', page)
