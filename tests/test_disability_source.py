import unittest
from civil_pleadings.templates import get_template, render
from civil_pleadings.examples import example_values
from civil_pleadings.disability_source import EXAMPLE

class DisabilitySourceTest(unittest.TestCase):
    def test_template_and_anonymised_illustration(self):
        slug = 'disability-compensation-plaint'
        self.assertGreaterEqual(len(get_template(slug)['sections']), 6)
        self.assertNotIn('{{', render(slug, example_values(slug)))
        text = ' '.join(t for _, t in EXAMPLE)
        self.assertIn('Annexures C1 and C2', text)
        self.assertIn('attached hereto and marked Annexures C1 and C2', text)
        self.assertIn('Amounts and dates withheld', text)
