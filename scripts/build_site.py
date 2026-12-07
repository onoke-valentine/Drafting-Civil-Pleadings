"""Build a static, document-focused guide site for GitHub Pages."""
import json
import hashlib
import re
import shutil
import sys
from html import escape
from pathlib import Path

import markdown
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root))
from civil_pleadings.examples import example_values
from civil_pleadings.performance_contract import EXAMPLE as PERFORMANCE_EXAMPLE
from civil_pleadings.series_loan import EXAMPLE as SERIES_LOAN_EXAMPLE
from civil_pleadings.garnishee_application import EXAMPLE as GARNISHEE_EXAMPLE
from civil_pleadings.interdiction_injunction import EXAMPLE as INTERDICTION_EXAMPLE
from civil_pleadings.import_clearance_injunction import EXAMPLE as IMPORT_CLEARANCE_EXAMPLE
from civil_pleadings.amend_plaint_application import EXAMPLE as AMEND_PLAINT_EXAMPLE
from civil_pleadings.import_interim_motion import EXAMPLE as IMPORT_INTERIM_EXAMPLE
from civil_pleadings.small_claim_stay import EXAMPLE as SMALL_CLAIM_STAY_EXAMPLE
from civil_pleadings.consent_execution_interim import EXAMPLE as CONSENT_INTERIM_EXAMPLE
from civil_pleadings.appeal_interim_summons import EXAMPLE as APPEAL_INTERIM_EXAMPLE
from civil_pleadings.amend_motion_application import EXAMPLE as AMEND_MOTION_EXAMPLE
from civil_pleadings.execution_service_summons import EXAMPLE as EXECUTION_NOTICE_EXAMPLE
from civil_pleadings.default_execution_stay import EXAMPLE as DEFAULT_EXECUTION_STAY_EXAMPLE
from civil_pleadings.show_cause_substituted_service import EXAMPLE as SHOW_CAUSE_SUBSTITUTED_SERVICE_EXAMPLE
from civil_pleadings.security_costs_chamber_summons import EXAMPLE as SECURITY_COSTS_CHAMBER_SUMMONS_EXAMPLE
from civil_pleadings.leave_to_appeal_motion import EXAMPLE as LEAVE_TO_APPEAL_MOTION_EXAMPLE
from civil_pleadings.reinstatement_motion import EXAMPLE as REINSTATEMENT_MOTION_EXAMPLE
from civil_pleadings.social_media_injunction import EXAMPLE as SOCIAL_MEDIA_INJUNCTION_EXAMPLE
from civil_pleadings.shareholder_derivative_injunction import EXAMPLE as SHAREHOLDER_DERIVATIVE_INJUNCTION_EXAMPLE
from civil_pleadings.set_aside_taxation_motion import EXAMPLE as SET_ASIDE_TAXATION_EXAMPLE
from civil_pleadings.set_aside_ex_parte_motion import EXAMPLE as SET_ASIDE_EX_PARTE_EXAMPLE
from civil_pleadings.enlarge_time_defence_motion import EXAMPLE as ENLARGE_TIME_DEFENCE_EXAMPLE
from civil_pleadings.security_costs_appeal_motion import EXAMPLE as SECURITY_COSTS_APPEAL_MOTION_EXAMPLE
from civil_pleadings.stay_execution_appeal_motion import EXAMPLE as STAY_EXECUTION_APPEAL_MOTION_EXAMPLE
from civil_pleadings.stay_execution_submissions import EXAMPLE as STAY_EXECUTION_SUBMISSIONS_EXAMPLE
from civil_pleadings.substituted_service_submissions import EXAMPLE as SUBSTITUTED_SERVICE_SUBMISSIONS_EXAMPLE
from civil_pleadings.appeal_strike_out_motion import EXAMPLE as APPEAL_STRIKE_OUT_MOTION_EXAMPLE
from civil_pleadings.election_petition_appeal_strike_out_motion import EXAMPLE as ELECTION_PETITION_APPEAL_STRIKE_OUT_MOTION_EXAMPLE
from civil_pleadings.attachment_before_judgment_summons import EXAMPLE as ATTACHMENT_BEFORE_JUDGMENT_SUMMONS_EXAMPLE
from civil_pleadings.arrest_warrant_execution import EXAMPLE as ARREST_WARRANT_EXECUTION_EXAMPLE
from civil_pleadings.arrest_warrant_renewal_application import EXAMPLE as ARREST_WARRANT_RENEWAL_EXAMPLE
from civil_pleadings.bailiff_recommendation_letter import EXAMPLE as BAILIFF_RECOMMENDATION_LETTER_EXAMPLE
from civil_pleadings.garnishee_reply_affidavit_insolvency import EXAMPLE as GARNISHEE_REPLY_AFFIDAVIT_INSOLVENCY_EXAMPLE
from civil_pleadings.insolvency_liquidation_petition import EXAMPLE as INSOLVENCY_LIQUIDATION_PETITION_EXAMPLE
from civil_pleadings.show_cause_government_objection_submissions import EXAMPLE as SHOW_CAUSE_GOVERNMENT_OBJECTION_EXAMPLE
from civil_pleadings.show_cause_reply_submissions_applicant import EXAMPLE as SHOW_CAUSE_REPLY_SUBMISSIONS_APPLICANT_EXAMPLE
from civil_pleadings.representative_action_chamber_summons import EXAMPLE as REPRESENTATIVE_ACTION_CHAMBER_SUMMONS_EXAMPLE
from civil_pleadings.representative_action_supporting_affidavit import EXAMPLE as REPRESENTATIVE_ACTION_SUPPORTING_AFFIDAVIT_EXAMPLE
from civil_pleadings.motor_vehicle_declaration_transfer import EXAMPLE as MOTOR_VEHICLE_DECLARATION_TRANSFER_EXAMPLE
from civil_pleadings.trial_bundle_document_list import EXAMPLE as TRIAL_BUNDLE_DOCUMENT_LIST_EXAMPLE
from civil_pleadings.eviction_order_application import EXAMPLE as EVICTION_ORDER_APPLICATION_EXAMPLE
from civil_pleadings.eviction_notice import EXAMPLE as EVICTION_NOTICE_EXAMPLE
from civil_pleadings.bailiff_return_of_warrant_letter import EXAMPLE as BAILIFF_RETURN_OF_WARRANT_LETTER_EXAMPLE
from civil_pleadings.warrant_of_attachment_sale import EXAMPLE as WARRANT_OF_ATTACHMENT_SALE_EXAMPLE
from civil_pleadings.stay_execution_opposition_submissions import EXAMPLE as STAY_EXECUTION_OPPOSITION_SUBMISSIONS_EXAMPLE
from civil_pleadings.judicial_review_notice_motion import EXAMPLE as JUDICIAL_REVIEW_NOTICE_MOTION_EXAMPLE
from civil_pleadings.human_rights_enforcement_motion import EXAMPLE as HUMAN_RIGHTS_ENFORCEMENT_MOTION_EXAMPLE
from civil_pleadings.caveat_removal_motion import EXAMPLE as CAVEAT_REMOVAL_MOTION_EXAMPLE
from civil_pleadings.vehicle_seizure_release_motion import EXAMPLE as VEHICLE_SEIZURE_RELEASE_MOTION_EXAMPLE
from civil_pleadings.mental_health_adjudication_motion import EXAMPLE as MENTAL_HEALTH_ADJUDICATION_MOTION_EXAMPLE
from civil_pleadings.nira_disclosure_motion import EXAMPLE as NIRA_DISCLOSURE_MOTION_EXAMPLE
from civil_pleadings.distress_for_rent_certificate_motion import EXAMPLE as DISTRESS_FOR_RENT_CERTIFICATE_MOTION_EXAMPLE
from civil_pleadings.tenant_lockout_re_entry_motion import EXAMPLE as TENANT_LOCKOUT_RE_ENTRY_MOTION_EXAMPLE
from civil_pleadings.review_of_decree_motion import EXAMPLE as REVIEW_OF_DECREE_MOTION_EXAMPLE
from civil_pleadings.election_petition_expunge_affidavits_submissions import EXAMPLE as ELECTION_PETITION_EXPUNGE_AFFIDAVITS_SUBMISSIONS_EXAMPLE
from civil_pleadings.administrator_ad_litem_execution_motion import EXAMPLE as ADMINISTRATOR_AD_LITEM_EXECUTION_MOTION_EXAMPLE
from civil_pleadings.execution_stay_reply_affidavit import EXAMPLE as EXECUTION_STAY_REPLY_AFFIDAVIT_EXAMPLE
from civil_pleadings.taxation_bill_of_costs_submissions import EXAMPLE as TAXATION_BILL_OF_COSTS_SUBMISSIONS_EXAMPLE
from civil_pleadings.small_claims_demand_notice import EXAMPLE as SMALL_CLAIMS_DEMAND_NOTICE_EXAMPLE
from civil_pleadings.change_of_advocates_notice import EXAMPLE as CHANGE_OF_ADVOCATES_NOTICE_EXAMPLE
from civil_pleadings.summary_suit_set_aside_summons import EXAMPLE as SUMMARY_SUIT_SET_ASIDE_SUMMONS_EXAMPLE
from civil_pleadings.contempt_court_motion import EXAMPLE as CONTEMPT_COURT_MOTION_EXAMPLE
from civil_pleadings.election_petition_po_submissions_respondent import EXAMPLE as ELECTION_PETITION_PO_SUBMISSIONS_RESPONDENT_EXAMPLE
from civil_pleadings.election_petition_po_submissions_petitioner import EXAMPLE as ELECTION_PETITION_PO_SUBMISSIONS_PETITIONER_EXAMPLE
from civil_pleadings.execution_application_decree import EXAMPLE as EXECUTION_APPLICATION_DECREE_EXAMPLE
from civil_pleadings.execution_show_cause_notice import EXAMPLE as EXECUTION_SHOW_CAUSE_NOTICE_EXAMPLE
from civil_pleadings.taxation_hearing_notice import EXAMPLE as TAXATION_HEARING_NOTICE_EXAMPLE
from civil_pleadings.notice_of_withdrawal import EXAMPLE as NOTICE_OF_WITHDRAWAL_EXAMPLE
from civil_pleadings.taxation_application import EXAMPLE as TAXATION_APPLICATION_EXAMPLE
from civil_pleadings.taxation_opposition_submissions import EXAMPLE as TAXATION_OPPOSITION_SUBMISSIONS_EXAMPLE
from civil_pleadings.taxation_rejoinder_submissions import EXAMPLE as TAXATION_REJOINDER_SUBMISSIONS_EXAMPLE
from civil_pleadings.preliminary_points_of_law_submissions import EXAMPLE as PRELIMINARY_POINTS_OF_LAW_SUBMISSIONS_EXAMPLE
from civil_pleadings.constitutional_notice_of_presentation import EXAMPLE as CONSTITUTIONAL_NOTICE_OF_PRESENTATION_EXAMPLE
from civil_pleadings.consent_judgment_execution_application import EXAMPLE as CONSENT_JUDGMENT_EXECUTION_APPLICATION_EXAMPLE
from civil_pleadings.small_claims_execution_application import EXAMPLE as SMALL_CLAIMS_EXECUTION_APPLICATION_EXAMPLE
from civil_pleadings.substituted_party_submissions import EXAMPLE as SUBSTITUTED_PARTY_SUBMISSIONS_EXAMPLE
from civil_pleadings.interim_administrators_opposition import EXAMPLE as INTERIM_ADMINISTRATORS_OPPOSITION_EXAMPLE
from civil_pleadings.respondent_reply_affidavit import EXAMPLE as RESPONDENT_REPLY_AFFIDAVIT_EXAMPLE
from civil_pleadings.reinstate_appeal_submissions import EXAMPLE as REINSTATE_APPEAL_SUBMISSIONS_EXAMPLE
from civil_pleadings.stay_execution_opposition import EXAMPLE as STAY_EXECUTION_OPPOSITION_EXAMPLE
from civil_pleadings.interim_escrow_submissions import EXAMPLE as INTERIM_ESCROW_SUBMISSIONS_EXAMPLE
from civil_pleadings.reopening_opposition_affidavit import EXAMPLE as REOPENING_OPPOSITION_AFFIDAVIT_EXAMPLE
from civil_pleadings.administrator_pendente_lite_opposition import EXAMPLE as ADMINISTRATOR_PENDENTE_LITE_OPPOSITION_EXAMPLE
from civil_pleadings.stay_proceedings_motion import EXAMPLE as STAY_PROCEEDINGS_MOTION_EXAMPLE
from civil_pleadings.stay_leave_appeal_motion import EXAMPLE as STAY_LEAVE_APPEAL_MOTION_EXAMPLE
from civil_pleadings.administrator_ad_litem_motion import EXAMPLE as ADMINISTRATOR_AD_LITEM_MOTION_EXAMPLE
from civil_pleadings.set_aside_non_service_submissions import EXAMPLE as SET_ASIDE_NON_SERVICE_EXAMPLE
from civil_pleadings.bill_of_costs_taxation import EXAMPLE as BILL_OF_COSTS_TAXATION_EXAMPLE
from civil_pleadings.counterclaim_strike_out_opposition import EXAMPLE as COUNTERCLAIM_STRIKE_OUT_OPPOSITION_EXAMPLE
from civil_pleadings.security_guard_injury import EXAMPLE as SECURITY_INJURY_EXAMPLE
from civil_pleadings.hospital_treatment_debt import EXAMPLE as HOSPITAL_DEBT_EXAMPLE
from civil_pleadings.registrar_appointment import EXAMPLE as REGISTRAR_EXAMPLE
from civil_pleadings.outdoor_advertising_refund import EXAMPLE as OUTDOOR_REFUND_EXAMPLE
from civil_pleadings.gps_subscription_plaint import EXAMPLE as GPS_SUBSCRIPTION_EXAMPLE
from civil_pleadings.perimeter_wall_contract import EXAMPLE as PERIMETER_WALL_EXAMPLE
from civil_pleadings.attorney_loan_plaint import EXAMPLE as ATTORNEY_LOAN_EXAMPLE
from civil_pleadings.land_sale_balance import EXAMPLE as LAND_SALE_BALANCE_EXAMPLE
from civil_pleadings.shop_goods_trespass import EXAMPLE as SHOP_GOODS_EXAMPLE
from civil_pleadings.agency_marketing_refund import EXAMPLE as AGENCY_MARKETING_EXAMPLE
from civil_pleadings.fatal_security_shooting import EXAMPLE as FATAL_SECURITY_EXAMPLE
from civil_pleadings.treatment_misrepresentation import EXAMPLE as TREATMENT_MISREPRESENTATION_EXAMPLE
from civil_pleadings.worked_witness_statement_defamation_clinic import EXAMPLE as WITNESS_DEFAMATION_CLINIC_EXAMPLE
from civil_pleadings.pledged_vehicle_loan import EXAMPLE as PLEDGED_LOAN_EXAMPLE
from civil_pleadings.undelivered_vehicle import EXAMPLE as UNDELIVERED_VEHICLE_EXAMPLE
from civil_pleadings.electronic_service_affidavit import EXAMPLE as ELECTRONIC_SERVICE_EXAMPLE
from civil_pleadings.motions import PAIRS as APPLICATION_PAIRS
from civil_pleadings.insurance_premium_plaint import EXAMPLE as INSURANCE_PREMIUM_EXAMPLE
from civil_pleadings.summary_default_application import EXAMPLE as SUMMARY_DEFAULT_EXAMPLE
from civil_pleadings.vehicle_price_plaint import EXAMPLE as VEHICLE_PRICE_EXAMPLE
from civil_pleadings.mortgage_sale_plaint import EXAMPLE as MORTGAGE_SALE_EXAMPLE
from civil_pleadings.unpaid_parts_plaint import EXAMPLE as UNPAID_PARTS_EXAMPLE
from civil_pleadings.execution_service_plaint import EXAMPLE as EXECUTION_SERVICE_EXAMPLE
from civil_pleadings.fatal_accident_plaint import EXAMPLE as FATAL_ACCIDENT_EXAMPLE
from civil_pleadings.project_funds_defence import EXAMPLE as PROJECT_DEFENCE_EXAMPLE
from civil_pleadings.conditional_offer_defence import EXAMPLE as OFFER_DEFENCE_EXAMPLE
from civil_pleadings.employment_defamation import EXAMPLE as EMPLOYMENT_DEFAMATION_EXAMPLE
from civil_pleadings.utility_dispute import EXAMPLE as UTILITY_DISPUTE_EXAMPLE
from civil_pleadings.land_witness_example import LAND_WITNESS_WORKED
from civil_pleadings.land_witness_variants import NEIGHBOUR, COMMUNITY
from civil_pleadings.chattel_templates import SUMMONS_EXAMPLE, AFFIDAVIT_EXAMPLE
from civil_pleadings.family_source import PLAINT_EXAMPLE, EVIDENCE_EXAMPLE
from civil_pleadings.disability_source import EXAMPLE as DISABILITY_EXAMPLE
from civil_pleadings.vehicle_dispute import DEFENCE_EXAMPLE, REPLY_EXAMPLE, EVIDENCE_EXAMPLE as VEHICLE_EVIDENCE_EXAMPLE
from civil_pleadings.loan_dispute import EXAMPLE as LOAN_EXAMPLE
from civil_pleadings.wrongful_arrest import EXAMPLE as ARREST_EXAMPLE, EVIDENCE_EXAMPLE as ARREST_EVIDENCE_EXAMPLE
from civil_pleadings.land_sale import EXAMPLE as LAND_SALE_EXAMPLE
from civil_pleadings.park_eviction import EXAMPLE as PARK_EXAMPLE
from civil_pleadings.estate_account import EXAMPLE as ESTATE_ACCOUNT_EXAMPLE
from civil_pleadings.two_loan_claim import PLAINT_EXAMPLE as TWO_LOAN_PLAINT_EXAMPLE, AFFIDAVIT_EXAMPLE as TWO_LOAN_AFFIDAVIT_EXAMPLE, EVIDENCE_EXAMPLE as TWO_LOAN_EVIDENCE_EXAMPLE
from civil_pleadings.salary_loan import PLAINT_EXAMPLE as SALARY_PLAINT_EXAMPLE, AFFIDAVIT_EXAMPLE as SALARY_AFFIDAVIT_EXAMPLE
from civil_pleadings.vehicle_sale_evidence import EXAMPLE as VEHICLE_SALE_EVIDENCE_EXAMPLE
from civil_pleadings.property_rates import EXAMPLE as RATES_EXAMPLE, EVIDENCE_EXAMPLE as RATES_EVIDENCE_EXAMPLE
from civil_pleadings.batch_plaints import DATA as BATCH_PLAINTS
from civil_pleadings.templates import PATTERN
source = root / 'docs'
target = root / '_site'
if target.exists():
    shutil.rmtree(target)
