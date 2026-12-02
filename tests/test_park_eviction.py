import unittest
from civil_pleadings.templates import get_template, render
from civil_pleadings.examples import example_values
from civil_pleadings.park_eviction import EXAMPLE

class ParkEvictionTest(unittest.TestCase):
    def test_render_and_annexure_references(self):
        slug = 'taxi-park-eviction-plaint'
        self.assertGreaterEqual(len(get_template(slug)['sections']), 6)
        self.assertNotIn('{{', render(slug, example_values(slug)))
        text = ' '.join(part for _, part in EXAMPLE)
        for label in ('Annexures A1 and A2', 'Annexure B', 'Annexure C'):
            self.assertIn(label, text)
        self.assertIn('subject to particulars and proof', text)
