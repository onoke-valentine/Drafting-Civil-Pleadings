import subprocess
import sys
import unittest

from civil_pleadings.execution_stay_reply_affidavit import SECTIONS, EXAMPLE
from civil_pleadings.catalog import TEMPLATES


class ExecutionStayReplyAffidavitTests(unittest.TestCase):
    def test_catalog_registered(self):
        self.assertIn('execution-stay-reply-affidavit', TEMPLATES)

    def test_required_content(self):
        joined = '\n'.join(text for _, text, _ in SECTIONS) + '\n' + '\n'.join(text for _, text in EXAMPLE)
        for phrase in ('AFFIDAVIT IN REPLY', 'SUMMARY OF EVIDENCE', 'preliminary objection',
                       'duly and effectively served', 'guarantee', 'costs of the application',
                       'COMMISSIONER FOR OATHS'):
            self.assertIn(phrase, joined)

    def test_ordering_caption_before_affidavit(self):
        headings = [heading for heading, _, _ in SECTIONS]
        self.assertLess(headings.index('Caption'), headings.index('Introduction'))
        self.assertLess(headings.index('Prayers'), headings.index('Jurat'))

    def test_anonymized(self):
        joined = '\n'.join(text for _, text, _ in SECTIONS) + '\n' + '\n'.join(text for _, text in EXAMPLE)
        for name in ('TAREMWA', 'EBO SACCO', 'EBO', 'NAREBA', 'ETHERO', 'ABENAITWE',
                     'BWIZIBWERA', 'AHIMBISIBWE', 'IBANDA', 'ROGERS', 'EMMANUEL',
                     '0092 OF 2019'):
            self.assertNotIn(name, joined)

    def test_site_and_pdf(self):
        subprocess.run([sys.executable, 'scripts/build_site.py'], check=True)


if __name__ == '__main__':
    unittest.main()