target.mkdir()
shutil.copytree(source / 'templates', target / 'templates')
shutil.copytree(source / 'assets', target / 'assets')
records = {p.stem: json.loads(p.read_text(encoding='utf-8')) for p in sorted((source / 'templates').glob('*.json'))}
CSS_VERSION = hashlib.sha256((source / 'assets' / 'site.css').read_bytes()).hexdigest()[:12]
BANNER_VERSION = hashlib.sha256((source / 'assets' / 'legal-header.jpg').read_bytes()).hexdigest()[:12]
REPO = 'https://github.com/onoke-valentine/Drafting-Civil-Pleadings'
GROUPS = [
    ('Before filing', ['notice-intention-to-sue']),
    ('Starting a civil suit', ['plaint', 'plaint-evidence', 'summons-defence', 'summary-plaint', 'verifying-affidavit', 'summary-evidence', 'summary-summons', 'originating-summons', 'representative-action-chamber-summons', 'representative-action-supporting-affidavit']),
    ('Vehicle purchase disputes', ['vehicle-dispute-defence', 'vehicle-dispute-reply', 'vehicle-dispute-evidence', 'unpaid-vehicle-sale-price-plaint', 'undelivered-vehicle-plaint', 'unpaid-parts-summary-plaint', 'motor-vehicle-declaration-transfer']),
    ('Execution service disputes', ['execution-service-refund-plaint', 'garnishee-chamber-summons', 'default-judgment-execution-stay', 'show-cause-substituted-service-motion', 'security-costs-chamber-summons', 'leave-to-appeal-ruling-motion', 'reinstatement-dismissed-suit-motion', 'social-media-interim-injunction-motion', 'set-aside-taxation-dismissal-motion', 'set-aside-ex-parte-motion', 'enlarge-time-defence-motion', 'security-costs-appeal-motion', 'stay-execution-appeal-motion', 'stay-execution-submissions', 'substituted-service-submissions', 'appeal-strike-out-motion', 'substituted-party-submissions', 'interim-administrators-opposition', 'respondent-reply-affidavit', 'reinstate-appeal-submissions', 'stay-execution-opposition', 'interim-escrow-submissions', 'reopening-opposition-affidavit', 'administrator-pendente-lite-opposition', 'stay-proceedings-motion', 'stay-leave-appeal-motion', 'administrator-ad-litem-motion', 'set-aside-non-service-submissions', 'bill-of-costs-taxation', 'counterclaim-strike-out-opposition', 'election-petition-appeal-strike-out-motion', 'attachment-before-judgment-summons', 'administrator-ad-litem-execution-motion', 'execution-stay-reply-affidavit', 'taxation-bill-of-costs-submissions', 'taxation-hearing-notice', 'execution-application-decree', 'execution-show-cause-notice', 'consent-judgment-execution-application', 'small-claims-execution-application', 'arrest-warrant-execution', 'arrest-warrant-renewal-application', 'bailiff-recommendation-letter', 'bailiff-return-of-warrant-letter', 'warrant-of-attachment-sale', 'show-cause-government-objection-submissions', 'show-cause-reply-submissions-applicant', 'stay-execution-opposition-submissions']),
    ('Insolvency and garnishee proceedings', ['garnishee-reply-affidavit-insolvency', 'insolvency-liquidation-petition']),
    ('Taxation and constitutional proceedings', ['notice-of-withdrawal', 'taxation-application', 'taxation-opposition-submissions', 'taxation-rejoinder-submissions', 'preliminary-points-of-law-submissions', 'constitutional-notice-of-presentation']),
    ('Small claims and advocate notices', ['small-claims-demand-notice', 'change-of-advocates-notice']),
    ('Contempt and set-aside applications', ['contempt-court-motion', 'summary-suit-set-aside-summons']),
    ('Election petitions', ['election-petition-po-submissions-respondent', 'election-petition-po-submissions-petitioner', 'election-petition-expunge-affidavits-submissions', 'notice-of-motion-extension-time-serve-election-petition', 'election-petition-local-government-results']),
    ('Insurance disputes', ['insurance-premium-summary-plaint']),
    ('Utility disputes', ['utility-billing-detention-plaint']),
    ('Project management disputes', ['project-funds-mismanagement-defence']),
    ('Employment offer disputes', ['conditional-offer-employment-defence', 'interdiction-injunction-summons']),
    ('Defamation disputes', ['employment-reference-defamation-plaint']),
    ('Compensation claims', ['disability-compensation-plaint', 'wrongful-arrest-plaint', 'wrongful-arrest-evidence', 'fatal-road-accident-dependency-plaint', 'security-guard-injury-plaint', 'hospital-treatment-debt-plaint', 'registrar-appointment-plaint', 'outdoor-advertising-refund-plaint', 'gps-subscription-summary-plaint', 'perimeter-wall-contract-plaint', 'attorney-loan-recovery-plaint', 'land-sale-balance-summary-plaint', 'shop-goods-trespass-plaint', 'agency-marketing-refund-plaint', 'fatal-security-shooting-plaint', 'treatment-misrepresentation-plaint']),
    ('Further commercial and property disputes', ['mistaken-transfer-plaint', 'title-processing-plaint', 'truck-hire-guarantee-plaint', 'dishonoured-cheque-summary-plaint', 'coerced-vehicle-transfer-plaint']),
    ('Commercial and banking disputes', ['vehicle-sale-fraud-plaint', 'vehicle-sale-fraud-evidence', 'construction-guarantee-plaint', 'bank-title-negligence-plaint', 'import-clearance-injunction', 'import-clearance-interim-motion', 'shareholder-derivative-injunction-summons',
    'small-claim-stay-motion', 'consent-execution-interim-motion', 'appeal-interim-stay-summons', 'amend-motion-chamber-summons']),
    ('Local authority rates disputes', ['property-rates-recovery-plaint', 'property-rates-evidence']),
    ('Estate administration disputes', ['estate-bank-account-plaint']),
    ('Business premises disputes', ['taxi-park-eviction-plaint', 'performance-contract-plaint']),
    ('Land sale disputes', ['land-sale-specific-performance']),
    ('Property investment disputes', ['family-investment-plaint', 'family-investment-evidence']),
    ('Banking and securities', ['chattel-originating-summons', 'chattel-supporting-affidavit', 'loan-dispute-plaint', 'mortgage-sale-notice-plaint', 'salary-loan-summary-plaint', 'salary-loan-verifying-affidavit', 'two-loan-summary-plaint', 'two-loan-verifying-affidavit', 'two-loan-evidence', 'pledged-vehicle-loan-plaint', 'series-loan-summary-plaint']),
    ('Responding and preparing for hearing', ['defence', 'defence-evidence', 'hearing-notice', 'amend-plaint-chamber-summons', 'trial-bundle-document-list']),
    ('Witness statements', ['land-witness-statement', 'land-neighbour-witness', 'land-community-witness']),
    ('Service of court process', ['electronic-service-affidavit', 'affidavit-service', 'substituted-service-motion', 'failed-service-affidavit', 'execution-substituted-service-summons']),
    ('Applications and supporting affidavits', ['leave-defend-motion', 'leave-defend-affidavit', 'default-judgment', 'summary-suit-default-application', 'set-aside-motion', 'set-aside-affidavit', 'reinstatement-motion', 'reinstatement-affidavit', 'review-of-decree-motion']),
    ('Rent, eviction and distress applications', ['eviction-order-application', 'eviction-notice', 'distress-for-rent-certificate-motion', 'tenant-lockout-re-entry-motion']),
    ('Judicial review and human rights proceedings', ['judicial-review-notice-motion', 'human-rights-enforcement-motion', 'submissions-judicial-review-public-acquisition', 'index-of-authorities-judicial-review-public-acquisition', 'notice-of-motion-adolescent-srh-consent']),
    ('Land and caveat applications', ['caveat-removal-motion']),
    ('Vehicle and asset custody applications', ['vehicle-seizure-release-motion']),
    ('Mental capacity applications', ['mental-health-adjudication-motion']),
    ('Registry disclosure applications', ['nira-disclosure-motion']),
    ('Starting suits and petitions', ['plaint-civil', 'plaint-money-lending', 'commencement-bundle-cattle-trespass', 'plaint-loan-collateral-sale', 'plaint-commodity-supply', 'plaint-letters-of-administration', 'plaint-parking-access-control', 'summary-plaint-study-leave-bonding-refund', 'specially-endorsed-plaint', 'specially-endorsed-plaint-import-contract', 'plaint-under-summary-procedure', 'amended-plaint', 'summons-to-file-defence', 'summons-in-summary-suit', 'summons-for-directions', 'summons-civil', 'petition-civil']),
    ('Written submissions', ['written-submissions', 'submissions-security-for-costs', 'submissions-enlarge-time-defence-counterclaim', 'submissions-judicial-review-immunity', 'submissions-vehicle-loan-appeal', 'submissions-arbitration-jurisdiction', 'submissions-in-rejoinder', 'submissions-in-rejoinder-will', 'submissions-election-petition-results', 'submissions-discovery-election', 'submissions-collusive-petition', 'submissions-joint-account-mandate', 'written-submissions-leave-to-appear-defend', 'written-submissions-opposition-leave-to-appear-defend', 'written-submissions-strike-out-appeal-out-of-time', 'written-submissions-land-encroachment', 'submissions-in-rejoinder-agent-authority', 'written-submissions-temporary-injunction-land', 'opposition-stay-execution-power-of-attorney', 'election-petition-strike-out-submissions-no-jurisdiction', 'written-submissions-election-petition-no-cause', 'submissions-in-reply', 'submissions-in-support-of-application', 'submissions-on-preliminary-objections', 'written-preliminary-objection', 'submissions-on-arbitration', 'submissions-on-points-of-service']),
    ('Responding and preparing for hearing', ['written-statement-of-defence-additional', 'written-statement-defence-fourth-defendant', 'written-statement-of-defence-money-lending', 'written-statement-of-defence-letters-of-administration', 'reply-to-written-statement-of-defence', 'reply-to-written-statement-of-defence-service-agreement', 'reply-to-counterclaim', 'reply-to-counterclaim-loan-mukono', 'reply-to-counterclaim-land-amalgamation', 'counterclaim', 'joint-scheduling-memorandum', 'joint-scheduling-memorandum-friendly-loan', 'joint-scheduling-memorandum-estate-property', 'joint-scheduling-memorandum-mortgage-restructure', 'conferencing-notes', 'mediation-summary', 'trial-bundle', 'trial-bundle-tenancy', 'list-of-authorities', 'summary-of-evidence-additional']),
    ('Witness statements', ['witness-statement-civil', 'witness-statement-negligence-retail', 'witness-statement-investigating-officer', 'witness-statement-defamation-clinic', 'witness-statement-estate-land-fraud', 'witness-statement-land-trespass-mediation']),
    ('Applications and supporting affidavits', ['notice-of-motion-civil', 'notice-of-motion-ex-parte', 'notice-of-motion-stay-execution', 'chamber-summons-civil', 'interim-injunction', 'notice-of-motion-maintenance-variation', 'notice-of-motion-dismissal-plaint', 'notice-of-motion-set-aside-ex-parte', 'application-for-revision', 'application-for-inspection', 'application-for-substituted-service', 'application-for-leave-to-appear-and-defend', 'application-for-leave-to-defend-wrong-joinder', 'application-for-leave-to-defend-money-lending', 'application-for-leave-to-appeal', 'answer-election-petition-lc1', 'notice-of-motion-injunction-franchise', 'affidavit-in-rejoinder-administrator-general', 'affidavit-in-reply-sound-level', 'application-to-add-parties', 'affidavit-in-reply', 'affidavit-in-reply-appeal-enlargement', 'affidavit-election-petition-reply', 'affidavit-in-reply-discovery-candidate', 'affidavit-in-reply-discovery-commission', 'affidavit-in-reply-customary-land', 'affidavit-in-rejoinder-review', 'affidavit-in-rejoinder', 'affidavit-in-support', 'affidavit-civil', 'supplementary-affidavit', 'supplementary-affidavit-occupation-certificate', 'additional-affidavit', 'affidavit-in-reply-leave-to-defend', 'affidavit-in-support-injunction-swearing-in', 'notice-of-motion-mobile-money-reversal', 'notice-of-motion-reinstate-non-service', 'notice-of-motion-third-party-bank-disclosure', 'chamber-summons-injunction-swearing-in', 'notice-of-motion-extract-summary-suit-summons', 'application-add-parties-land-sale', 'company-single-director-meeting', 'company-single-member-meeting', 'notice-of-motion-mobile-money-wrong-number', 'application-leave-to-defend-summary-suit', 'notice-of-motion-mobile-money-fraud-release', 'affidavit-in-rejoinder-ex-parte-land-estate', 'affidavit-in-reply-workmens-compensation-third-party', 'affidavit-in-rejoinder-election-petition-service', 'affidavit-in-rejoinder-election-petition-late-affidavits']),
    ('Execution', ['application-for-execution', 'writ-of-fieri-facias', 'warrant-of-attachment', 'warrant-of-arrest', 'application-for-renewal-of-warrant-of-arrest', 'notice-to-show-cause', 'notice-of-motion-execution-stay', 'notice-to-show-cause-execution']),
    ('Taxation and costs', ['bill-of-costs-additional', 'application-for-taxation', 'certificate-of-taxation', 'taxed-bill-of-costs', 'bill-of-quantities']),
    ('Judgments and orders', ['ruling-affidavit-in-reply-timelines', 'decree', 'application-for-default-judgment', 'default-judgment-civil', 'interlocutory-judgment', 'order-civil', 'consent-order-suit-cargo-security', 'ruling-arbitration-appointment']),
    ('Appeals', ['notice-of-appeal-civil', 'notice-of-appeal-estate', 'notice-of-appeal-ruling', 'notice-of-appeal-public-authority', 'memorandum-of-appeal', 'memorandum-of-appeal-part-judgment', 'record-of-appeal', 'notice-of-withdrawal-of-appeal']),
    ('Notices, withdrawals and related documents', ['notice-of-withdrawal-civil', 'hearing-notice-civil', 'fixed-for-mention', 'request-for-hearing-date', 'court-directions', 'court-directions-submissions', 'notice-of-instructions', 'notice-of-change-of-advocates', 'notice-civil', 'letter-civil', 'agreement-civil', 'consent-civil', 'licence-civil']),
    ('Untyped / OCR-garbled filings', ['unclassified-filing'])
]
assert {s for _, group in GROUPS for s in group} == set(records)


