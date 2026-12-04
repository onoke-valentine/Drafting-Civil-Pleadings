import json
import subprocess
import sys
import unittest
from pathlib import Path
from civil_pleadings.shop_goods_trespass import EXAMPLE
from civil_pleadings.examples import example_values
from civil_pleadings.templates import get_template, render


class ShopGoodsTests(unittest.TestCase):
    def test_example_and_template(self):
        text = '\n'.join(part for _, part in EXAMPLE)
        for phrase in ('28 July 2020', '8 October 2020', '9 October 2020', 'UGX 3,000,000', 'UGX 50,000,000', 'UGX 350,000,000', 'amounts to be verified', 'Annexure H', 'PARTICULARS OF SPECIAL DAMAGE'):
            self.assertIn(phrase, text)
        for name in ('KABANDA', 'NABUKEERA', 'MAWANDA', 'NANO CENTRE'):
            self.assertNotIn(name, text.upper())
        slug = 'shop-goods-trespass-plaint'
        self.assertEqual(get_template(slug), json.loads(Path('docs/templates', slug + '.json').read_text()))
        self.assertNotIn('{{', render(slug, example_values(slug)))

    def test_site_and_pdf(self):
        subprocess.run([sys.executable, 'scripts/build_site.py'], check=True)
        slug = 'shop-goods-trespass-plaint'
        page = Path('_site/guides', slug + '.html').read_text()
        self.assertIn('28 July 2020', page)
        self.assertTrue(Path('_site/pdf', slug + '.pdf').exists())
