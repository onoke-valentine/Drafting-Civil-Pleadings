import unittest
from civil_pleadings.templates import get_template, render
from civil_pleadings.examples import example_values
from civil_pleadings.unpaid_parts_plaint import EXAMPLE


class UnpaidPartsPlaintTest(unittest.TestCase):
    def test_fields_and_render(self):
        slug = 'unpaid-parts-summary-plaint'
        template = get_template(slug)
        self.assertEqual(set(template['fields']), {field for section in template['sections'] for field in section['fields']})
        self.assertNotIn('{{', render(slug, example_values(slug)))

    def test_example_claim_and_annexures(self):
        text = '\n'.join(value for _, value in EXAMPLE)
        for phrase in ('15 June 2021', 'UGX 4,200,000', '24%', 'marked Annexure A', 'marked Annexure B'):
            self.assertIn(phrase, text)
