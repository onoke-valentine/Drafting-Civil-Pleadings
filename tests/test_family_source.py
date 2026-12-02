import unittest
from civil_pleadings.templates import get_template, render
from civil_pleadings.examples import example_values
from civil_pleadings.family_source import PLAINT_EXAMPLE, EVIDENCE_EXAMPLE

class FamilySourceTest(unittest.TestCase):
    def test_render_and_examples(self):
        for slug in ('family-investment-plaint', 'family-investment-evidence'):
            self.assertGreaterEqual(len(get_template(slug)['sections']), 5)
            self.assertNotIn('{{', render(slug, example_values(slug)))
        self.assertIn('Annexure A', ' '.join(text for _, text in PLAINT_EXAMPLE))
        self.assertIn('LIST OF WITNESSES', ' '.join(text for _, text in EVIDENCE_EXAMPLE))
