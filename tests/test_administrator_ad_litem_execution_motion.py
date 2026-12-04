import subprocess
import sys
import unittest

from civil_pleadings.administrator_ad_litem_execution_motion import SECTIONS, EXAMPLE
from civil_pleadings.catalog import TEMPLATES


class AdministratorAdLitemExecutionMotionTests(unittest.TestCase):
    def test_catalog_registered(self):
        self.assertIn('administrator-ad-litem-execution-motion', TEMPLATES)

    def test_required_content(self):
        joined = '\n'.join(text for _, text, _ in SECTIONS) + '\n' + '\n'.join(text for _, text in EXAMPLE)
        for phrase in ('NOTICE OF MOTION', 'AFFIDAVIT IN SUPPORT', 'SUMMARY OF EVIDENCE',
                       'Letters of Administration Ad Litem', 'substituted', 'judgment',
                       'COMMISSIONER FOR OATHS'):
            self.assertIn(phrase, joined)

    def test_ordering_motion_before_affidavit(self):
        headings = [heading for heading, _, _ in SECTIONS]
        self.assertLess(headings.index('Motion caption'), headings.index('Affidavit caption'))

    def test_anonymized(self):
        joined = '\n'.join(text for _, text, _ in SECTIONS) + '\n' + '\n'.join(text for _, text in EXAMPLE)
        for name in ('KABERAHO', 'KENGULE', 'TURYASINGURA', 'SIIMA', 'Ntungamo',
                     'MALLION', '37 OF 2023'):
            self.assertNotIn(name, joined)

    def test_site_and_pdf(self):
        subprocess.run([sys.executable, 'scripts/build_site.py'], check=True)


if __name__ == '__main__':
    unittest.main()
