"""Batch #11: corpus-derived civil worked formats (part02 checkpoints)."""
import json
import subprocess
import sys
import unittest
from pathlib import Path

from civil_pleadings.catalog import TEMPLATES
from civil_pleadings.examples import example_values
from civil_pleadings.templates import get_template, render
import civil_pleadings.worked_notice_of_motion_extract_summary_suit_summons as notice_of_motion_extract_summary_suit_summons
import civil_pleadings.worked_summary_plaint_study_leave_bonding_refund as summary_plaint_study_leave_bonding_refund
import civil_pleadings.worked_election_petition_strike_out_submissions_no_jurisdiction as election_petition_strike_out_submissions_no_jurisdiction
import civil_pleadings.worked_affidavit_in_rejoinder_election_petition_service as affidavit_in_rejoinder_election_petition_service
import civil_pleadings.worked_application_add_parties_land_sale as application_add_parties_land_sale
import civil_pleadings.worked_company_single_director_meeting as company_single_director_meeting
import civil_pleadings.worked_company_single_member_meeting as company_single_member_meeting
import civil_pleadings.worked_reply_to_counterclaim_loan_mukono as reply_to_counterclaim_loan_mukono
import civil_pleadings.worked_reply_to_counterclaim_land_amalgamation as reply_to_counterclaim_land_amalgamation
import civil_pleadings.worked_notice_of_motion_mobile_money_wrong_number as notice_of_motion_mobile_money_wrong_number
import civil_pleadings.worked_application_leave_to_defend_summary_suit as application_leave_to_defend_summary_suit
import civil_pleadings.worked_notice_of_motion_mobile_money_fraud_release as notice_of_motion_mobile_money_fraud_release
import civil_pleadings.worked_opposition_stay_execution_power_of_attorney as opposition_stay_execution_power_of_attorney
import civil_pleadings.worked_affidavit_in_rejoinder_ex_parte_land_estate as affidavit_in_rejoinder_ex_parte_land_estate
import civil_pleadings.worked_affidavit_in_rejoinder_election_petition_late_affidavits as affidavit_in_rejoinder_election_petition_late_affidavits
import civil_pleadings.worked_written_submissions_election_petition_no_cause as written_submissions_election_petition_no_cause
import civil_pleadings.worked_affidavit_in_reply_workmens_compensation_third_party as affidavit_in_reply_workmens_compensation_third_party
import civil_pleadings.worked_index_of_authorities_judicial_review_public_acquisition as index_of_authorities_judicial_review_public_acquisition
import civil_pleadings.worked_submissions_judicial_review_public_acquisition as submissions_judicial_review_public_acquisition
import civil_pleadings.worked_notice_of_motion_adolescent_srh_consent as notice_of_motion_adolescent_srh_consent
import civil_pleadings.worked_witness_statement_estate_land_fraud as witness_statement_estate_land_fraud
import civil_pleadings.worked_witness_statement_land_trespass_mediation as witness_statement_land_trespass_mediation

# Private names and identifiers as they appear in the source filings; none may
# appear in the anonymised modules or guides.
BANNED = ['OPEDUN', 'Opedun', 'LWIZA', 'Lwiza', 'UHURU', 'KATABU', 'Katabu', 'Tebyasa', 'TEBYASA',
          'Nambi Tower', 'KITAWULUZI', 'SWIMPO', 'BULIME', 'Sururu', 'SURURU', 'ENERGOPROJEKT',
          'NISKOGRADNJA', 'SANLAM', 'ALLIANZ', 'ABDUBACHOU', 'CEHURD', 'CENTER FOR HEALTH HUMAN RIGHTS',
          'CENTRE FOR WOMEN JUSTICE', 'NAKIGALALA', 'KANSIRI', 'BUSIRO BLOCK', 'MADHVANI', 'MULJIBHAI',
          'Kiweewa', 'NAKALAALI', 'SEBIRUMBI', 'NAWANGO', 'JJUNJU', 'MUGABA', 'Mugaba', 'KATUSIIME',
          'Patel', 'Yasin', 'Livingstone', 'Glenz', 'Arcadia', 'Unic Un Oil', 'SATELLITE BEACH',
          'MUKONO INTERNATIONAL SATELLITE', 'Lutwama', 'LUTWAMA', 'STELLA MARIS', 'Mwebesa', 'MWEBESA',
          'Marques', 'MARQUES', 'KIWANUKA', 'Kiwanuka', 'Ofoyworth', 'HILAL', 'ALIP', 'Alip',
          'Standard Chartered', 'Nabbale', 'NABBALE', 'Kabogyi', 'SSEKANJAKO', 'Namubiru', 'NAMUBIRU',
          'AWOR', 'HUT8', '0784523643', 'CF880241004HRF', 'NAKALYANGO', 'KAFEERO']

