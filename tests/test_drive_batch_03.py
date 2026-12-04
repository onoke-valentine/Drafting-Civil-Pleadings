import json
import subprocess
import sys
import unittest
from pathlib import Path

from civil_pleadings.catalog import TEMPLATES
from civil_pleadings.examples import example_values
from civil_pleadings.templates import get_template, render
import civil_pleadings.consent_judgment_execution_application as cjea
import civil_pleadings.small_claims_execution_application as scea

BATCH = [
    ('consent-judgment-execution-application', cjea,
     ['APPLICATION FOR EXECUTION OF CONSENT JUDGMENT', 'DATE OF CONSENT JUDGMENT/ORDER', 'Arrest and Detention', 'BY CONSENT OF both parties'],
     ['MUZAFARU', 'MUTAGUBYA', 'LWASAMPIJJA', 'Makindye', 'Alba Advocates', '38,000,000', '35,000,000', '109 of 2024', '25/02/2026']),
    ('small-claims-execution-application', scea,
     ['APPLICATION FOR EXECUTION OF DECREE', 'Order 22 rule 8', 'SMALL CLAIMS PROCEDURE', 'arrest and detention in civil prison', 'decree-holder'],
     ['MAKUMBI', 'BOGERE', '0026 of 2025', 'Nakhumi']),
]


def joined(module):
    return ('\n'.join(text for _, text, _ in module.SECTIONS) + '\n'
            + '\n'.join(text for _, text in module.EXAMPLE))


class DriveBatch03Tests(unittest.TestCase):
    def test_all_registered(self):
        for slug, _, _, _ in BATCH:
            self.assertIn(slug, TEMPLATES, slug)

    def test_required_content(self):
        for slug, module, phrases, _ in BATCH:
            text = joined(module)
            for phrase in phrases:
                self.assertIn(phrase, text, (slug, phrase))

    def test_caption_first(self):
        for slug, module, _, _ in BATCH:
            headings = [heading for heading, _, _ in module.SECTIONS]
            self.assertIn(headings[0], {'Caption'}, slug)

    def test_anonymized(self):
        for slug, module, _, banned in BATCH:
            text = joined(module)
            for name in banned:
                self.assertNotIn(name, text, (slug, name))

    def test_templates_json_in_sync(self):
        for slug, _, _, _ in BATCH:
            self.assertEqual(get_template(slug),
                             json.loads(Path('docs', 'templates', slug + '.json').read_text(encoding='utf-8')))

    def test_example_renders_clean(self):
        for slug, _, _, _ in BATCH:
            self.assertNotIn('{{', render(slug, example_values(slug)))

    def test_site_builds(self):
        subprocess.run([sys.executable, 'scripts/build_site.py'], check=True)


if __name__ == '__main__':
    unittest.main()
