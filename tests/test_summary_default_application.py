import unittest
from civil_pleadings.templates import get_template, render
from civil_pleadings.examples import example_values
from civil_pleadings.summary_default_application import EXAMPLE


class SummaryDefaultApplicationTest(unittest.TestCase):
    def test_structured_fields_and_rendering(self):
        slug = 'summary-suit-default-application'
        template = get_template(slug)
        self.assertEqual(set(template['fields']), {field for section in template['sections'] for field in section['fields']})
        self.assertNotIn('{{', render(slug, example_values(slug)))

    def test_worked_application_does_not_grant_its_own_order(self):
        text = '\n'.join(value for _, value in EXAMPLE)
        for phrase in ('affidavit of the process server', 'ten days', 'UGX 9,348,900', 'Costs of the suit'):
            self.assertIn(phrase, text)
        self.assertNotIn('judgment is hereby entered', text.lower())
