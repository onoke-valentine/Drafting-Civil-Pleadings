import subprocess
import sys
import unittest
from pathlib import Path

from civil_pleadings.examples import example_values
from civil_pleadings.templates import get_template, render
from civil_pleadings.wrongful_arrest import EXAMPLE, EVIDENCE_EXAMPLE


class WrongfulArrestEvidenceTests(unittest.TestCase):
    def test_companion_documents_and_particulars(self):
        plaint = '\n'.join(text for _, text in EXAMPLE)
        evidence = '\n'.join(text for _, text in EVIDENCE_EXAMPLE)
        for text in (plaint, evidence):
            self.assertIn("CHIEF MAGISTRATE'S COURT", text)
            self.assertIn('YYYY BANK LTD', text)
        self.assertIn('Annexures C and D', plaint)
        for label in 'ABEFGHIJ':
            self.assertIn('Annexure ' + label, plaint)
        for part in ('LIST OF WITNESSES', '[Witness 1]', '[Witness 2]', 'LIST OF DOCUMENTS', 'undertaking', 'Payment receipts', 'Police bond', 'LIST OF AUTHORITIES'):
            self.assertIn(part, evidence)
        for slug, other in (('wrongful-arrest-plaint', 'wrongful-arrest-evidence'), ('wrongful-arrest-evidence', 'wrongful-arrest-plaint')):
            self.assertEqual(get_template(slug)['related_documents'], [other])
            self.assertNotIn('{{', render(slug, example_values(slug)))

    def test_site_links_and_companion_examples(self):
        subprocess.run([sys.executable, 'scripts/build_site.py'], check=True)
        for slug, other in (('wrongful-arrest-plaint', 'wrongful-arrest-evidence'), ('wrongful-arrest-evidence', 'wrongful-arrest-plaint')):
            page = Path('_site/guides', slug + '.html').read_text()
            for text in (other + '.html', '../templates/' + other + '.json', '../pdf/' + other + '.pdf', 'SUMMARY OF EVIDENCE', 'LIST OF WITNESSES', '17 March 2021'):
                self.assertIn(text, page)
