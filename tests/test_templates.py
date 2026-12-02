import json
import subprocess
import sys
import unittest
from pathlib import Path

from civil_pleadings.catalog import TEMPLATES
from civil_pleadings.templates import get_template, render
from civil_pleadings.examples import example_values


class TemplateTests(unittest.TestCase):
    def test_all_fields_and_exports(self):
        for slug in TEMPLATES:
            with self.subTest(slug=slug):
                template = get_template(slug)
                fields = {field for section in template['sections'] for field in section['fields']}
                self.assertEqual(fields, set(TEMPLATES[slug]['fields']))
                self.assertEqual(template, json.loads(Path('docs/templates', slug + '.json').read_text()))
                guide = Path('docs/guides', slug + '.md').read_text()
                for section in template['sections']:
                    self.assertIn(section['text'], guide)
                    self.assertIn(section['instruction'], guide)
                self.assertIn(f'../templates/{slug}.json', guide)

    def test_render_preserves_unknown_and_does_not_recursively_substitute(self):
        result = render('plaint', {'court': 'Court {{plaintiff}}', 'plaintiff': 'A', 'facts': ''})
        self.assertIn('Court {{plaintiff}}', result)
        self.assertIn('A ........................ PLAINTIFF', result)
        self.assertIn('{{facts}}', result)

    def test_every_example_populates_template_fields(self):
        for slug in TEMPLATES:
            with self.subTest(slug=slug):
                values = example_values(slug)
                for section in get_template(slug)['sections']:
                    for field in section['fields']:
                        self.assertTrue(values[field])
                self.assertNotIn('{{', render(slug, values))

    def test_anonymised_witness_pilot(self):
        template = get_template('land-witness-statement')
        self.assertNotIn('url', template['source'])
        sample = render('land-witness-statement', example_values('land-witness-statement'))
        for alias in ('XXXX', 'YYYY', 'ZZZZ', 'MMMM'):
            self.assertIn(alias, sample)
        self.assertIn('CERTIFICATE OF TRANSLATION', sample)
        self.assertNotIn('{{', sample)

    def test_expanded_plaint_and_motion_fields(self):
        plaint = get_template('plaint')
        self.assertIn('breach or wrongful act', plaint['fields'])
        self.assertIn('loss and damage', plaint['fields'])
        self.assertIn('hearing details', get_template('leave-defend-motion')['fields'])
        text = render('plaint', {'breach or wrongful act': 'An alleged breach'})
        self.assertIn('An alleged breach', text)
        self.assertIn('{{loss and damage}}', text)

    def test_cli_export(self):
        result = subprocess.run([sys.executable, '-m', 'civil_pleadings', 'template', 'plaint'], capture_output=True, text=True, check=True)
        self.assertEqual(json.loads(result.stdout)['id'], 'plaint')

if __name__ == '__main__':
    unittest.main()
