import unittest
from civil_pleadings.templates import get_template, render
from civil_pleadings.examples import example_values
from civil_pleadings.insurance_premium_plaint import EXAMPLE


class InsurancePremiumPlaintTest(unittest.TestCase):
    def test_structure_and_illustration(self):
        slug = 'insurance-premium-summary-plaint'
        template = get_template(slug)
        self.assertEqual(set(template['fields']), {f for s in template['sections'] for f in s['fields']})
        self.assertNotIn('{{', render(slug, example_values(slug)))
        text = ' '.join(value for _, value in EXAMPLE)
        for expected in ('UGX 34,596,242', 'UGX 12,000,000', 'UGX 22,596,242', 'marked Annexure SEK 3'):
            self.assertIn(expected, text)
