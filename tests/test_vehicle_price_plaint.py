import unittest
from civil_pleadings.templates import get_template, render
from civil_pleadings.examples import example_values
from civil_pleadings.vehicle_price_plaint import EXAMPLE


class VehiclePricePlaintTest(unittest.TestCase):
    def test_fields_and_rendering(self):
        slug = 'unpaid-vehicle-sale-price-plaint'
        template = get_template(slug)
        self.assertEqual(set(template['fields']), {field for section in template['sections'] for field in section['fields']})
        self.assertNotIn('{{', render(slug, example_values(slug)))

    def test_worked_sale_and_payments(self):
        text = '\n'.join(value for _, value in EXAMPLE)
        for phrase in ('UGX 38,000,000', 'UGX 22,000,000', 'UGX 16,000,000', 'UGX 2,000,000', 'UGX 14,000,000', 'marked Annexure A', 'in the alternative'):
            self.assertIn(phrase, text)
