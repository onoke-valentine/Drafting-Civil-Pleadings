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
        self.assertIn('year to be verified', ' '.join(text for _, text in SUMMONS_EXAMPLE))
