import unittest
from civil_pleadings.templates import get_template, render
from civil_pleadings.examples import example_values


class FatalAccidentPlaintTest(unittest.TestCase):
    def test_structure_and_illustration(self):
        slug = 'fatal-road-accident-dependency-plaint'
        template = get_template(slug)
        self.assertEqual(set(template['fields']), {f for s in template['sections'] for f in s['fields']})
        self.assertNotIn('{{', render(slug, example_values(slug)))
        from civil_pleadings.fatal_accident_plaint import EXAMPLE
        text = ' '.join(value for _, value in EXAMPLE)
        self.assertIn('PARTICULARS OF NEGLIGENCE', text)
        self.assertIn('attached hereto and marked Annexure A', text)
        self.assertIn('UGX 10,000,000', text)
        self.assertIn('UGX 1,000,000,000', text)
