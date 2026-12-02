import unittest
from civil_pleadings.examples import example_values
from civil_pleadings.templates import get_template, render
from civil_pleadings.loan_dispute import EXAMPLE as LOAN
from civil_pleadings.vehicle_dispute import EVIDENCE_EXAMPLE

class SourceGuidesTest(unittest.TestCase):
    def test_template_rendering_and_examples(self):
        for slug in ('loan-dispute-plaint', 'vehicle-dispute-evidence'):
            self.assertGreaterEqual(len(get_template(slug)['sections']), 5)
            self.assertNotIn('{{', render(slug, example_values(slug)))
        self.assertIn('Annexure A', ' '.join(t for _, t in LOAN))
        self.assertIn('LIST OF DOCUMENTS', ' '.join(t for _, t in EVIDENCE_EXAMPLE))
