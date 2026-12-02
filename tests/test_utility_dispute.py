import unittest
from civil_pleadings.templates import get_template, render
from civil_pleadings.examples import example_values


class UtilityDisputeTest(unittest.TestCase):
    def test_template_fields_and_review(self):
        slug = 'utility-billing-detention-plaint'
        template = get_template(slug)
        self.assertEqual(set(template['fields']), {field for section in template['sections'] for field in section['fields']})
        self.assertNotIn('{{', render(slug, example_values(slug)))
        instructions = ' '.join(section['instruction'] for section in template['sections'])
        self.assertIn('fraud', instructions)
        self.assertIn('special damages', instructions)
        self.assertIn('defamation particulars', template['fields'])
