import subprocess
import sys
import unittest

from civil_pleadings.catalog import TEMPLATES
import civil_pleadings.taxation_bill_of_costs_submissions as tbcs
import civil_pleadings.small_claims_demand_notice as scdn
import civil_pleadings.change_of_advocates_notice as coan
import civil_pleadings.summary_suit_set_aside_summons as ssas
import civil_pleadings.contempt_court_motion as ccm
import civil_pleadings.election_petition_po_submissions_respondent as ep_resp
import civil_pleadings.election_petition_po_submissions_petitioner as ep_pet
import civil_pleadings.execution_application_decree as ead
import civil_pleadings.execution_show_cause_notice as escn
import civil_pleadings.taxation_hearing_notice as thn

BATCH = [
    ('taxation-bill-of-costs-submissions', tbcs,
     ['SUBMISSIONS IN SUPPORT', 'Rule 9', 'VAT', 'DISBURSEMENTS', 'taxed and allowed as presented'],
     ['IRAQI', '8,711,096', '10,888,870', '4,037,593,166', '727,023,450', '4,767,301,617',
      'Byenkya', 'Spear House', '0023 OF 2026']),
    ('small-claims-demand-notice', scdn,
     ['NOTICE OF DEMAND', 'fourteen (14) days', 'CLAIMANT', 'DEFENDANT'],
     ['KINTU', 'TAMALE', '0746413190', '0772617865', '0756271148', 'Kasanje', '5,750,000']),
    ('change-of-advocates-notice', coan,
     ['NOTICE OF CHANGE OF ADVOCATES', 'take over from', 'To be served on'],
     ['MABIRIZI', 'TUMUSIIME', 'BAINGANA', 'AHUMUZA', 'Ssemwanga', 'Monalisa']),
    ('summary-suit-set-aside-summons', ssas,
     ['AMENDED CHAMBER SUMMONS', 'EX PARTE Judgment and Decree', 'Order 36 rule 11', 'LET ALL PARTIES'],
     ['MABIRIZI', 'TUMUSIIME', '039 OF 2026', 'BAINGANA']),
    ('contempt-court-motion', ccm,
     ['NOTICE OF MOTION', 'contempt', 'to show cause', 'AFFIDAVIT IN SUPPORT'],
     ['AWAL', 'ENGOLA', 'Punu', 'Langele', 'Oyam', 'Ayena', 'Bygon']),
    ('election-petition-po-submissions-respondent', ep_resp,
     ['PRELIMINARY POINT OF LAW', 'premature', 'Byakatonda', 'Makula'],
     ['KANAKULYA', 'NSUBUGA', 'BUGABO', 'Katabi']),
    ('election-petition-po-submissions-petitioner', ep_pet,
     ['PRELIMINARY POINT OF LAW', 'gazetting', 'expressum facit cessare tacitum', 'Wembabazi'],
     ['KANAKULYA', 'NSUBUGA', 'BUGABO', 'Katabi']),
    ('execution-application-decree', ead,
     ['APPLICATION FOR EXECUTION', 'DATE OF DECREE', 'MODE IN WHICH THE ASSISTANCE OF THE COURT IS REQUIRED'],
     ['KALYEMENYA', 'KERESIPO', 'SSALI', 'Jingo', 'Ssempijja', '18,500,000', '5,246,000']),
    ('execution-show-cause-notice', escn,
     ['NOTICE TO SHOW CAUSE', 'ORDER XXII RULE 19', 'MAGISTRATE GRADE I'],
     ['KALYEMENYA', 'KERESIPO', 'SSALI', 'Jingo', 'Ssempijja']),
    ('taxation-hearing-notice', thn,
     ['TAXATION HEARING NOTICE', 'Find Case with Security Code', 'taxed in your absence'],
     ['MABIRIZI', 'TUMUSIIME', 'ENT-00-CV-TA-0028-2026']),
]


def joined(module):
    return ('\n'.join(text for _, text, _ in module.SECTIONS) + '\n'
            + '\n'.join(text for _, text in module.EXAMPLE))


class DriveBatch01Tests(unittest.TestCase):
    def test_all_registered(self):
        for slug, _, _, _ in BATCH:
            self.assertIn(slug, TEMPLATES, slug)

    def test_required_content(self):
        for slug, module, phrases, _ in BATCH:
            text = joined(module)
            for phrase in phrases:
                self.assertIn(phrase, text, (slug, phrase))

    def test_caption_first(self):
        for slug, module, _, _ in BATCH:
            headings = [heading for heading, _, _ in module.SECTIONS]
            self.assertIn(headings[0], {'Caption', 'Motion caption'}, slug)

    def test_anonymized(self):
        for slug, module, _, banned in BATCH:
            text = joined(module)
            for name in banned:
                self.assertNotIn(name, text, (slug, name))

    def test_site_builds(self):
        subprocess.run([sys.executable, 'scripts/build_site.py'], check=True)


if __name__ == '__main__':
    unittest.main()
