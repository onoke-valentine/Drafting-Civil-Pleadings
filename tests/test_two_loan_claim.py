import subprocess
import sys
import unittest
from pathlib import Path
from civil_pleadings.two_loan_claim import PLAINT_EXAMPLE, AFFIDAVIT_EXAMPLE, EVIDENCE_EXAMPLE
from civil_pleadings.templates import get_template, render
from civil_pleadings.examples import example_values


class TwoLoanTests(unittest.TestCase):
    def test_claim_and_affidavit_preserve_particulars(self):
        plaint = '\n'.join(body for _, body in PLAINT_EXAMPLE)
        affidavit = '\n'.join(body for _, body in AFFIDAVIT_EXAMPLE)
        for body in (plaint, affidavit):
            for phrase in ('12 November 2018', '19 November 2018', 'UGX 20,000,000', 'UGX 10,000,000', 'UGX 30,000,000', 'UGX 21,500,000', 'Annexure A', 'Annexure B', 'Annexure C'):
                self.assertIn(phrase, body)
            self.assertNotIn('dishonoured', body)
        self.assertIn('Annexure D', plaint)
        self.assertIn('I verily believe', affidavit)
        self.assertIn('COMMISSIONER FOR OATHS', affidavit)
        for slug, other in [('two-loan-summary-plaint', 'two-loan-verifying-affidavit'), ('two-loan-verifying-affidavit', 'two-loan-summary-plaint')]:
            self.assertEqual(set(get_template(slug)['related_documents']), {other, 'two-loan-evidence'})
            self.assertNotIn('{{', render(slug, example_values(slug)))

    def test_site_has_both_worked_documents(self):
        subprocess.run([sys.executable, 'scripts/build_site.py'], check=True)
        for slug, other in [('two-loan-summary-plaint', 'two-loan-verifying-affidavit'), ('two-loan-verifying-affidavit', 'two-loan-summary-plaint')]:
            page = Path('_site/guides', slug + '.html').read_text()
            for phrase in (other + '.html', '../templates/' + other + '.json', '../pdf/' + other + '.pdf', 'AFFIDAVIT VERIFYING SUMMARY SUIT PLAINT', 'UGX 21,500,000', 'Annexure D'):
                self.assertIn(phrase, page)

    def test_evidence_and_three_way_links(self):
        slugs = {'two-loan-summary-plaint', 'two-loan-verifying-affidavit', 'two-loan-evidence'}
        body = '\n'.join(text for _, text in EVIDENCE_EXAMPLE)
        for phrase in ('UGX 30,000,000', 'LIST OF WITNESSES', 'LIST OF DOCUMENTS', 'annexures to the affidavit', 'LIST OF AUTHORITIES'):
            self.assertIn(phrase, body)
        for slug in slugs:
            self.assertEqual(set(get_template(slug)['related_documents']), slugs - {slug})
            self.assertNotIn('{{', render(slug, example_values(slug)))
        subprocess.run([sys.executable, 'scripts/build_site.py'], check=True)
        for slug in slugs:
            page = Path('_site/guides', slug + '.html').read_text()
            for other in slugs - {slug}:
                for link in (other + '.html', '../templates/' + other + '.json', '../pdf/' + other + '.pdf'):
                    self.assertIn(link, page)
            for phrase in ('SUMMARY OF EVIDENCE', 'AFFIDAVIT VERIFYING SUMMARY SUIT PLAINT', 'LIST OF WITNESSES', 'UGX 30,000,000'):
                self.assertIn(phrase, page)
