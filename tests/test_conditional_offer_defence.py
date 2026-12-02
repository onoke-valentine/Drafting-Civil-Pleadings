import unittest
from civil_pleadings.templates import get_template, render
from civil_pleadings.examples import example_values


class ConditionalOfferDefenceTest(unittest.TestCase):
    def test_template_and_source_example(self):
        slug = 'conditional-offer-employment-defence'
        template = get_template(slug)
        self.assertEqual(set(template['fields']), {f for section in template['sections'] for f in section['fields']})
        self.assertNotIn('{{', render(slug, example_values(slug)))
        from civil_pleadings.conditional_offer_defence import EXAMPLE
        text = ' '.join(value for _, value in EXAMPLE)
        self.assertIn('Annexure A', text)
        self.assertIn('attached hereto and marked Annexure A', text)
        self.assertIn('attached hereto and marked Annexure B', text)
