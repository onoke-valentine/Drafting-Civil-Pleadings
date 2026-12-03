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

    def test_worked_particulars_and_unreconciled_annual_total(self):
        from civil_pleadings.employment_defamation import EXAMPLE
        body = '\n'.join(section for _, section in EXAMPLE)
        for phrase in ('PARTICULARS OF MALICE AND DEFAMATION / LIBEL', 'bad relationships in the bank', 'September 2018', 'October 2021', 'UGX 230,000 per month', 'UGX 2,452,680,000', 'Annexure K', 'TOTAL ANNUAL: [amount to be verified]'):
            self.assertIn(phrase, body)
        self.assertNotIn('TOTAL ANNUAL: UGX 136,260,000', body)
