import unittest
from civil_pleadings.templates import get_template, render
from civil_pleadings.examples import example_values


class ProjectFundsDefenceTest(unittest.TestCase):
    def test_structure_and_example(self):
        slug = 'project-funds-mismanagement-defence'
        template = get_template(slug)
        self.assertEqual(set(template['fields']), {f for s in template['sections'] for f in s['fields']})
        self.assertNotIn('{{', render(slug, example_values(slug)))
        from civil_pleadings.project_funds_defence import EXAMPLE
        text = ' '.join(value for _, value in EXAMPLE)
        self.assertIn('USD 228,455', text)
        self.assertIn('not been independently verified', text)