BATCH = [
    ('notice-of-motion-extract-summary-suit-summons', notice_of_motion_extract_summary_suit_summons,
     ['set aside', 'reinstate', 'Summons on a Summary Suit']),
    ('summary-plaint-study-leave-bonding-refund', summary_plaint_study_leave_bonding_refund,
     ['study leave', 'money had and received', 'bond']),
    ('election-petition-strike-out-submissions-no-jurisdiction', election_petition_strike_out_submissions_no_jurisdiction,
     ['jurisdiction', 'substituted service', 'Rwabuganda']),
    ('affidavit-in-rejoinder-election-petition-service', affidavit_in_rejoinder_election_petition_service,
     ['substituted service', 'enlarge, extend', 'ECCMIS']),
    ('application-add-parties-land-sale', application_add_parties_land_sale,
     ['Order 1 rule 10(2)', 'Order 6 rule 19', 'necessary parties']),
    ('company-single-director-meeting', company_single_director_meeting,
     ['138(1)', 'Uganda Registration Services Bureau', "SINGLE DIRECTOR"]),
    ('company-single-member-meeting', company_single_member_meeting,
     ['Uganda Registration Services Bureau', 'SINGLE MEMBER']),
    ('reply-to-counterclaim-loan-mukono', reply_to_counterclaim_loan_mukono,
     ['approbate', 'strict proof', 'Counterclaim']),
    ('reply-to-counterclaim-land-amalgamation', reply_to_counterclaim_land_amalgamation,
     ['Letter of Administration', 'bonafide purchaser', 'amalgamation']),
    ('notice-of-motion-mobile-money-wrong-number', notice_of_motion_mobile_money_wrong_number,
     ['wrong', 'attachment', 'warrant of attachment']),
    ('application-leave-to-defend-summary-suit', application_leave_to_defend_summary_suit,
     ['leave to appear and defend', 'triable', 'WhatsApp']),
    ('notice-of-motion-mobile-money-fraud-release', notice_of_motion_mobile_money_fraud_release,
     ['295,000', 'EX PARTE', 'Order 52']),
    ('opposition-stay-execution-power-of-attorney', opposition_stay_execution_power_of_attorney,
     ['MacFoy', 'power of attorney', 'STAY OF EXECUTION']),
    ('affidavit-in-rejoinder-ex-parte-land-estate', affidavit_in_rejoinder_ex_parte_land_estate,
     ['Powers of Attorney', 'ex parte judgment', 'Annexure']),
    ('affidavit-in-rejoinder-election-petition-late-affidavits', affidavit_in_rejoinder_election_petition_late_affidavits,
     ['leave', 'answers', 'Election']),
    ('written-submissions-election-petition-no-cause', written_submissions_election_petition_no_cause,
     ['Mithilesh', 'cause of action', 'Illiterates']),
    ('affidavit-in-reply-workmens-compensation-third-party', affidavit_in_reply_workmens_compensation_third_party,
     ['550,000', 'permanent total incapacity', 'Workmen']),
    ('index-of-authorities-judicial-review-public-acquisition', index_of_authorities_judicial_review_public_acquisition,
     ['Wednesbury', 'Millennium Tiles', 'Balondemu']),
    ('submissions-judicial-review-public-acquisition', submissions_judicial_review_public_acquisition,
     ['certiorari', 'Article 119(3)', 'Article 128(3)']),
    ('notice-of-motion-adolescent-srh-consent', notice_of_motion_adolescent_srh_consent,
     ['emancipated', 'ARTICLE 50', 'Ministry of Health']),
    ('witness-statement-estate-land-fraud', witness_statement_estate_land_fraud,
     ['Intensive Care Unit', 'letters of administration', 'fraud']),
    ('witness-statement-land-trespass-mediation', witness_statement_land_trespass_mediation,
     ['threatening violence', 'decimals', 'Criminal Case']),
]


def joined(module):
    return ('\n'.join(text for _, text, _ in module.SECTIONS) + '\n'
            + '\n'.join(text for _, text in module.EXAMPLE))


class DriveBatch11Tests(unittest.TestCase):
    def test_all_registered(self):
        for slug, _, _ in BATCH:
            self.assertIn(slug, TEMPLATES, slug)

    def test_required_content(self):
        for slug, module, required in BATCH:
            text = joined(module)
            for phrase in required:
                self.assertIn(phrase, text, (slug, phrase))

    def test_anonymized(self):
        for slug, module, _ in BATCH:
            text = joined(module)
            for name in BANNED:
                self.assertNotIn(name, text, (slug, name))

    def test_guides_anonymized(self):
        for slug, _, _ in BATCH:
            guide = Path('docs', 'guides', slug + '.md').read_text(encoding='utf-8')
            for name in BANNED:
                self.assertNotIn(name, guide, (slug, name))

    def test_example_has_aaaa(self):
        for slug, module, _ in BATCH:
            example_text = '\n'.join(text for _, text in module.EXAMPLE)
            self.assertIn('AAAA', example_text, slug)

    def test_caption_not_empty(self):
        for slug, module, _ in BATCH:
            self.assertTrue(module.SECTIONS[0][1].strip(), slug)

    def test_guides_present_and_linked(self):
        index = Path('docs', 'index.md').read_text(encoding='utf-8')
        for slug, _, _ in BATCH:
            self.assertTrue(Path('docs', 'guides', slug + '.md').exists(), slug)
            self.assertIn(f'guides/{slug}.md', index, slug)

    def test_templates_json_in_sync(self):
        for slug, _, _ in BATCH:
            self.assertEqual(get_template(slug),
                             json.loads(Path('docs', 'templates', slug + '.json').read_text(encoding='utf-8')))

    def test_example_renders_clean(self):
        for slug, _, _ in BATCH:
            self.assertNotIn('{{', render(slug, example_values(slug)))

    def test_site_builds(self):
        subprocess.run([sys.executable, 'scripts/build_site.py'], check=True)
        for slug, _, _ in BATCH:
            self.assertTrue(Path('_site', 'guides', slug + '.html').exists(), slug)
            self.assertTrue(Path('_site', 'pdf', slug + '.pdf').exists(), slug)
            self.assertTrue(Path('_site', 'templates', slug + '.json').exists(), slug)


if __name__ == '__main__':
    unittest.main()
