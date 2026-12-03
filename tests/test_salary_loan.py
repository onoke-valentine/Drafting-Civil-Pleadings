import subprocess
import sys
import unittest
from pathlib import Path

from civil_pleadings.salary_loan import PLAINT_EXAMPLE, AFFIDAVIT_EXAMPLE
from civil_pleadings.templates import get_template, render
from civil_pleadings.examples import example_values


class SalaryLoanTests(unittest.TestCase):
    def test_pair_details_and_undefined_term(self):
        plaint = '\n'.join(text for _, text in PLAINT_EXAMPLE)
        affidavit = '\n'.join(text for _, text in AFFIDAVIT_EXAMPLE)
        for phrase in ('SUMMARY PLAINT', '30 June 2020', 'UGX 30,000,000', '26% per annum', 'UGX 2,040,135', '[facility term]', '[number of instalments]', '3 August 2020', '2 November 2020', 'UGX 30,942,593', '25%', 'Annexure A', 'Annexure B', 'Annexure C'):
            self.assertIn(phrase, plaint)
        for phrase in ('AFFIDAVIT', 'Legal Manager, Litigation', 'no defence', 'SWORN / AFFIRMED', 'COMMISSIONER FOR OATHS'):
            self.assertIn(phrase, affidavit)
        for slug, companion in [('salary-loan-summary-plaint', 'salary-loan-verifying-affidavit'), ('salary-loan-verifying-affidavit', 'salary-loan-summary-plaint')]:
            self.assertEqual(get_template(slug)['related_documents'], [companion])
            self.assertNotIn('{{', render(slug, example_values(slug)))

    def test_site_shows_actual_companions_and_downloads(self):
        subprocess.run([sys.executable, 'scripts/build_site.py'], check=True)
        for slug, companion in [('salary-loan-summary-plaint', 'salary-loan-verifying-affidavit'), ('salary-loan-verifying-affidavit', 'salary-loan-summary-plaint')]:
            page = Path('_site/guides', slug + '.html').read_text()
            for phrase in (companion + '.html', '../templates/' + companion + '.json', '../pdf/' + companion + '.pdf', 'SUMMARY PLAINT', 'COMMISSIONER FOR OATHS', 'UGX 30,942,593', 'Annexure C'):
                self.assertIn(phrase, page)
