import unittest
from civil_pleadings.templates import get_template, render
from civil_pleadings.examples import example_values
from civil_pleadings.execution_service_plaint import EXAMPLE


class ExecutionServicePlaintTest(unittest.TestCase):
    def test_fields_and_render(self):
        slug = 'execution-service-refund-plaint'
        template = get_template(slug)
        self.assertEqual(set(template['fields']), {field for section in template['sections'] for field in section['fields']})
        self.assertNotIn('{{', render(slug, example_values(slug)))

    def test_chronology_and_remedy(self):
        text = '\n'.join(value for _, value in EXAMPLE)
        for phrase in ('13 December 2021', 'UGX 150,000', '31 December 2021', '7 February 2022', '7 March 2022', 'receipt', 'punitive damages'):
            self.assertIn(phrase, text)
        self.assertNotIn('annexure', text.lower())
