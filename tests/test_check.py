import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from civil_pleadings import catalog
from civil_pleadings.__main__ import check


class CheckTests(unittest.TestCase):
    def test_catalogue_guides_exist(self):
        for slug, entry in catalog.TEMPLATES.items():
            self.assertTrue(entry['fields'])
            self.assertTrue(Path('docs/guides', slug + '.md').exists())

    def test_missing_and_complete(self):
        fields = catalog.TEMPLATES['plaint']['fields']
        self.assertEqual(check('plaint', {}), fields)
        data = {field: 'example' for field in fields}
        self.assertEqual(check('plaint', data), [])
        data['court'] = '  '
        self.assertEqual(check('plaint', data), ['court'])

    def test_invalid_input(self):
        with self.assertRaises(ValueError):
            check('plaint', [])
        with self.assertRaises(ValueError):
            check('unknown', {})

    def test_cli(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory, 'data.json')
            path.write_text('{}')
            result = subprocess.run([sys.executable, '-m', 'civil_pleadings', 'check', 'plaint', str(path)], capture_output=True, text=True)
            self.assertEqual(result.returncode, 1)
            self.assertIn('court', json.loads(result.stdout)['missing'])
            path.write_text('[]')
            result = subprocess.run([sys.executable, '-m', 'civil_pleadings', 'check', 'plaint', str(path)], capture_output=True, text=True)
            self.assertEqual(result.returncode, 2)


if __name__ == '__main__':
    unittest.main()
