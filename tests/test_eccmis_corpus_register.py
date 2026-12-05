"""Per-filing publication register for the ECCMIS 2026-12-04 part-02 civil corpus.

Every civil filing in part 02 is published individually, anonymised, with its
own anonymised drafting profile. No filing is screened out or deduplicated.
"""
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CORPUS = ROOT / 'docs' / 'corpus'


class TestECCMISPart02Register(unittest.TestCase):
    def _manifest(self):
        return json.loads((CORPUS / 'manifest.json').read_text(encoding='utf-8'))

    def test_manifest_unique_and_matches_pages(self):
        manifest = self._manifest()
        ids = [r['id'] for r in manifest]
        self.assertEqual(len(ids), len(set(ids)), 'duplicate ids in manifest')
        pages = {p.stem for p in CORPUS.glob('ECCMIS-P02-*.md')}
        self.assertEqual({i.upper() for i in ids}, {p.upper() for p in pages})

    def test_sequential_ids_no_gaps(self):
        ids = sorted(int(r['id'].rsplit('-', 1)[1]) for r in self._manifest())
        self.assertEqual(ids, list(range(1, len(ids) + 1)))

    def test_register_lists_every_published_filing(self):
        text = (CORPUS / 'index.md').read_text(encoding='utf-8')
        for rec in self._manifest():
            self.assertIn(rec['id'], text)

    def test_pages_carry_profile_sections_and_anonymisation(self):
        banned = re.compile(r'-CV-\d|HCCS|DOCUMENT |SUIT NO\.\s*[A-Z0-9]')
        for p in CORPUS.glob('ECCMIS-P02-*.md'):
            text = p.read_text(encoding='utf-8')
            with self.subTest(page=p.name):
                self.assertIn('## Filing profile', text)
                self.assertIn('## How this pleading is put together', text)
                self.assertIn('## Checks before relying', text)
                self.assertIn(p.stem, text)
                self.assertIsNone(banned.search(text), 'identifiers leaked into a published page')

    def test_site_register_and_pages_built(self):
        site = ROOT / '_site' / 'corpus'
        self.assertTrue((site / 'index.html').exists(), 'corpus register page missing from built site')
        self.assertEqual(len(list(site.glob('ECCMIS-P02-*.html'))), len(list(CORPUS.glob('ECCMIS-P02-*.md'))))


if __name__ == '__main__':
    unittest.main()
