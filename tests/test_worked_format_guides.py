import importlib
import json
import re
import subprocess
import sys
import unittest
from pathlib import Path

from civil_pleadings.catalog import TEMPLATES
from civil_pleadings.worked_formats import WORKED_FORMAT_SLUGS, WORKED_FORMAT_SECTIONS
from civil_pleadings.templates import get_template, render
from civil_pleadings.examples import example_values

ROOT = Path(__file__).resolve().parents[1]
BANNED = ['NABIRYE', 'KATO SAMUEL', 'MBABAZI', 'KAFEERO', 'NAKALYANGO', 'TINKA NOREEN',
          'AMPURIRE', 'KATAMBA', 'NSUBUGA', 'TUMWINE', 'ODWE', 'GENEGRI', 'ROUGHTON',
          'NAJJUMA', 'SWATT', 'CABRAL', 'OLOGOKIDATI', 'KISAAKYE']


class WorkedFormatGuidesTest(unittest.TestCase):
    def test_registry_is_unique_and_wellformed(self):
        self.assertEqual(len(WORKED_FORMAT_SLUGS), len(set(WORKED_FORMAT_SLUGS)))
        for slug in WORKED_FORMAT_SLUGS:
            self.assertIn(slug, TEMPLATES)

    def test_modules_match_registry(self):
        for slug in WORKED_FORMAT_SLUGS:
            module = importlib.import_module('civil_pleadings.' + 'worked_' + slug.replace('-', '_'))
            self.assertEqual(module.SECTIONS, WORKED_FORMAT_SECTIONS[slug])
            self.assertEqual(len(module.SECTIONS), len(module.EXAMPLE))

    def test_catalog_sections_and_json_exports(self):
        for slug in WORKED_FORMAT_SLUGS:
            with self.subTest(slug=slug):
                template = get_template(slug)
                fields = {field for section in template['sections'] for field in section['fields']}
                self.assertEqual(fields, set(TEMPLATES[slug]['fields']))
                self.assertEqual(template, json.loads(Path('docs/templates', slug + '.json').read_text()))
                guide = Path('docs/guides', slug + '.md').read_text()
                for section in template['sections']:
                    self.assertIn(section['text'], guide)
                    self.assertIn(section['instruction'], guide)
                self.assertIn('## Drafting directions', guide)
                self.assertIn('## Working checklist', guide)
                self.assertIn('## Review before filing or service', guide)

    def test_anonymised_examples_render_without_placeholders(self):
        for slug in WORKED_FORMAT_SLUGS:
            with self.subTest(slug=slug):
                module = importlib.import_module('civil_pleadings.' + 'worked_' + slug.replace('-', '_'))
                example_text = '\n'.join(text for _, text in module.EXAMPLE)
                self.assertNotIn('{{', example_text)
                self.assertIn('AAAA', example_text)
                for name in BANNED:
                    self.assertNotIn(name, example_text)
                self.assertNotIn('{{', render(slug, example_values(slug)))

    def test_guides_do_not_publish_private_names(self):
        for slug in WORKED_FORMAT_SLUGS:
            guide = Path('docs/guides', slug + '.md').read_text()
            for name in BANNED:
                self.assertNotIn(name, guide)

    def test_index_links_every_new_guide(self):
        index = Path('docs/index.md').read_text()
        for slug in WORKED_FORMAT_SLUGS:
            self.assertIn(f'guides/{slug}.md', index)

    def test_site_pages_and_pdfs_built(self):
        subprocess.run([sys.executable, 'scripts/build_site.py'], check=True)
        for slug in WORKED_FORMAT_SLUGS:
            page = Path('_site/guides', slug + '.html')
            self.assertTrue(page.exists())
            self.assertIn('id="worked-example"', page.read_text())
            self.assertTrue(Path('_site/pdf', slug + '.pdf').exists())
            self.assertTrue(Path('_site/templates', slug + '.json').exists())

    def test_groups_present_in_build_config(self):
        source = Path('scripts/build_site.py').read_text()
        for slug in WORKED_FORMAT_SLUGS:
            self.assertIn(f"'{slug}'", source)


if __name__ == '__main__':
    unittest.main()
