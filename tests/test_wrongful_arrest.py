import unittest
from civil_pleadings.templates import get_template, render
from civil_pleadings.examples import example_values
from civil_pleadings.wrongful_arrest import EXAMPLE

class WrongfulArrestTest(unittest.TestCase):
    def test_draft_and_privacy_caveat(self):
        slug = 'wrongful-arrest-plaint'
        self.assertGreaterEqual(len(get_template(slug)['sections']), 6)
        self.assertNotIn('{{', render(slug, example_values(slug)))
        illustration = ' '.join(text for _, text in EXAMPLE)
        self.assertIn('Annexure J', illustration)
        self.assertEqual(illustration.count('[amount to be verified]'), 2)
        self.assertIn('UGX 7,572,000', illustration)
