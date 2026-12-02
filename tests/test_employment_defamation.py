import unittest
from civil_pleadings.templates import get_template, render
from civil_pleadings.examples import example_values


class EmploymentDefamationTest(unittest.TestCase):
    def test_template_and_placeholders(self):
        slug = 'employment-reference-defamation-plaint'
        template = get_template(slug)
        self.assertEqual(template['schema_version'], '1.1')
        self.assertEqual(set(template['fields']), {f for section in template['sections'] for f in section['fields']})
        self.assertNotIn('{{', render(slug, example_values(slug)))
        self.assertIn('words complained of', template['fields'])
        self.assertIn('recipients and manner', template['fields'])
        self.assertIn('privilege', ' '.join(s['instruction'] for s in template['sections']))