def layout(title, body, prefix=''):
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="description" content="Illustrated drafting guides for Uganda civil proceedings."><title>{escape(title)} | Civil Pleadings Guide</title><link rel="stylesheet" href="{prefix}assets/site.css?v={CSS_VERSION}"></head><body><a class="skip" href="#content">Skip to content</a><header class="topbar"><div class="top-inner"><a class="brand" href="{prefix}index.html"><span class="brand-mark" aria-hidden="true">§</span><span><strong>CIVIL PLEADINGS</strong><small>Uganda drafting guide</small></span></a><nav class="topnav" aria-label="Main navigation"><a href="{prefix}index.html#guides">Explore the library</a><a href="{REPO}">For developers</a></nav></div></header><div class="illustrated-header" aria-hidden="true"><img src="{prefix}assets/legal-header.jpg?v={BANNER_VERSION}" alt="" width="1568" height="272"></div><main id="content">{body}</main><div class="shell"><footer class="footer"><span>Educational drafting support. Verify all law and court requirements.</span><span><a href="{REPO}">GitHub repository</a></span></footer></div></body></html>'''


art = '''<svg viewBox="0 0 500 260" role="img" aria-label="Line illustration of legal documents and scales"><circle cx="285" cy="130" r="115" fill="#f2f6fb"/><circle cx="283" cy="130" r="86" fill="none" stroke="#d4e2f0" stroke-width="1"/><path d="M65 212h370" stroke="#c7d9ea"/><rect x="101" y="49" width="171" height="158" rx="2" fill="#fff" stroke="#9bb7d2"/><rect x="112" y="39" width="171" height="158" rx="2" fill="#fff" stroke="#799dbf"/><path d="M139 72h76M139 90h115M139 102h115M139 114h92M139 142h115M139 154h101M139 166h73" stroke="#d1e0ee" stroke-width="2"/><path d="M229 69h24M229 76h24" stroke="#7397bc" stroke-width="2"/><path d="M356 62v126m-45-82 45-17 45 17m-45-17V74m-10-12h20m-49 44-19 43h38zm78 0-19 43h38zM330 195h52m-41-7h30" fill="none" stroke="#628db3" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><circle cx="356" cy="67" r="5" fill="#467db0"/><path d="M73 89h15M80 82v15M420 54h14M427 47v14M424 185h9M428.5 180v10" stroke="#729ec5"/></svg>'''


def home():
    categories = []
    count = 0
    for heading, slugs in GROUPS:
        cards = []
        for slug in slugs:
            count += 1
            item = records[slug]
            cards.append(f'''<a class="card" href="guides/{slug}.html" data-search="{escape((item['title'] + ' ' + item['purpose']).lower(), quote=True)}"><div class="card-top"><span class="card-icon" aria-hidden="true">▤</span><span>{count:02}</span></div><h4>{escape(item['title'])}</h4><p>{escape(item['purpose'])}</p><span class="card-bottom">VIEW GUIDE &nbsp; ↗</span></a>''')
        categories.append(f'<section class="guide-group"><div class="category"><h3>{escape(heading)}</h3></div><div class="grid">{"".join(cards)}</div></section>')
    total_pages = len(records)
    return f'''<div class="shell"><section class="hero"><div class="hero-copy"><span class="eyebrow">A practical resource for civil proceedings</span><h1>Clearer drafting starts<br>with a good guide.</h1><p>Explore illustrated civil pleading formats, understand what belongs in each paragraph, and build a more confident first draft.</p></div><div class="hero-art">{art}</div></section><section id="guides"><div class="section-head"><div><span class="eyebrow">The drafting library</span><h2>Find a document guide</h2><p>{total_pages} documents, from the first notice to post-judgment filings.</p></div><label><span class="skip">Search guides</span><input class="search" id="search" type="search" placeholder="Search documents..." aria-label="Search document guides"></label></div><p id="empty" class="empty" role="status">No guides match your search. Try another term.</p>{''.join(categories)}</section><aside class="notice"><strong>A note before you begin.</strong> These illustrations are educational drafting aids, not legal advice or court-approved forms. Verify current Ugandan law, procedure, deadlines and court requirements with a qualified lawyer.</aside></div><script>const input=document.querySelector('#search');input.addEventListener('input',()=>{{const q=input.value.trim().toLowerCase();let count=0;document.querySelectorAll('.guide-group').forEach(group=>{{let n=0;group.querySelectorAll('.card').forEach(card=>{{const show=card.dataset.search.includes(q);card.hidden=!show;if(show){{n++;count++}}}});group.hidden=!n}});document.querySelector('#empty').style.display=count?'none':'block'}});</script>'''


def section_html(text, heading):
    match = re.search(r'^## ' + re.escape(heading) + r'\s*\n(.*?)(?=^## |\Z)', text, re.M | re.S)
    return markdown.markdown(match.group(1).strip()) if match else ''


def _is_separator_row(cells):
    return bool(cells) and all(c.strip(' -–—=:') == '' and c.strip() for c in cells)


def _table_html(lines, cell_fn):
    rows = [[c.strip() for c in line.split('|')] for line in lines]
    width = max(len(r) for r in rows)
    rows = [r + [''] * (width - len(r)) for r in rows]
    header = None
    body = rows
    if len(rows) >= 2 and _is_separator_row(rows[1]):
        header = rows[0]
        body = rows[2:]
    out = ['<table class="cost-table">']
    if header is not None:
        out.append('<thead><tr>' + ''.join(f'<th>{cell_fn(c)}</th>' for c in header) + '</tr></thead>')
    out.append('<tbody>')
    for r in body:
        out.append('<tr>' + ''.join(f'<td>{cell_fn(c)}</td>' for c in r) + '</tr>')
    out.append('</tbody></table>')
    return ''.join(out)


def _render_blocks(text, cell_fn):
    # Lines containing pipes form an HTML table; other lines stay pre-wrapped text.
    out, buf = [], []
    def flush():
        if buf:
            out.append(_table_html(buf, cell_fn))
            buf.clear()
    for line in text.split('\n'):
        if '|' in line and line.strip():
            buf.append(line)
        else:
            flush()
            out.append(cell_fn(line))
    flush()
    return '\n'.join(out)


def draft_text(text):
    # Escape before adding markup so data cannot inject HTML.
    cell = lambda s: re.sub(r'\{\{([^{}]+)\}\}', lambda m: '<span class="placeholder">[' + escape(m.group(1)) + ']</span>', escape(s))
    return _render_blocks(text, cell)


def example_text(text, values):
    # Only replace known fields once. Official execution remains uncompleted.
    filled = PATTERN.sub(lambda match: values.get(match.group(1), match.group(0)), text)
    filled = re.sub(r'\n\n\[(?:Set out|Address|Number|List|Identify).*?\]', '', filled)
    return _render_blocks(filled, lambda s: escape(s))


def make_pdf(slug, item):
    """Build a real, printable blank template rather than an official form."""
    output = target / 'pdf' / (slug + '.pdf')
    doc = SimpleDocTemplate(str(output), pagesize=A4, rightMargin=24*mm,
                            leftMargin=24*mm, topMargin=20*mm, bottomMargin=20*mm,
                            title=item['title'] + ' - illustrative template')
    style = ParagraphStyle('document', fontName='Times-Roman', fontSize=11, leading=16, spaceAfter=10)
    centre = ParagraphStyle('caption', parent=style, alignment=TA_CENTER, fontName='Times-Bold')
    warning = ParagraphStyle('warning', fontName='Helvetica', fontSize=8, leading=11, textColor=colors.HexColor('#444444'), spaceAfter=18)
    cell_style = ParagraphStyle('cell', fontName='Times-Roman', fontSize=8, leading=10, alignment=0)
    head_style = ParagraphStyle('cellhead', parent=cell_style, fontName='Times-Bold')
    story = [Paragraph('ILLUSTRATIVE TEMPLATE ONLY. NOT AN OFFICIAL COURT FORM OR A COMPLETED DOCUMENT. Verify current law, requirements and facts before use.', warning)]

    def pdf_table(lines):
        rows = [[c.strip() for c in line.split('|')] for line in lines]
        width = max(len(r) for r in rows)
        rows = [r + [''] * (width - len(r)) for r in rows]
        header = None
        if len(rows) >= 2 and _is_separator_row(rows[1]):
            header = rows[0]
            rows = rows[2:]
        data = ([[Paragraph(escape(c), head_style) for c in header]] if header else []) + [
            [Paragraph(escape(c), cell_style) for c in r] for r in rows]
        avail = A4[0] - 48*mm
        if width <= 2:
            weights = [1.1, 3.2][:width]
        else:
            weights = [1] * width
            if width == 5:
                weights = [1.1, 0.7, 4.2, 1.7, 2.1]
        widths = [avail * w / sum(weights) for w in weights]
        table = Table(data, colWidths=widths, repeatRows=1 if header else 0)
        table.setStyle(TableStyle([
            ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#8a97a5')),
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#edf1f5')) if header else ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#8a97a5')),
            ('VALIGN', (0, 0), (-1, -1), 'TOP'),
            ('LEFTPADDING', (0, 0), (-1, -1), 4), ('RIGHTPADDING', (0, 0), (-1, -1), 4),
            ('TOPPADDING', (0, 0), (-1, -1), 3), ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
        ]))
        return table

    for section in item['sections']:
        text = PATTERN.sub(lambda m: '[' + m.group(1) + ']', section['text'])
        buf, para = [], []

        def flush_para():
            nonlocal para
            if para:
                story.append(Paragraph(escape('\n'.join(para)).replace('\n', '<br/>'), centre if section['heading'] == 'Caption' else style))
                para = []

        for line in text.split('\n'):
            if '|' in line and line.strip():
                flush_para()
                buf.append(line)
            else:
                if buf:
                    story.append(pdf_table(buf))
                    buf = []
                para.append(line)
        if buf:
            flush_para()
            story.append(pdf_table(buf))
        else:
            flush_para()
        story.append(Spacer(1, 2*mm))
    doc.build(story)


def guide(slug, item):
    text = (source / 'guides' / (slug + '.md')).read_text(encoding='utf-8')
    paper, notes, example = [], [], []
    values = example_values(slug)
    for idx, sec in enumerate(item['sections'], 1):
        paper.append(f'<div class="draft-section {"caption" if sec["heading"] == "Caption" else ""}"><a class="marker" href="#note-{idx}" aria-label="Read note {idx}">{idx}</a>{draft_text(sec["text"])}</div>')
        example.append(f'<div class="draft-section {"caption" if sec["heading"] == "Caption" else ""}">{example_text(sec["text"], values)}</div>')
        fields = ', '.join('[' + f + ']' for f in sec['fields'])
        notes.append(f'<div class="note" id="note-{idx}"><span class="note-num">{idx}</span><div><strong>{escape(sec["heading"])}</strong><p>{escape(sec["instruction"])}</p><small>↳ {escape(fields)}</small></div></div>')
    if slug == 'witness-statement-defamation-clinic':
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in WITNESS_DEFAMATION_CLINIC_EXAMPLE]
    if slug == 'treatment-misrepresentation-plaint':
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in TREATMENT_MISREPRESENTATION_EXAMPLE]
    if slug == 'fatal-security-shooting-plaint':
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in FATAL_SECURITY_EXAMPLE]
    if slug == 'agency-marketing-refund-plaint':
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in AGENCY_MARKETING_EXAMPLE]
    if slug == 'shop-goods-trespass-plaint':
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in SHOP_GOODS_EXAMPLE]
    if slug == 'land-sale-balance-summary-plaint':
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in LAND_SALE_BALANCE_EXAMPLE]
    if slug == 'attorney-loan-recovery-plaint':
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in ATTORNEY_LOAN_EXAMPLE]
    if slug == 'perimeter-wall-contract-plaint':
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in PERIMETER_WALL_EXAMPLE]
    if slug == 'gps-subscription-summary-plaint':
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in GPS_SUBSCRIPTION_EXAMPLE]
    if slug == 'outdoor-advertising-refund-plaint':
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in OUTDOOR_REFUND_EXAMPLE]
    if slug == 'registrar-appointment-plaint':
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in REGISTRAR_EXAMPLE]
    if slug == 'hospital-treatment-debt-plaint':
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in HOSPITAL_DEBT_EXAMPLE]
    if slug == 'security-guard-injury-plaint':
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in SECURITY_INJURY_EXAMPLE]
    if slug == 'enlarge-time-defence-motion':
        example = [f'<div class="draft-section {"caption" if heading in {"Motion caption", "Affidavit caption", "Summary of evidence"} else ""}">{escape(text)}</div>' for heading, text in ENLARGE_TIME_DEFENCE_EXAMPLE]
    if slug == 'security-costs-appeal-motion':
        example = [f'<div class="draft-section {"caption" if heading in {"Motion caption", "Affidavit caption", "Summary of evidence"} else ""}">{escape(text)}</div>' for heading, text in SECURITY_COSTS_APPEAL_MOTION_EXAMPLE]
    if slug == 'stay-execution-appeal-motion':
        example = [f'<div class="draft-section {"caption" if heading in {"Motion caption", "Affidavit caption", "Summary of evidence"} else ""}">{escape(text)}</div>' for heading, text in STAY_EXECUTION_APPEAL_MOTION_EXAMPLE]
    if slug == 'stay-execution-submissions':
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in STAY_EXECUTION_SUBMISSIONS_EXAMPLE]
    if slug == 'substituted-service-submissions':
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in SUBSTITUTED_SERVICE_SUBMISSIONS_EXAMPLE]
    if slug == 'appeal-strike-out-motion':
        example = [f'<div class="draft-section {"caption" if heading in {"Motion caption", "Affidavit caption", "Summary of evidence"} else ""}">{escape(text)}</div>' for heading, text in APPEAL_STRIKE_OUT_MOTION_EXAMPLE]
    if slug == 'election-petition-appeal-strike-out-motion':
        example = [f'<div class="draft-section {"caption" if heading in {"Motion caption", "Affidavit caption", "Summary of evidence"} else ""}">{escape(text)}</div>' for heading, text in ELECTION_PETITION_APPEAL_STRIKE_OUT_MOTION_EXAMPLE]
    if slug == 'attachment-before-judgment-summons':
        example = [f'<div class="draft-section {"caption" if heading in {"Summons caption", "Affidavit caption", "Summary of evidence"} else ""}">{escape(text)}</div>' for heading, text in ATTACHMENT_BEFORE_JUDGMENT_SUMMONS_EXAMPLE]
    if slug == 'administrator-ad-litem-execution-motion':
        example = [f'<div class="draft-section {"caption" if heading in {"Motion caption", "Affidavit caption", "Summary of evidence"} else ""}">{escape(text)}</div>' for heading, text in ADMINISTRATOR_AD_LITEM_EXECUTION_MOTION_EXAMPLE]
    if slug == 'execution-stay-reply-affidavit':
        example = [f'<div class="draft-section {"caption" if heading in {"Caption", "Summary of evidence"} else ""}">{escape(text)}</div>' for heading, text in EXECUTION_STAY_REPLY_AFFIDAVIT_EXAMPLE]
    if slug == 'taxation-bill-of-costs-submissions':
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in TAXATION_BILL_OF_COSTS_SUBMISSIONS_EXAMPLE]
    if slug == 'small-claims-demand-notice':
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in SMALL_CLAIMS_DEMAND_NOTICE_EXAMPLE]
    if slug == 'change-of-advocates-notice':
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in CHANGE_OF_ADVOCATES_NOTICE_EXAMPLE]
    if slug == 'summary-suit-set-aside-summons':
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in SUMMARY_SUIT_SET_ASIDE_SUMMONS_EXAMPLE]
    if slug == 'contempt-court-motion':
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in CONTEMPT_COURT_MOTION_EXAMPLE]
    if slug == 'election-petition-po-submissions-respondent':
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in ELECTION_PETITION_PO_SUBMISSIONS_RESPONDENT_EXAMPLE]
    if slug == 'election-petition-po-submissions-petitioner':
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in ELECTION_PETITION_PO_SUBMISSIONS_PETITIONER_EXAMPLE]
    if slug == 'execution-application-decree':
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in EXECUTION_APPLICATION_DECREE_EXAMPLE]
    if slug == 'execution-show-cause-notice':
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in EXECUTION_SHOW_CAUSE_NOTICE_EXAMPLE]
    if slug == 'taxation-hearing-notice':
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in TAXATION_HEARING_NOTICE_EXAMPLE]
    if slug == 'notice-of-withdrawal':
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in NOTICE_OF_WITHDRAWAL_EXAMPLE]
    if slug == 'taxation-application':
        example = [f'<div class="draft-section {"caption" if heading in {"Motion caption", "Affidavit caption"} else ""}">{escape(text)}</div>' for heading, text in TAXATION_APPLICATION_EXAMPLE]
    if slug == 'taxation-opposition-submissions':
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in TAXATION_OPPOSITION_SUBMISSIONS_EXAMPLE]
    if slug == 'taxation-rejoinder-submissions':
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in TAXATION_REJOINDER_SUBMISSIONS_EXAMPLE]
    if slug == 'preliminary-points-of-law-submissions':
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in PRELIMINARY_POINTS_OF_LAW_SUBMISSIONS_EXAMPLE]
    if slug == 'constitutional-notice-of-presentation':
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in CONSTITUTIONAL_NOTICE_OF_PRESENTATION_EXAMPLE]
    if slug == 'consent-judgment-execution-application':
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{_render_blocks(text, escape)}</div>' for heading, text in CONSENT_JUDGMENT_EXECUTION_APPLICATION_EXAMPLE]
    if slug == 'small-claims-execution-application':
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{_render_blocks(text, escape)}</div>' for heading, text in SMALL_CLAIMS_EXECUTION_APPLICATION_EXAMPLE]
    if slug == 'substituted-party-submissions':
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in SUBSTITUTED_PARTY_SUBMISSIONS_EXAMPLE]
    if slug == 'interim-administrators-opposition':
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in INTERIM_ADMINISTRATORS_OPPOSITION_EXAMPLE]
    if slug == 'respondent-reply-affidavit':
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in RESPONDENT_REPLY_AFFIDAVIT_EXAMPLE]
    if slug == 'reinstate-appeal-submissions':
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in REINSTATE_APPEAL_SUBMISSIONS_EXAMPLE]
    if slug == 'stay-execution-opposition':
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in STAY_EXECUTION_OPPOSITION_EXAMPLE]
    if slug == 'interim-escrow-submissions':
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in INTERIM_ESCROW_SUBMISSIONS_EXAMPLE]
    if slug == 'reopening-opposition-affidavit':
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in REOPENING_OPPOSITION_AFFIDAVIT_EXAMPLE]
    if slug == 'administrator-pendente-lite-opposition':
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in ADMINISTRATOR_PENDENTE_LITE_OPPOSITION_EXAMPLE]
    if slug == 'stay-proceedings-motion':
        example = [f'<div class="draft-section {"caption" if heading == "Motion caption" else ""}">{escape(text)}</div>' for heading, text in STAY_PROCEEDINGS_MOTION_EXAMPLE]
    if slug == 'stay-leave-appeal-motion':
        example = [f'<div class="draft-section {"caption" if heading == "Motion caption" else ""}">{escape(text)}</div>' for heading, text in STAY_LEAVE_APPEAL_MOTION_EXAMPLE]
    if slug == 'administrator-ad-litem-motion':
        example = [f'<div class="draft-section {"caption" if heading == "Motion caption" else ""}">{escape(text)}</div>' for heading, text in ADMINISTRATOR_AD_LITEM_MOTION_EXAMPLE]
    if slug == 'set-aside-non-service-submissions':
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in SET_ASIDE_NON_SERVICE_EXAMPLE]
    if slug == 'bill-of-costs-taxation':
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{_render_blocks(text, escape)}</div>' for heading, text in BILL_OF_COSTS_TAXATION_EXAMPLE]
    if slug == 'counterclaim-strike-out-opposition':
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in COUNTERCLAIM_STRIKE_OUT_OPPOSITION_EXAMPLE]
    if slug == 'set-aside-ex-parte-motion':
        example = [f'<div class="draft-section {"caption" if heading in {"Motion caption", "Affidavit caption"} else ""}">{escape(text)}</div>' for heading, text in SET_ASIDE_EX_PARTE_EXAMPLE]
    if slug == 'set-aside-taxation-dismissal-motion':
        example = [f'<div class="draft-section {"caption" if heading in {"Motion caption", "Affidavit caption"} else ""}">{escape(text)}</div>' for heading, text in SET_ASIDE_TAXATION_EXAMPLE]
    if slug == 'shareholder-derivative-injunction-summons':
        example = [f'<div class="draft-section {"caption" if heading in {"Summons caption", "Affidavit caption"} else ""}">{escape(text)}</div>' for heading, text in SHAREHOLDER_DERIVATIVE_INJUNCTION_EXAMPLE]
    if slug == 'social-media-interim-injunction-motion':
        example = [f'<div class="draft-section {"caption" if heading in {"Motion caption", "Affidavit caption"} else ""}">{escape(text)}</div>' for heading, text in SOCIAL_MEDIA_INJUNCTION_EXAMPLE]
    if slug == 'reinstatement-dismissed-suit-motion':
        example = [f'<div class="draft-section {"caption" if heading in {"Motion caption", "Affidavit caption"} else ""}">{escape(text)}</div>' for heading, text in REINSTATEMENT_MOTION_EXAMPLE]
    if slug == 'leave-to-appeal-ruling-motion':
        example = [f'<div class="draft-section {"caption" if heading in {"Motion caption", "Affidavit caption"} else ""}">{escape(text)}</div>' for heading, text in LEAVE_TO_APPEAL_MOTION_EXAMPLE]
    if slug == 'security-costs-chamber-summons':
        example = [f'<div class="draft-section {"caption" if heading in {"Summons caption", "Affidavit caption"} else ""}">{escape(text)}</div>' for heading, text in SECURITY_COSTS_CHAMBER_SUMMONS_EXAMPLE]
    if slug == 'show-cause-substituted-service-motion':
        example = [f'<div class="draft-section {"caption" if heading in {"Motion caption", "Affidavit caption"} else ""}">{escape(text)}</div>' for heading, text in SHOW_CAUSE_SUBSTITUTED_SERVICE_EXAMPLE]
    if slug == 'default-judgment-execution-stay':
        example = [f'<div class="draft-section {"caption" if heading in {"Motion caption", "Affidavit caption"} else ""}">{escape(text)}</div>' for heading, text in DEFAULT_EXECUTION_STAY_EXAMPLE]
    if slug == 'execution-substituted-service-summons':
        example = [f'<div class="draft-section {"caption" if heading in {"Summons caption", "Affidavit caption", "Evidence caption"} else ""}">{escape(text)}</div>' for heading, text in EXECUTION_NOTICE_EXAMPLE]
    if slug == 'amend-motion-chamber-summons':
        example = [f'<div class="draft-section {"caption" if heading in {"Summons caption", "Affidavit caption", "Evidence caption"} else ""}">{escape(text)}</div>' for heading, text in AMEND_MOTION_EXAMPLE]
    if slug == 'appeal-interim-stay-summons':
        example = [f'<div class="draft-section {"caption" if heading in {"Summons caption", "Affidavit caption", "Evidence caption"} else ""}">{escape(text)}</div>' for heading, text in APPEAL_INTERIM_EXAMPLE]
    if slug == 'consent-execution-interim-motion':
        example = [f'<div class="draft-section {"caption" if heading in {"Motion caption", "Affidavit caption"} else ""}">{escape(text)}</div>' for heading, text in CONSENT_INTERIM_EXAMPLE]
    if slug == 'small-claim-stay-motion':
        example = [f'<div class="draft-section {"caption" if heading in {"Motion caption", "Affidavit caption", "Evidence caption"} else ""}">{escape(text)}</div>' for heading, text in SMALL_CLAIM_STAY_EXAMPLE]
    if slug == 'import-clearance-interim-motion':
        example = [f'<div class="draft-section {"caption" if heading in {"Motion caption", "Affidavit caption", "Evidence caption"} else ""}">{escape(text)}</div>' for heading, text in IMPORT_INTERIM_EXAMPLE]
    if slug == 'amend-plaint-chamber-summons':
        example = [f'<div class="draft-section {"caption" if heading in {"Summons caption", "Affidavit caption", "Evidence caption"} else ""}">{escape(text)}</div>' for heading, text in AMEND_PLAINT_EXAMPLE]
    if slug == 'import-clearance-injunction':
        example = [f'<div class="draft-section {"caption" if heading in {"Summons caption", "Affidavit caption", "Evidence caption"} else ""}">{escape(text)}</div>' for heading, text in IMPORT_CLEARANCE_EXAMPLE]
    if slug == 'interdiction-injunction-summons':
        example = [f'<div class="draft-section {"caption" if heading in {"Summons caption", "Affidavit caption"} else ""}">{escape(text)}</div>' for heading, text in INTERDICTION_EXAMPLE]
    if slug == 'garnishee-chamber-summons':
        example = [f'<div class="draft-section {"caption" if heading in {"Summons caption", "Affidavit caption"} else ""}">{escape(text)}</div>' for heading, text in GARNISHEE_EXAMPLE]
    if slug == 'series-loan-summary-plaint':
        example = [f'<div class="draft-section {"caption" if heading in {"Caption", "Affidavit caption", "Evidence caption"} else ""}">{escape(text)}</div>' for heading, text in SERIES_LOAN_EXAMPLE]
    if slug == 'performance-contract-plaint':
        example = [f'<div class="draft-section {"caption" if heading in {"Caption", "Evidence caption"} else ""}">{escape(text)}</div>' for heading, text in PERFORMANCE_EXAMPLE]
    if slug == 'pledged-vehicle-loan-plaint':
        example = [f'<div class="draft-section {"caption" if heading in {"Caption", "Affidavit caption", "Evidence caption"} else ""}">{escape(text)}</div>' for heading, text in PLEDGED_LOAN_EXAMPLE]
    if slug == 'undelivered-vehicle-plaint':
        example = [f'<div class="draft-section {"caption" if heading in {"Caption", "Evidence caption"} else ""}">{escape(text)}</div>' for heading, text in UNDELIVERED_VEHICLE_EXAMPLE]
    if slug == 'electronic-service-affidavit':
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in ELECTRONIC_SERVICE_EXAMPLE]
    if slug == 'execution-service-refund-plaint':
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in EXECUTION_SERVICE_EXAMPLE]
    if slug == 'unpaid-parts-summary-plaint':
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in UNPAID_PARTS_EXAMPLE]
    if slug == 'mortgage-sale-notice-plaint':
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in MORTGAGE_SALE_EXAMPLE]
    if slug == 'unpaid-vehicle-sale-price-plaint':
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in VEHICLE_PRICE_EXAMPLE]
    if slug == 'summary-suit-default-application':
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in SUMMARY_DEFAULT_EXAMPLE]
    if slug == 'insurance-premium-summary-plaint':
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in INSURANCE_PREMIUM_EXAMPLE]
    if slug == 'fatal-road-accident-dependency-plaint':
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in FATAL_ACCIDENT_EXAMPLE]
    if slug == 'project-funds-mismanagement-defence':
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in PROJECT_DEFENCE_EXAMPLE]
    if slug == 'conditional-offer-employment-defence':
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in OFFER_DEFENCE_EXAMPLE]
    if slug in {'employment-reference-defamation-plaint', 'utility-billing-detention-plaint'}:
        variant = EMPLOYMENT_DEFAMATION_EXAMPLE if slug == 'employment-reference-defamation-plaint' else UTILITY_DISPUTE_EXAMPLE
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in variant]
    if slug == 'land-witness-statement':
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in LAND_WITNESS_WORKED]
    if slug in {'land-neighbour-witness', 'land-community-witness'}:
        variant = NEIGHBOUR if slug == 'land-neighbour-witness' else COMMUNITY
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in variant]
    if slug in {'chattel-originating-summons', 'chattel-supporting-affidavit'}:
        variant = SUMMONS_EXAMPLE if slug == 'chattel-originating-summons' else AFFIDAVIT_EXAMPLE
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in variant]
    if slug in {'family-investment-plaint', 'family-investment-evidence'}:
        variant = PLAINT_EXAMPLE if slug == 'family-investment-plaint' else EVIDENCE_EXAMPLE
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in variant]
    if slug == 'disability-compensation-plaint':
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in DISABILITY_EXAMPLE]
    if slug in {'vehicle-dispute-defence', 'vehicle-dispute-reply'}:
        variant = DEFENCE_EXAMPLE if slug == 'vehicle-dispute-defence' else REPLY_EXAMPLE
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in variant]
    if slug == 'loan-dispute-plaint':
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in LOAN_EXAMPLE]
    if slug == 'vehicle-dispute-evidence':
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in VEHICLE_EVIDENCE_EXAMPLE]
    if slug == 'wrongful-arrest-evidence':
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in ARREST_EVIDENCE_EXAMPLE]
    if slug == 'wrongful-arrest-plaint':
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in ARREST_EXAMPLE]
    if slug == 'land-sale-specific-performance':
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in LAND_SALE_EXAMPLE]
    if slug == 'taxi-park-eviction-plaint':
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in PARK_EXAMPLE]
    if slug == 'estate-bank-account-plaint':
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in ESTATE_ACCOUNT_EXAMPLE]
    if slug == 'property-rates-recovery-plaint':
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in RATES_EXAMPLE]
    if slug == 'property-rates-evidence':
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in RATES_EVIDENCE_EXAMPLE]
    if slug == 'vehicle-sale-fraud-evidence':
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in VEHICLE_SALE_EVIDENCE_EXAMPLE]
    if slug in {'salary-loan-summary-plaint', 'salary-loan-verifying-affidavit'}:
        variant = SALARY_PLAINT_EXAMPLE if slug == 'salary-loan-summary-plaint' else SALARY_AFFIDAVIT_EXAMPLE
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in variant]
    if slug in {'two-loan-summary-plaint', 'two-loan-verifying-affidavit', 'two-loan-evidence'}:
        variant = {'two-loan-summary-plaint': TWO_LOAN_PLAINT_EXAMPLE, 'two-loan-verifying-affidavit': TWO_LOAN_AFFIDAVIT_EXAMPLE, 'two-loan-evidence': TWO_LOAN_EVIDENCE_EXAMPLE}[slug]
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in variant]
    if slug in BATCH_PLAINTS:
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in BATCH_PLAINTS[slug]['example']]
    paired = ''
    companion_pairs = {**APPLICATION_PAIRS, 'wrongful-arrest-plaint': 'wrongful-arrest-evidence', 'wrongful-arrest-evidence': 'wrongful-arrest-plaint', 'chattel-originating-summons': 'chattel-supporting-affidavit', 'chattel-supporting-affidavit': 'chattel-originating-summons', 'property-rates-recovery-plaint': 'property-rates-evidence', 'property-rates-evidence': 'property-rates-recovery-plaint', 'vehicle-sale-fraud-plaint': 'vehicle-sale-fraud-evidence', 'vehicle-sale-fraud-evidence': 'vehicle-sale-fraud-plaint', 'salary-loan-summary-plaint': 'salary-loan-verifying-affidavit', 'salary-loan-verifying-affidavit': 'salary-loan-summary-plaint', 'two-loan-summary-plaint': 'two-loan-verifying-affidavit', 'two-loan-verifying-affidavit': 'two-loan-summary-plaint', 'two-loan-evidence': 'two-loan-summary-plaint'}
    if slug in companion_pairs:
        other_slug = companion_pairs[slug]
        other = records[other_slug]
        if other_slug in {'chattel-originating-summons', 'chattel-supporting-affidavit'}:
            variant = SUMMONS_EXAMPLE if other_slug == 'chattel-originating-summons' else AFFIDAVIT_EXAMPLE
            paired_sections = ''.join(f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in variant)
        elif other_slug in {'wrongful-arrest-plaint', 'wrongful-arrest-evidence'}:
            variant = ARREST_EXAMPLE if other_slug == 'wrongful-arrest-plaint' else ARREST_EVIDENCE_EXAMPLE
            paired_sections = ''.join(f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in variant)
        elif other_slug in {'property-rates-recovery-plaint', 'property-rates-evidence'}:
            variant = RATES_EXAMPLE if other_slug == 'property-rates-recovery-plaint' else RATES_EVIDENCE_EXAMPLE
            paired_sections = ''.join(f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in variant)
        elif other_slug in {'vehicle-sale-fraud-plaint', 'vehicle-sale-fraud-evidence'}:
            variant = BATCH_PLAINTS[other_slug]['example'] if other_slug == 'vehicle-sale-fraud-plaint' else VEHICLE_SALE_EVIDENCE_EXAMPLE
            paired_sections = ''.join(f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in variant)
        elif other_slug in {'salary-loan-summary-plaint', 'salary-loan-verifying-affidavit'}:
            variant = SALARY_PLAINT_EXAMPLE if other_slug == 'salary-loan-summary-plaint' else SALARY_AFFIDAVIT_EXAMPLE
            paired_sections = ''.join(f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in variant)
        elif other_slug in {'two-loan-summary-plaint', 'two-loan-verifying-affidavit'}:
            variant = TWO_LOAN_PLAINT_EXAMPLE if other_slug == 'two-loan-summary-plaint' else TWO_LOAN_AFFIDAVIT_EXAMPLE
            paired_sections = ''.join(f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in variant)
        else:
            other_values = example_values(other_slug)
            paired_sections = ''.join(f'<div class="draft-section {"caption" if sec["heading"] == "Caption" else ""}">{example_text(sec["text"], other_values)}</div>' for sec in other['sections'])
        paired = f'<section class="paired-document"><h2>{escape(other["title"])}</h2><p><a href="{other_slug}.html">Open companion guide</a> · <a href="../templates/{other_slug}.json">Companion RAG template</a> · <a href="../pdf/{other_slug}.pdf">Companion PDF template</a></p><div class="workspace example-workspace"><div class="paper" aria-label="Companion worked document">{paired_sections}</div></div></section>'
    if slug in {'two-loan-summary-plaint', 'two-loan-verifying-affidavit', 'two-loan-evidence'}:
        secondary = 'two-loan-verifying-affidavit' if slug == 'two-loan-evidence' else 'two-loan-evidence'
        extra = records[secondary]
        variant = TWO_LOAN_AFFIDAVIT_EXAMPLE if secondary == 'two-loan-verifying-affidavit' else TWO_LOAN_EVIDENCE_EXAMPLE
        sections = ''.join(f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in variant)
        paired += f'<section class="paired-document"><h2>{escape(extra["title"])}</h2><p><a href="{secondary}.html">Open companion guide</a> · <a href="../templates/{secondary}.json">Companion RAG template</a> · <a href="../pdf/{secondary}.pdf">Companion PDF template</a></p><div class="workspace example-workspace"><div class="paper" aria-label="Companion worked document">{sections}</div></div></section>'
    plaint_first = {'wrongful-arrest-evidence': 'wrongful-arrest-plaint', 'property-rates-evidence': 'property-rates-recovery-plaint', 'vehicle-sale-fraud-evidence': 'vehicle-sale-fraud-plaint', 'two-loan-evidence': 'two-loan-summary-plaint', 'two-loan-verifying-affidavit': 'two-loan-summary-plaint'}
    if slug == 'two-loan-summary-plaint':
        item = {**item, 'title': 'Plaint: two short-term loans'}
    if slug in {'arrest-warrant-execution','arrest-warrant-renewal-application','bailiff-recommendation-letter','garnishee-reply-affidavit-insolvency','insolvency-liquidation-petition','show-cause-government-objection-submissions','show-cause-reply-submissions-applicant','representative-action-chamber-summons','representative-action-supporting-affidavit','motor-vehicle-declaration-transfer','trial-bundle-document-list','eviction-order-application','eviction-notice','bailiff-return-of-warrant-letter','warrant-of-attachment-sale','stay-execution-opposition-submissions','judicial-review-notice-motion','human-rights-enforcement-motion','caveat-removal-motion','vehicle-seizure-release-motion','mental-health-adjudication-motion','nira-disclosure-motion','distress-for-rent-certificate-motion','tenant-lockout-re-entry-motion','review-of-decree-motion','election-petition-expunge-affidavits-submissions'}:
        variant = {
            'arrest-warrant-execution': ARREST_WARRANT_EXECUTION_EXAMPLE,
            'arrest-warrant-renewal-application': ARREST_WARRANT_RENEWAL_EXAMPLE,
            'bailiff-recommendation-letter': BAILIFF_RECOMMENDATION_LETTER_EXAMPLE,
            'garnishee-reply-affidavit-insolvency': GARNISHEE_REPLY_AFFIDAVIT_INSOLVENCY_EXAMPLE,
            'insolvency-liquidation-petition': INSOLVENCY_LIQUIDATION_PETITION_EXAMPLE,
            'show-cause-government-objection-submissions': SHOW_CAUSE_GOVERNMENT_OBJECTION_EXAMPLE,
            'show-cause-reply-submissions-applicant': SHOW_CAUSE_REPLY_SUBMISSIONS_APPLICANT_EXAMPLE,
            'representative-action-chamber-summons': REPRESENTATIVE_ACTION_CHAMBER_SUMMONS_EXAMPLE,
            'representative-action-supporting-affidavit': REPRESENTATIVE_ACTION_SUPPORTING_AFFIDAVIT_EXAMPLE,
            'motor-vehicle-declaration-transfer': MOTOR_VEHICLE_DECLARATION_TRANSFER_EXAMPLE,
            'trial-bundle-document-list': TRIAL_BUNDLE_DOCUMENT_LIST_EXAMPLE,
            'eviction-order-application': EVICTION_ORDER_APPLICATION_EXAMPLE,
            'eviction-notice': EVICTION_NOTICE_EXAMPLE,
            'bailiff-return-of-warrant-letter': BAILIFF_RETURN_OF_WARRANT_LETTER_EXAMPLE,
            'warrant-of-attachment-sale': WARRANT_OF_ATTACHMENT_SALE_EXAMPLE,
            'stay-execution-opposition-submissions': STAY_EXECUTION_OPPOSITION_SUBMISSIONS_EXAMPLE,
            'judicial-review-notice-motion': JUDICIAL_REVIEW_NOTICE_MOTION_EXAMPLE,
            'human-rights-enforcement-motion': HUMAN_RIGHTS_ENFORCEMENT_MOTION_EXAMPLE,
            'caveat-removal-motion': CAVEAT_REMOVAL_MOTION_EXAMPLE,
            'vehicle-seizure-release-motion': VEHICLE_SEIZURE_RELEASE_MOTION_EXAMPLE,
            'mental-health-adjudication-motion': MENTAL_HEALTH_ADJUDICATION_MOTION_EXAMPLE,
            'nira-disclosure-motion': NIRA_DISCLOSURE_MOTION_EXAMPLE,
            'distress-for-rent-certificate-motion': DISTRESS_FOR_RENT_CERTIFICATE_MOTION_EXAMPLE,
            'tenant-lockout-re-entry-motion': TENANT_LOCKOUT_RE_ENTRY_MOTION_EXAMPLE,
            'review-of-decree-motion': REVIEW_OF_DECREE_MOTION_EXAMPLE,
            'election-petition-expunge-affidavits-submissions': ELECTION_PETITION_EXPUNGE_AFFIDAVITS_SUBMISSIONS_EXAMPLE,
        }[slug]
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in variant]
    before_draft = paired if slug in plaint_first else ''
    if before_draft:
        paired = ''
        title = records[plaint_first[slug]]['title']
        if title.lower().startswith('summary plaint:'):
            title = 'Plaint:' + title[len('Summary plaint:'):]
        item = {**item, 'title': title}
    return f'''<div class="shell guide-layout"><aside class="sidebar"><div class="sidebar-inner"><p class="label">In this guide</p><a href="#overview">Overview</a><a class="active" href="#draft">Document illustration</a><a href="#worked-example">Worked example</a><a href="#directions">Drafting directions</a><a href="#checklist">Working checklist</a><a href="#review">Final review</a><hr><p class="label">Resources</p><a href="../index.html#guides">← All document guides</a><a href="../pdf/{slug}.pdf" download>Download PDF template ↓</a><a href="../templates/{slug}.json">RAG JSON template ↗</a></div></aside><article class="guide-main"><div class="breadcrumb"><a href="../index.html">Home</a> &nbsp; / &nbsp; <a href="../index.html#guides">Document guides</a> &nbsp; / &nbsp; {escape(item['title'])}</div><header class="guide-hero" id="overview"><span class="eyebrow">Document drafting guide</span><h1>{escape(item['title'])}</h1><p>{escape(item['purpose'])}</p><div class="guide-actions"><a class="btn primary" href="#draft">View illustrated draft ↓</a><a class="btn" href="../pdf/{slug}.pdf" download>Download PDF template ↓</a></div></header>{before_draft}<section id="draft"><div class="preview-intro"><div><span class="eyebrow">A closer look</span><h2 class="guide-section-title">Document illustration</h2><p>Follow the numbered markers to see what belongs in each part.</p></div><span class="preview-badge">Illustrative draft only</span></div><div class="workspace"><div class="paper" aria-label="Illustrative document draft"><div class="paper-label">Illustrative document · not for filing</div>{''.join(paper)}</div><aside class="notes" aria-label="Drafting annotations"><h3>Drafting notes</h3><p>Match each number to the document. Bracketed text identifies information to fill in.</p>{''.join(notes)}</aside></div></section><section id="worked-example"><div class="preview-intro"><div><span class="eyebrow">See it in context</span><h2 class="guide-section-title">Worked example</h2><p>See how a complete draft may read, alongside the annotated structure above.</p></div><span class="preview-badge">Worked example</span></div><div class="workspace example-workspace"><div class="paper" aria-label="Worked document"><div class="paper-label">Worked example</div>{''.join(example)}</div></div></section>{paired}<div class="guide-bottom"><section class="info-card" id="directions"><h2>Drafting directions</h2>{section_html(text, 'Drafting directions')}</section><section class="info-card" id="checklist"><h2>Working checklist</h2>{section_html(text, 'Working checklist')}</section><section class="info-card full" id="review"><h2>Before filing or service</h2>{section_html(text, 'Review before filing or service')}<p><strong>Important:</strong> This illustration is not an approved form or legal advice. Check current Ugandan law, court practice and all facts with a qualified lawyer. Court-issued documents and sworn statements require proper execution.</p></section></div></article></div>'''

(target / 'index.html').write_text(layout('Home', home()), encoding='utf-8')

(target / 'guides').mkdir()
(target / 'pdf').mkdir()
for slug, item in records.items():
    make_pdf(slug, item)
    display_title = records[{'wrongful-arrest-evidence': 'wrongful-arrest-plaint', 'property-rates-evidence': 'property-rates-recovery-plaint', 'vehicle-sale-fraud-evidence': 'vehicle-sale-fraud-plaint', 'two-loan-evidence': 'two-loan-summary-plaint', 'two-loan-verifying-affidavit': 'two-loan-summary-plaint'}.get(slug, slug)]['title']
    if display_title.lower().startswith('summary plaint:') and slug in {'two-loan-summary-plaint', 'two-loan-evidence', 'two-loan-verifying-affidavit'}:
        display_title = 'Plaint:' + display_title[len('Summary plaint:'):]
    (target / 'guides' / (slug + '.html')).write_text(layout(display_title, guide(slug, item), '../'), encoding='utf-8')

