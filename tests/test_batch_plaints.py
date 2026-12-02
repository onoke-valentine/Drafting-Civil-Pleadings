import unittest
from civil_pleadings.batch_plaints import DATA
from civil_pleadings.examples import example_values
from civil_pleadings.templates import get_template, render

class BatchPleadingTests(unittest.TestCase):
    def test_structures_examples_and_cautions(self):
        self.assertGreaterEqual(len(DATA), 8)
        for slug, item in DATA.items():
            with self.subTest(slug=slug):
                self.assertGreaterEqual(len(get_template(slug)['sections']), 6)
                self.assertNotIn('{{', render(slug, example_values(slug)))
                self.assertGreater(len(item['warning']), 30)
                self.assertIn('WHEREFORE', ' '.join(text for _, text in item['example']))
