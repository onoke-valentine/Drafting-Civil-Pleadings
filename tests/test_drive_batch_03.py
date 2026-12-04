import json
import subprocess
import sys
import unittest
from pathlib import Path

from civil_pleadings.catalog import TEMPLATES
from civil_pleadings.examples import example_values
from civil_pleadings.templates import get_template, render
import civil_pleadings.consent_judgment_execution_application as cjea
import civil_pleadings.small_claims_execution_application as scea
import civil_pleadings.arrest_warrant_execution as arrest_warrant_execution
import civil_pleadings.arrest_warrant_renewal_application as arrest_warrant_renewal_application
import civil_pleadings.bailiff_recommendation_letter as bailiff_recommendation_letter
import civil_pleadings.garnishee_reply_affidavit_insolvency as garnishee_reply_affidavit_insolvency
import civil_pleadings.insolvency_liquidation_petition as insolvency_liquidation_petition
import civil_pleadings.show_cause_government_objection_submissions as show_cause_government_objection_submissions
import civil_pleadings.show_cause_reply_submissions_applicant as show_cause_reply_submissions_applicant
import civil_pleadings.representative_action_chamber_summons as representative_action_chamber_summons
import civil_pleadings.representative_action_supporting_affidavit as representative_action_supporting_affidavit
import civil_pleadings.motor_vehicle_declaration_transfer as motor_vehicle_declaration_transfer
import civil_pleadings.trial_bundle_document_list as trial_bundle_document_list

BATCH = [
    ('arrest-warrant-execution', arrest_warrant_execution,
     ['WARRANT OF ARREST IN EXECUTION', 'WARRANT OF ARREST IN EXECUTION\n(Order 22 rule 35 of the Civil Procedure Rules)', 'Uganda Police Force'],
     ['MUGERWA', 'MUHAME', 'MUBANGIZI', 'Soar Advocates', 'Lead Auctioneers', 'Makindye']),
    ('arrest-warrant-renewal-application', arrest_warrant_renewal_application,
     ['APPLICATION FOR RENEWAL OF WARRANT OF ARREST IN EXECUTION', 'expired warrant', 'BAILIFF OF THE COURT'],
     ['BYOBONA', 'YAHAYA', 'ABDUL SENTARO', 'TUMWINE', 'LRV7429', 'Isingiro Block 6']),
    ('bailiff-recommendation-letter', bailiff_recommendation_letter,
     ['RECOMMENDATION OF COURT BAILIFF', 'licence', 'Any assistance rendered'],
     ['Lead Auctioneers', 'MUBANGIZI', 'Bukoto Street', 'Soar Advocates', 'Munagira']),
    ('garnishee-reply-affidavit-insolvency', garnishee_reply_affidavit_insolvency,
     ['AFFIDAVIT IN REPLY', 'decretal amount', 'insolvency', 'compromise'],
     ['WANSA', 'ROKO', 'Stanbic', 'Newmark', 'Mark Koehler', 'Wandera', 'Kampala Cement', 'Roko Road', 'Ntinde', 'Nakawa']),
    ('insolvency-liquidation-petition', insolvency_liquidation_petition,
     ['PETITION FOR LIQUIDATION', 'statutory demand', 'unable to pay its debts', 'section 92'],
     ['KAMPALA CEMENT', 'ROKO', 'Nambale', 'Roko Road', 'Stanbic', 'Wansa', 'Sukhminder', 'Kantuuma']),
    ('show-cause-government-objection-submissions', show_cause_government_objection_submissions,
     ['NOTICE TO SHOW CAUSE', 'Government Proceedings Act', 'Nampogo Robert', 'Administrative Circular No. 3 of 2026', 'consolidated fund'],
     ['KISAKIRABO', 'Opthalmic', 'Lawbridge', 'Jinja', 'Stanbic', '90330005729504', 'Lawbridge advocates']),
    ('show-cause-reply-submissions-applicant', show_cause_reply_submissions_applicant,
     ['APPLICANT’S SUBMISSIONS IN REPLY', 'Order 36', 'garnishee absolute', 'UGX'],
     ['KISAKIRABO', 'Opthalmic', 'Lawbridge', 'Jinja', 'Stanbic', '90330005729504', 'Mukanza']),
    ('representative-action-chamber-summons', representative_action_chamber_summons,
     ['REPRESENTATIVE ACTION', 'Order 1 rule 8', 'same relief', 'CHAMBER SUMMONS'],
     ['LINKAGES', 'AUMA', 'OKWERA', 'Fresh Foods', 'Awere Road', 'Lajago', 'Katatyer', 'Kunihira', 'Aijoa']),
    ('representative-action-supporting-affidavit', representative_action_supporting_affidavit,
     ['AFFIDAVIT IN SUPPORT OF CHAMBER SUMMONS', 'authorised', 'same cause of action', 'representative'],
     ['LINKAGES', 'AUMA', 'OKWERA', 'Fresh Foods', 'Awere Road', 'Lajago', 'Katatyer', 'Kunihira', 'Komakech']),
    ('motor-vehicle-declaration-transfer', motor_vehicle_declaration_transfer,
     ['NOTICE OF MOTION', 'beneficial owner', 'transfer and register', 'Chief Licensing Officer'],
     ['BWOYE', 'BAGUMA', 'SIMBWA', 'BAMUGYE', 'Entebbe', 'William Street', 'Get-in House', 'Toyota Corolla', 'E-AE100']),
    ('trial-bundle-document-list', trial_bundle_document_list,
     ['TRIAL BUNDLE', 'MARKED EXHIBIT', 'PAGE NUMBER', 'not evidence by itself'],
     ['LAMUNU', 'ONYWAL', 'Labongo', 'Modern Agro', 'Legand', 'Odongo', 'Legal Aid Project', 'Amuru']),
    ('consent-judgment-execution-application', cjea,
     ['APPLICATION FOR EXECUTION OF CONSENT JUDGMENT', 'DATE OF CONSENT JUDGMENT/ORDER', 'Arrest and Detention', 'BY CONSENT OF both parties'],
     ['MUZAFARU', 'MUTAGUBYA', 'LWASAMPIJJA', 'Makindye', 'Alba Advocates', '38,000,000', '35,000,000', '109 of 2024', '25/02/2026']),
    ('small-claims-execution-application', scea,
     ['APPLICATION FOR EXECUTION OF DECREE', 'Order 22 rule 8', 'SMALL CLAIMS PROCEDURE', 'arrest and detention in civil prison', 'decree-holder'],
     ['MAKUMBI', 'BOGERE', '0026 of 2025', 'Nakhumi']),
]


