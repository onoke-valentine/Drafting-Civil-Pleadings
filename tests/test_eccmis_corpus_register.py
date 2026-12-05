"""Per-filing pages for the ECCMIS 2026-12-04 part-02 civil corpus.

Every civil filing in part 02 is published individually, anonymised, with its
own page in the same library as the 248 guides. No filing is screened out or
deduplicated. The filings live in docs/guides/ alongside the guides and the
built library lists every one of them in the browse grid on the homepage.
"""
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GUIDES = ROOT / 'docs' / 'guides'


def _filing_pages():
    return sorted(GUIDES.glob('eccmis-p02-*.md'))


class TestECCMISPart02Register(unittest.TestCase):
    def _manifest(self):
        return json.loads((GUIDES / 'corpus-manifest.json').read_text(encoding='utf-8'))

    def test_manifest_unique_and_matches_pages(self):
        manifest = self._manifest()
        ids = [r['id'] for r in manifest]
        self.assertEqual(len(ids), len(set(ids)), 'duplicate ids in manifest')
        pages = {p.stem for p in _filing_pages()}
        self.assertEqual({i.upper() for i in ids}, {p.upper().replace('-', '-', 2) for p in pages})

    def test_sequential_ids_no_gaps(self):
        ids = sorted(int(r['id'].rsplit('-', 1)[1]) for r in self._manifest())
        self.assertEqual(ids, list(range(1, len(ids) + 1)))

    def test_library_grid_lists_every_published_filing(self):
        home = (ROOT / '_site' / 'index.html').read_text(encoding='utf-8')
        for rec in self._manifest():
            self.assertIn(rec['id'].lower() + '.html', home)

    def test_pages_carry_profile_sections_and_anonymisation(self):
        banned = re.compile(r'-CV-\d|HCCS|DOCUMENT |SUIT NO\.\s*[A-Z0-9]')
        for p in _filing_pages():
            text = p.read_text(encoding='utf-8')
            with self.subTest(page=p.name):
                self.assertIn('## Filing profile', text)
                self.assertIn('## How this pleading is put together', text)
                self.assertIn('## Checks before relying', text)
                self.assertIn(p.stem.upper(), text)
                self.assertIsNone(banned.search(text), 'identifiers leaked into a published page')

    def test_site_filing_pages_built(self):
        site = ROOT / '_site' / 'guides'
        built = list(site.glob('eccmis-p02-*.html'))
        self.assertEqual(len(built), len(_filing_pages()))
        self.assertEqual(len(built), 2041)


if __name__ == '__main__':
    unittest.main()
