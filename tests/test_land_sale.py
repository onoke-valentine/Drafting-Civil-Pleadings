import unittest
from civil_pleadings.templates import get_template, render
from civil_pleadings.examples import example_values
from civil_pleadings.land_sale import EXAMPLE

class LandSaleTest(unittest.TestCase):
    def test_render_and_annexure_references(self):
        slug = 'land-sale-specific-performance'
        self.assertGreaterEqual(len(get_template(slug)['sections']), 7)
        self.assertNotIn('{{', render(slug, example_values(slug)))
        text = ' '.join(part for _, part in EXAMPLE)
        for label in ('Annexures A and B','Annexure C','Annexure D','Annexure E','Annexure F','Annexure G'):
            self.assertIn(label, text)
        self.assertIn('verified independently', text)