def joined(module):
    return ('\n'.join(text for _, text, _ in module.SECTIONS) + '\n'
            + '\n'.join(text for _, text in module.EXAMPLE))


class DriveBatch03Tests(unittest.TestCase):
    def test_all_registered(self):
        for slug, _, _, _ in BATCH:
            self.assertIn(slug, TEMPLATES, slug)

    def test_required_content(self):
        for slug, module, phrases, _ in BATCH:
            text = joined(module)
            for phrase in phrases:
                self.assertIn(phrase, text, (slug, phrase))

    def test_caption_first(self):
        allowed = {'Caption', 'Reference and addressee'}
        for slug, module, _, _ in BATCH:
            headings = [heading for heading, _, _ in module.SECTIONS]
            self.assertIn(headings[0], allowed, slug)

    def test_anonymized(self):
        for slug, module, _, banned in BATCH:
            text = joined(module)
            for name in banned:
                self.assertNotIn(name, text, (slug, name))

    def test_templates_json_in_sync(self):
        for slug, _, _, _ in BATCH:
            self.assertEqual(get_template(slug),
                             json.loads(Path('docs', 'templates', slug + '.json').read_text(encoding='utf-8')))

    def test_example_renders_clean(self):
        for slug, _, _, _ in BATCH:
            self.assertNotIn('{{', render(slug, example_values(slug)))

    def test_site_builds(self):
        subprocess.run([sys.executable, 'scripts/build_site.py'], check=True)


if __name__ == '__main__':
    unittest.main()
