import unittest
from civil_pleadings.templates import get_template, render
from civil_pleadings.examples import example_values
from civil_pleadings.vehicle_dispute import DEFENCE_EXAMPLE, REPLY_EXAMPLE

class VehicleDisputeTest(unittest.TestCase):
    def test_templates_and_disputed_accounts(self):
        for slug in ('vehicle-dispute-defence', 'vehicle-dispute-reply'):
            self.assertGreaterEqual(len(get_template(slug)['sections']), 5)
            self.assertNotIn('{{', render(slug, example_values(slug)))
        self.assertIn('Annexure B', ' '.join(text for _, text in DEFENCE_EXAMPLE))
        self.assertIn('guarantor', ' '.join(text for _, text in REPLY_EXAMPLE))
