import unittest
from civil_pleadings.templates import get_template, render
from civil_pleadings.examples import example_values
from civil_pleadings.estate_account import EXAMPLE

class EstateAccountTest(unittest.TestCase):
    def test_render_and_annexures(self):
        slug = 'estate-bank-account-plaint'
        self.assertGreaterEqual(len(get_template(slug)['sections']), 6)
        self.assertNotIn('{{', render(slug, example_values(slug)))
        text = ' '.join(part for _, part in EXAMPLE)
        for label in ('Annexure A', 'Annexure B', 'Annexure C', 'Annexure D'):
            self.assertIn(label, text)
        self.assertIn('must be verified', text)
