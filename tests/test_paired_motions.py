import subprocess
import sys
import unittest
from pathlib import Path

from civil_pleadings.motions import PAIRS
from civil_pleadings.templates import get_template, render
from civil_pleadings.examples import example_values


class PairedApplicationsTest(unittest.TestCase):
    def test_forms_and_pairs(self):
        for motion, affidavit in (
            ('substituted-service-motion', 'failed-service-affidavit'),
            ('leave-defend-motion', 'leave-defend-affidavit'),
            ('set-aside-motion', 'set-aside-affidavit'),
            ('reinstatement-motion', 'reinstatement-affidavit'),
        ):
            with self.subTest(motion=motion):
                m = render(motion, example_values(motion))
                a = render(affidavit, example_values(affidavit))
                heading = 'CHAMBER SUMMONS (EX PARTE)' if motion == 'substituted-service-motion' else 'NOTICE OF MOTION'
                self.assertIn(heading, m)
                self.assertIn('MISCELLANEOUS APPLICATION NO.', m)
                self.assertIn('ARISING FROM', m)
                self.assertIn('grounds of this application', m)
                self.assertIn('AFFIDAVIT IN SUPPORT OF APPLICATION', a)
                self.assertIn('COMMISSIONER FOR OATHS', a)
                self.assertEqual(PAIRS[motion], affidavit)
                self.assertEqual(PAIRS[affidavit], motion)
                self.assertEqual(get_template(motion)['related_documents'], [affidavit])
                self.assertEqual(get_template(affidavit)['related_documents'], [motion])
                self.assertNotIn('MOTION TO SET ASIDE', m)

    def test_case_specific_detail_and_annexures(self):
        set_aside = render('set-aside-affidavit', example_values('set-aside-affidavit'))
        for phrase in ('not served', 'advertisement', 'marked Annexure A', 'marked Annexure B', 'court record'):
            self.assertIn(phrase, set_aside)
        reinstatement = render('reinstatement-affidavit', example_values('reinstatement-affidavit'))
        for phrase in ('personal conduct', 'clerk', 'diary', 'did not attend', 'dismissed', 'in good faith'):
            self.assertIn(phrase, reinstatement)
        failed = render('failed-service-affidavit', example_values('failed-service-affidavit'))
        self.assertIn('20 March and 22 March', failed)
        self.assertIn('neighbour', failed)

    def test_site_contains_both_documents_and_links(self):
        subprocess.run([sys.executable, 'scripts/build_site.py'], check=True)
        for slug, other in PAIRS.items():
            page = Path('_site/guides', slug + '.html').read_text()
            self.assertIn('class="paired-document"', page)
            self.assertIn(other + '.html', page)
            self.assertIn('../templates/' + other + '.json', page)
            self.assertIn('AFFIDAVIT IN SUPPORT OF APPLICATION', page)
            self.assertTrue('NOTICE OF MOTION' in page or 'CHAMBER SUMMONS (EX PARTE)' in page)
