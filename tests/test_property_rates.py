import unittest
from civil_pleadings.templates import get_template, render
from civil_pleadings.examples import example_values
from civil_pleadings.property_rates import EXAMPLE

class PropertyRatesTest(unittest.TestCase):
    def test_render_and_annexures(self):
        slug = 'property-rates-recovery-plaint'
        self.assertGreaterEqual(len(get_template(slug)['sections']), 6)
        self.assertNotIn('{{', render(slug, example_values(slug)))
        text = ' '.join(part for _, part in EXAMPLE)
        self.assertIn('Annexure A', text)
        self.assertIn('Annexure AA', text)
        self.assertIn('UGX 58,064,294', text)
