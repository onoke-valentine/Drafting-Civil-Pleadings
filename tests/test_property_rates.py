import unittest
from civil_pleadings.templates import get_template, render
from civil_pleadings.examples import example_values
from civil_pleadings.property_rates import EXAMPLE

class PropertyRatesTest(unittest.TestCase):
    def test_render_and_annexures(self):
        slug = 'property-rates-recovery-plaint'
        self.assertGreaterEqual(len(get_template(slug)['sections']), 6)
        self.assertNotIn('{{', render(slug, example_values(slug)))
        text = ' '.join(part for _, part in EXAMPLE)
        self.assertIn('Annexure A', text)
        self.assertIn('Annexure AA', text)
        self.assertIn('UGX 58,064,294', text)

    def test_evidence_companion_is_consistent_and_published(self):
        from pathlib import Path
        import subprocess
        import sys
        from civil_pleadings.property_rates import EVIDENCE_EXAMPLE
        plaint = get_template('property-rates-recovery-plaint')
        evidence = get_template('property-rates-evidence')
        self.assertEqual(plaint['related_documents'], ['property-rates-evidence'])
        self.assertEqual(evidence['related_documents'], ['property-rates-recovery-plaint'])
        body = '\n'.join(part for _, part in EVIDENCE_EXAMPLE)
        for phrase in ('UGX 58,064,294', 'LIST OF DOCUMENTS', 'Valuation extract', 'Notice of intention to sue', 'LIST OF WITNESSES', 'LIST OF AUTHORITIES'):
            self.assertIn(phrase, body)
        subprocess.run([sys.executable, 'scripts/build_site.py'], check=True)
        for slug, other in [('property-rates-recovery-plaint', 'property-rates-evidence'), ('property-rates-evidence', 'property-rates-recovery-plaint')]:
            page = Path('_site/guides', slug + '.html').read_text()
            self.assertIn(other + '.html', page)
            self.assertIn('../templates/' + other + '.json', page)
            self.assertIn('../pdf/' + other + '.pdf', page)
            self.assertIn('SUMMARY OF EVIDENCE', page)
            self.assertIn('UGX 58,064,294', page)
            self.assertIn('LIST OF DOCUMENTS', page)
