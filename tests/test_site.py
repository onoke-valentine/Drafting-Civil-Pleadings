import importlib.util
import subprocess
import sys
import unittest
from pathlib import Path


@unittest.skipUnless(importlib.util.find_spec('markdown') and importlib.util.find_spec('reportlab'), 'site build requires Markdown and ReportLab')
class SiteTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        subprocess.run([sys.executable, 'scripts/build_site.py'], check=True)

    def test_home_and_preview(self):
        home = Path('_site/index.html').read_text()
        self.assertIn('Find a document guide', home)
        self.assertIn('guides/plaint.html', home)
        self.assertIn('<svg', home)
        self.assertIn('assets/legal-header.jpg?v=', home)
        self.assertTrue(Path('_site/assets/legal-header.jpg').exists())
        self.assertIn('id="search"', home)
        self.assertIn('assets/site.css?v=', home)
        self.assertTrue(Path('_site/assets/fonts/Questrial-Regular.ttf').exists())
        self.assertIn('Questrial', Path('_site/assets/site.css').read_text())
        from civil_pleadings.catalog import TEMPLATES
        for slug in TEMPLATES:
            page = Path('_site/guides', slug + '.html').read_text()
            self.assertIn('../assets/legal-header.jpg?v=', page)
            self.assertIn('class="paper"', page)
            self.assertIn('Drafting notes', page)
            self.assertIn('Worked example', page)
            self.assertIn('Download PDF template', page)
            self.assertNotIn('Private source not published', page)
            self.assertNotIn('About this example', page)
            self.assertIn('../pdf/' + slug + '.pdf', page)
            pdf = Path('_site/pdf', slug + '.pdf').read_bytes()
            self.assertTrue(pdf.startswith(b'%PDF-'))
            self.assertIn(b'%%EOF', pdf[-100:])
            self.assertIn('../templates/' + slug + '.json', page)
            self.assertNotIn('—', page)
        self.assertNotIn('—', home)
        self.assertIn('land-neighbour-witness.html', home)
        self.assertIn('land-community-witness.html', home)
        self.assertIn('20.5 acres', Path('_site/guides/land-community-witness.html').read_text())
        pilot = Path('_site/guides/land-witness-statement.html').read_text()
        self.assertIn('17 acres', pilot)
        self.assertIn('20 acres', pilot)
        self.assertIn('CERTIFICATE OF TRANSLATION', pilot)
        self.assertNotIn('About this example', pilot)
        self.assertNotIn('Private source not published', pilot)
        employment = Path('_site/guides/employment-reference-defamation-plaint.html').read_text()
        self.assertIn('UGX 2,452,680,000', employment)
        self.assertIn('Annexure K', employment)
        self.assertIn('PARTICULARS OF MALICE AND DEFAMATION / LIBEL', employment)
        self.assertIn('TOTAL ANNUAL: [amount to be verified]', employment)
        rates = Path('_site/guides/property-rates-recovery-plaint.html').read_text()
        self.assertIn('[assessment amount to be verified]', rates)
        self.assertIn('UGX 58,064,294', rates)
        self.assertNotIn('UGX 13,188,188,600 as 12%', rates)
        land = Path('_site/guides/land-sale-specific-performance.html').read_text()
        self.assertIn('attached hereto and marked Annexures A and B', land)
        park = Path('_site/guides/taxi-park-eviction-plaint.html').read_text()
        self.assertIn('UGX 200,000,000', park)
        arrest = Path('_site/guides/wrongful-arrest-plaint.html').read_text()
        for phrase in ('UGX 32,188,000', '7 April 2021', '8 April 2021', 'attached hereto and marked Annexure J', '[amount to be verified]'):
            self.assertIn(phrase, arrest)
        self.assertIn('../templates/wrongful-arrest-plaint.json', arrest)
        self.assertIn('../pdf/wrongful-arrest-plaint.pdf', arrest)
        utility = Path('_site/guides/utility-billing-detention-plaint.html').read_text()
        self.assertIn('UGX 18,000,000', utility)
        self.assertIn('UGX 2,700,000', utility)
        self.assertNotIn('About this example', utility)

if __name__ == '__main__':
    unittest.main()
