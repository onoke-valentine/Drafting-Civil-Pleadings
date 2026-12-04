import json
import subprocess
import sys
import unittest
from pathlib import Path
from civil_pleadings.bill_of_costs_taxation import EXAMPLE
from civil_pleadings.examples import example_values
from civil_pleadings.templates import get_template, render


class BillOfCostsTaxationTests(unittest.TestCase):
    def test_bill_of_costs_taxation_template(self):
        text = '\n'.join(part for _, part in EXAMPLE)
        for phrase in ('BILL OF COSTS', ' PARTICULARS OF SERVICES', 'SUB TOTAL (FEES)', 'DISBURSEMENTS', 'GRAND TOTAL', 'CERTIFY'):
            self.assertIn(phrase, text)
        self.assertIn('taxation certificate', text.lower())
        self.assertLess(text.index('BILL OF COSTS'), text.index('CERTIFY'))
        for name in ('FORESTRY', 'MUGISA', 'NFA', 'MURUNGI', 'KAIRU', 'NATIONAL', 'MATEEBA'):
            self.assertNotIn(name, text)
        slug = 'bill-of-costs-taxation'
        template = get_template(slug)
        self.assertEqual(template, json.loads(Path('docs/templates', slug + '.json').read_text()))
        self.assertIn('bill of costs', template['title'].lower())
        self.assertNotIn('{{', render(slug, example_values(slug)))

    def test_site_and_pdf(self):
        subprocess.run([sys.executable, 'scripts/build_site.py'], check=True)
        slug = 'bill-of-costs-taxation'
        page = Path('_site/guides', slug + '.html').read_text()
        worked = page[page.index('id="worked-example"'):]
        self.assertLess(worked.index('BILL OF COSTS'), worked.index('CERTIFY'))
        self.assertTrue(Path('_site/pdf', slug + '.pdf').exists())


if __name__ == '__main__':
    unittest.main()
