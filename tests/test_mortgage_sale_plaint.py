import unittest
from civil_pleadings.templates import get_template, render
from civil_pleadings.examples import example_values
from civil_pleadings.mortgage_sale_plaint import EXAMPLE


class MortgageSalePlaintTest(unittest.TestCase):
    def test_fields_and_render(self):
        slug = 'mortgage-sale-notice-plaint'
        template = get_template(slug)
        self.assertEqual(set(template['fields']), {field for section in template['sections'] for field in section['fields']})
        self.assertNotIn('{{', render(slug, example_values(slug)))

    def test_pleading_retains_claim_and_amounts(self):
        text = '\n'.join(value for _, value in EXAMPLE)
        for phrase in ('UGX 18,000,000', 'UGX 20,150,000', 'UGX 14,000,000', 'marked Annexure B', 'redeem', 'permanent injunction'):
            self.assertIn(phrase, text)
