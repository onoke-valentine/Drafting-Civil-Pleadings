import json
import subprocess
import sys
import unittest
from pathlib import Path

from civil_pleadings.catalog import TEMPLATES
from civil_pleadings.templates import get_template, render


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
        self.assertIn('PLAINTIFF: A', result)
        self.assertIn('{{facts}}', result)

    def test_cli_export(self):
        result = subprocess.run([sys.executable, '-m', 'civil_pleadings', 'template', 'plaint'], capture_output=True, text=True, check=True)
        self.assertEqual(json.loads(result.stdout)['id'], 'plaint')

if __name__ == '__main__':
    unittest.main()
