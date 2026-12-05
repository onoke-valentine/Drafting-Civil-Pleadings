"""Registry for the ECCMIS civil corpus archetypes.

Source: ECCMIS all-pleadings OCR checkpoint, 2026-12-04 snapshot (parts 01-03); part 02 of 3 analysed.
Civil filings were identified by the `-CV-` matter code in the case field; each family below publishes an
anonymised, AAAA/BBBB exemplar template for the family; no private party, advocate, firm or judge names
from the corpus are reproduced. Part of the 2026 ECCMIS civil corpus batch.
"""

from . import eccmis_eccmis_plaint
from . import eccmis_specially_endorsed_plaint
from . import eccmis_plaint_under_summary_procedure
from . import eccmis_amended_plaint
from . import eccmis_summons_to_file_defence
from . import eccmis_summons_in_summary_suit
from . import eccmis_summons_for_directions
from . import eccmis_summons_civil
from . import eccmis_petition_civil
from . import eccmis_written_submissions
from . import eccmis_submissions_in_rejoinder
from . import eccmis_submissions_in_reply
from . import eccmis_submissions_in_support_of_application
from . import eccmis_submissions_on_preliminary_objections
from . import eccmis_written_preliminary_objection
from . import eccmis_submissions_on_arbitration
from . import eccmis_submissions_on_points_of_service
from . import eccmis_written_statement_of_defence_additional
from . import eccmis_reply_to_written_statement_of_defence
from . import eccmis_reply_to_counterclaim
from . import eccmis_counterclaim
from . import eccmis_joint_scheduling_memorandum
from . import eccmis_conferencing_notes
from . import eccmis_mediation_summary
from . import eccmis_trial_bundle
from . import eccmis_list_of_authorities
from . import eccmis_summary_of_evidence_additional
from . import eccmis_witness_statement_civil
from . import eccmis_notice_of_motion_civil
from . import eccmis_notice_of_motion_ex_parte
from . import eccmis_notice_of_motion_stay_execution
from . import eccmis_chamber_summons_civil
from . import eccmis_interim_injunction
from . import eccmis_application_for_revision
from . import eccmis_application_for_inspection
from . import eccmis_application_for_substituted_service
from . import eccmis_application_for_leave_to_appear_and_defend
from . import eccmis_application_for_leave_to_appeal
from . import eccmis_application_to_add_parties
from . import eccmis_affidavit_in_reply
from . import eccmis_affidavit_in_rejoinder
from . import eccmis_affidavit_in_support
from . import eccmis_affidavit_civil
from . import eccmis_supplementary_affidavit
from . import eccmis_additional_affidavit
from . import eccmis_application_for_execution
from . import eccmis_writ_of_fieri_facias
from . import eccmis_warrant_of_attachment
from . import eccmis_warrant_of_arrest
from . import eccmis_application_for_renewal_of_warrant_of_arrest
from . import eccmis_notice_to_show_cause
from . import eccmis_bill_of_costs_additional
from . import eccmis_application_for_taxation
from . import eccmis_certificate_of_taxation
from . import eccmis_taxed_bill_of_costs
from . import eccmis_bill_of_quantities
from . import eccmis_decree
from . import eccmis_application_for_default_judgment
from . import eccmis_eccmis_default_judgment
from . import eccmis_interlocutory_judgment
from . import eccmis_order_civil
from . import eccmis_notice_of_appeal_civil
from . import eccmis_memorandum_of_appeal
from . import eccmis_record_of_appeal
from . import eccmis_notice_of_withdrawal_of_appeal
from . import eccmis_notice_of_withdrawal_civil
from . import eccmis_eccmis_hearing_notice
from . import eccmis_fixed_for_mention
from . import eccmis_request_for_hearing_date
from . import eccmis_court_directions
from . import eccmis_notice_of_instructions
from . import eccmis_notice_of_change_of_advocates
from . import eccmis_notice_civil
from . import eccmis_letter_civil
from . import eccmis_agreement_civil
from . import eccmis_consent_civil
from . import eccmis_licence_civil
from . import eccmis_unclassified_filing

ECCMIS_SLUGS = ['eccmis-plaint', 'specially-endorsed-plaint', 'plaint-under-summary-procedure', 'amended-plaint', 'summons-to-file-defence', 'summons-in-summary-suit', 'summons-for-directions', 'summons-civil', 'petition-civil', 'written-submissions', 'submissions-in-rejoinder', 'submissions-in-reply', 'submissions-in-support-of-application', 'submissions-on-preliminary-objections', 'written-preliminary-objection', 'submissions-on-arbitration', 'submissions-on-points-of-service', 'written-statement-of-defence-additional', 'reply-to-written-statement-of-defence', 'reply-to-counterclaim', 'counterclaim', 'joint-scheduling-memorandum', 'conferencing-notes', 'mediation-summary', 'trial-bundle', 'list-of-authorities', 'summary-of-evidence-additional', 'witness-statement-civil', 'notice-of-motion-civil', 'notice-of-motion-ex-parte', 'notice-of-motion-stay-execution', 'chamber-summons-civil', 'interim-injunction', 'application-for-revision', 'application-for-inspection', 'application-for-substituted-service', 'application-for-leave-to-appear-and-defend', 'application-for-leave-to-appeal', 'application-to-add-parties', 'affidavit-in-reply', 'affidavit-in-rejoinder', 'affidavit-in-support', 'affidavit-civil', 'supplementary-affidavit', 'additional-affidavit', 'application-for-execution', 'writ-of-fieri-facias', 'warrant-of-attachment', 'warrant-of-arrest', 'application-for-renewal-of-warrant-of-arrest', 'notice-to-show-cause', 'bill-of-costs-additional', 'application-for-taxation', 'certificate-of-taxation', 'taxed-bill-of-costs', 'bill-of-quantities', 'decree', 'application-for-default-judgment', 'eccmis-default-judgment', 'interlocutory-judgment', 'order-civil', 'notice-of-appeal-civil', 'memorandum-of-appeal', 'record-of-appeal', 'notice-of-withdrawal-of-appeal', 'notice-of-withdrawal-civil', 'eccmis-hearing-notice', 'fixed-for-mention', 'request-for-hearing-date', 'court-directions', 'notice-of-instructions', 'notice-of-change-of-advocates', 'notice-civil', 'letter-civil', 'agreement-civil', 'consent-civil', 'licence-civil', 'unclassified-filing']

ECCMIS_SECTIONS = {
    'eccmis-plaint': eccmis_eccmis_plaint.SECTIONS,
    'specially-endorsed-plaint': eccmis_specially_endorsed_plaint.SECTIONS,
    'plaint-under-summary-procedure': eccmis_plaint_under_summary_procedure.SECTIONS,
    'amended-plaint': eccmis_amended_plaint.SECTIONS,
    'summons-to-file-defence': eccmis_summons_to_file_defence.SECTIONS,
    'summons-in-summary-suit': eccmis_summons_in_summary_suit.SECTIONS,
    'summons-for-directions': eccmis_summons_for_directions.SECTIONS,
    'summons-civil': eccmis_summons_civil.SECTIONS,
    'petition-civil': eccmis_petition_civil.SECTIONS,
    'written-submissions': eccmis_written_submissions.SECTIONS,
    'submissions-in-rejoinder': eccmis_submissions_in_rejoinder.SECTIONS,
    'submissions-in-reply': eccmis_submissions_in_reply.SECTIONS,
    'submissions-in-support-of-application': eccmis_submissions_in_support_of_application.SECTIONS,
    'submissions-on-preliminary-objections': eccmis_submissions_on_preliminary_objections.SECTIONS,
    'written-preliminary-objection': eccmis_written_preliminary_objection.SECTIONS,
    'submissions-on-arbitration': eccmis_submissions_on_arbitration.SECTIONS,
    'submissions-on-points-of-service': eccmis_submissions_on_points_of_service.SECTIONS,
    'written-statement-of-defence-additional': eccmis_written_statement_of_defence_additional.SECTIONS,
    'reply-to-written-statement-of-defence': eccmis_reply_to_written_statement_of_defence.SECTIONS,
    'reply-to-counterclaim': eccmis_reply_to_counterclaim.SECTIONS,
    'counterclaim': eccmis_counterclaim.SECTIONS,
    'joint-scheduling-memorandum': eccmis_joint_scheduling_memorandum.SECTIONS,
    'conferencing-notes': eccmis_conferencing_notes.SECTIONS,
    'mediation-summary': eccmis_mediation_summary.SECTIONS,
    'trial-bundle': eccmis_trial_bundle.SECTIONS,
    'list-of-authorities': eccmis_list_of_authorities.SECTIONS,
    'summary-of-evidence-additional': eccmis_summary_of_evidence_additional.SECTIONS,
    'witness-statement-civil': eccmis_witness_statement_civil.SECTIONS,
    'notice-of-motion-civil': eccmis_notice_of_motion_civil.SECTIONS,
    'notice-of-motion-ex-parte': eccmis_notice_of_motion_ex_parte.SECTIONS,
    'notice-of-motion-stay-execution': eccmis_notice_of_motion_stay_execution.SECTIONS,
    'chamber-summons-civil': eccmis_chamber_summons_civil.SECTIONS,
    'interim-injunction': eccmis_interim_injunction.SECTIONS,
    'application-for-revision': eccmis_application_for_revision.SECTIONS,
    'application-for-inspection': eccmis_application_for_inspection.SECTIONS,
    'application-for-substituted-service': eccmis_application_for_substituted_service.SECTIONS,
    'application-for-leave-to-appear-and-defend': eccmis_application_for_leave_to_appear_and_defend.SECTIONS,
    'application-for-leave-to-appeal': eccmis_application_for_leave_to_appeal.SECTIONS,
    'application-to-add-parties': eccmis_application_to_add_parties.SECTIONS,
    'affidavit-in-reply': eccmis_affidavit_in_reply.SECTIONS,
    'affidavit-in-rejoinder': eccmis_affidavit_in_rejoinder.SECTIONS,
    'affidavit-in-support': eccmis_affidavit_in_support.SECTIONS,
    'affidavit-civil': eccmis_affidavit_civil.SECTIONS,
    'supplementary-affidavit': eccmis_supplementary_affidavit.SECTIONS,
    'additional-affidavit': eccmis_additional_affidavit.SECTIONS,
    'application-for-execution': eccmis_application_for_execution.SECTIONS,
    'writ-of-fieri-facias': eccmis_writ_of_fieri_facias.SECTIONS,
    'warrant-of-attachment': eccmis_warrant_of_attachment.SECTIONS,
    'warrant-of-arrest': eccmis_warrant_of_arrest.SECTIONS,
    'application-for-renewal-of-warrant-of-arrest': eccmis_application_for_renewal_of_warrant_of_arrest.SECTIONS,
    'notice-to-show-cause': eccmis_notice_to_show_cause.SECTIONS,
    'bill-of-costs-additional': eccmis_bill_of_costs_additional.SECTIONS,
    'application-for-taxation': eccmis_application_for_taxation.SECTIONS,
    'certificate-of-taxation': eccmis_certificate_of_taxation.SECTIONS,
    'taxed-bill-of-costs': eccmis_taxed_bill_of_costs.SECTIONS,
    'bill-of-quantities': eccmis_bill_of_quantities.SECTIONS,
    'decree': eccmis_decree.SECTIONS,
    'application-for-default-judgment': eccmis_application_for_default_judgment.SECTIONS,
    'eccmis-default-judgment': eccmis_eccmis_default_judgment.SECTIONS,
    'interlocutory-judgment': eccmis_interlocutory_judgment.SECTIONS,
    'order-civil': eccmis_order_civil.SECTIONS,
    'notice-of-appeal-civil': eccmis_notice_of_appeal_civil.SECTIONS,
    'memorandum-of-appeal': eccmis_memorandum_of_appeal.SECTIONS,
    'record-of-appeal': eccmis_record_of_appeal.SECTIONS,
    'notice-of-withdrawal-of-appeal': eccmis_notice_of_withdrawal_of_appeal.SECTIONS,
    'notice-of-withdrawal-civil': eccmis_notice_of_withdrawal_civil.SECTIONS,
    'eccmis-hearing-notice': eccmis_eccmis_hearing_notice.SECTIONS,
    'fixed-for-mention': eccmis_fixed_for_mention.SECTIONS,
    'request-for-hearing-date': eccmis_request_for_hearing_date.SECTIONS,
    'court-directions': eccmis_court_directions.SECTIONS,
    'notice-of-instructions': eccmis_notice_of_instructions.SECTIONS,
    'notice-of-change-of-advocates': eccmis_notice_of_change_of_advocates.SECTIONS,
    'notice-civil': eccmis_notice_civil.SECTIONS,
    'letter-civil': eccmis_letter_civil.SECTIONS,
    'agreement-civil': eccmis_agreement_civil.SECTIONS,
    'consent-civil': eccmis_consent_civil.SECTIONS,
    'licence-civil': eccmis_licence_civil.SECTIONS,
    'unclassified-filing': eccmis_unclassified_filing.SECTIONS,
}

ECCMIS_SAFETY = {
    'eccmis-plaint': 'Pleading template only. Not legal advice and not a filed document; verify the procedural route, jurisdiction, limitation and the current rules before filing.',
    'specially-endorsed-plaint': 'Pleading template only. Not legal advice and not a filed document; verify the procedural route, jurisdiction, limitation and the current rules before filing.',
    'plaint-under-summary-procedure': 'Pleading template only. Not legal advice and not a filed document; verify the procedural route, jurisdiction, limitation and the current rules before filing.',
    'amended-plaint': 'Pleading template only. Not legal advice and not a filed document; verify the procedural route, jurisdiction, limitation and the current rules before filing.',
    'summons-to-file-defence': 'Court-issued/court-entered instrument template only. Never sign, seal or issue it; the authorised officer of the court does so. Verify the underlying judgment, decree or order, the current rules and the registry practice before applying for issue or execution.',
    'summons-in-summary-suit': 'Court-issued/court-entered instrument template only. Never sign, seal or issue it; the authorised officer of the court does so. Verify the underlying judgment, decree or order, the current rules and the registry practice before applying for issue or execution.',
    'summons-for-directions': 'Court-issued/court-entered instrument template only. Never sign, seal or issue it; the authorised officer of the court does so. Verify the underlying judgment, decree or order, the current rules and the registry practice before applying for issue or execution.',
    'summons-civil': 'Court-issued/court-entered instrument template only. Never sign, seal or issue it; the authorised officer of the court does so. Verify the underlying judgment, decree or order, the current rules and the registry practice before applying for issue or execution.',
    'petition-civil': 'Pleading template only. Not legal advice and not a filed document; verify the procedural route, jurisdiction, limitation and the current rules before filing.',
    'written-submissions': 'Written submissions template only. Not legal advice; verify every citation and its standing and currency; the submissions must rest on the record, not on extraneous matters.',
    'submissions-in-rejoinder': 'Written submissions template only. Not legal advice; verify every citation and its standing and currency; the submissions must rest on the record, not on extraneous matters.',
    'submissions-in-reply': 'Written submissions template only. Not legal advice; verify every citation and its standing and currency; the submissions must rest on the record, not on extraneous matters.',
    'submissions-in-support-of-application': 'Written submissions template only. Not legal advice; verify every citation and its standing and currency; the submissions must rest on the record, not on extraneous matters.',
    'submissions-on-preliminary-objections': 'Written submissions template only. Not legal advice; verify every citation and its standing and currency; the submissions must rest on the record, not on extraneous matters.',
    'written-preliminary-objection': 'Written submissions template only. Not legal advice; verify every citation and its standing and currency; the submissions must rest on the record, not on extraneous matters.',
    'submissions-on-arbitration': 'Written submissions template only. Not legal advice; verify every citation and its standing and currency; the submissions must rest on the record, not on extraneous matters.',
    'submissions-on-points-of-service': 'Written submissions template only. Not legal advice; verify every citation and its standing and currency; the submissions must rest on the record, not on extraneous matters.',
    'written-statement-of-defence-additional': 'Pleading template only. Not legal advice and not a filed document; verify the procedural route, jurisdiction, limitation and the current rules before filing.',
    'reply-to-written-statement-of-defence': 'Pleading template only. Not legal advice and not a filed document; verify the procedural route, jurisdiction, limitation and the current rules before filing.',
    'reply-to-counterclaim': 'Pleading template only. Not legal advice and not a filed document; verify the procedural route, jurisdiction, limitation and the current rules before filing.',
    'counterclaim': 'Pleading template only. Not legal advice and not a filed document; verify the procedural route, jurisdiction, limitation and the current rules before filing.',
    'joint-scheduling-memorandum': 'Schedule/list template only. Not legal advice; verify the court’s directions on bundles, records and lists before lodging or serving.',
    'conferencing-notes': 'Schedule/list template only. Not legal advice; verify the court’s directions on bundles, records and lists before lodging or serving.',
    'mediation-summary': 'Schedule/list template only. Not legal advice; verify the court’s directions on bundles, records and lists before lodging or serving.',
    'trial-bundle': 'Schedule/list template only. Not legal advice; verify the court’s directions on bundles, records and lists before lodging or serving.',
    'list-of-authorities': 'Schedule/list template only. Not legal advice; verify the court’s directions on bundles, records and lists before lodging or serving.',
    'summary-of-evidence-additional': 'Schedule/list template only. Not legal advice; verify the court’s directions on bundles, records and lists before lodging or serving.',
    'witness-statement-civil': 'Affidavit template only. Do not generate a jurat or a completed oath; swearing takes place before an authorised commissioner for oaths. Every second-hand fact must identify its source; annexures must be genuine, complete and labelled consistently.',
    'notice-of-motion-civil': 'Advocate/party-drawn application template only. Not legal advice and not a filed document; verify the procedural basis, the jurisdiction, the time limits and the cited authorities before filing.',
    'notice-of-motion-ex-parte': 'Advocate/party-drawn application template only. Not legal advice and not a filed document; verify the procedural basis, the jurisdiction, the time limits and the cited authorities before filing.',
    'notice-of-motion-stay-execution': 'Advocate/party-drawn application template only. Not legal advice and not a filed document; verify the procedural basis, the jurisdiction, the time limits and the cited authorities before filing.',
    'chamber-summons-civil': 'Advocate/party-drawn application template only. Not legal advice and not a filed document; verify the procedural basis, the jurisdiction, the time limits and the cited authorities before filing.',
    'interim-injunction': 'Advocate/party-drawn application template only. Not legal advice and not a filed document; verify the procedural basis, the jurisdiction, the time limits and the cited authorities before filing.',
    'application-for-revision': 'Advocate/party-drawn application template only. Not legal advice and not a filed document; verify the procedural basis, the jurisdiction, the time limits and the cited authorities before filing.',
    'application-for-inspection': 'Advocate/party-drawn application template only. Not legal advice and not a filed document; verify the procedural basis, the jurisdiction, the time limits and the cited authorities before filing.',
    'application-for-substituted-service': 'Advocate/party-drawn application template only. Not legal advice and not a filed document; verify the procedural basis, the jurisdiction, the time limits and the cited authorities before filing.',
    'application-for-leave-to-appear-and-defend': 'Advocate/party-drawn application template only. Not legal advice and not a filed document; verify the procedural basis, the jurisdiction, the time limits and the cited authorities before filing.',
    'application-for-leave-to-appeal': 'Advocate/party-drawn application template only. Not legal advice and not a filed document; verify the procedural basis, the jurisdiction, the time limits and the cited authorities before filing.',
    'application-to-add-parties': 'Advocate/party-drawn application template only. Not legal advice and not a filed document; verify the procedural basis, the jurisdiction, the time limits and the cited authorities before filing.',
    'affidavit-in-reply': 'Affidavit template only. Do not generate a jurat or a completed oath; swearing takes place before an authorised commissioner for oaths. Every second-hand fact must identify its source; annexures must be genuine, complete and labelled consistently.',
    'affidavit-in-rejoinder': 'Affidavit template only. Do not generate a jurat or a completed oath; swearing takes place before an authorised commissioner for oaths. Every second-hand fact must identify its source; annexures must be genuine, complete and labelled consistently.',
    'affidavit-in-support': 'Affidavit template only. Do not generate a jurat or a completed oath; swearing takes place before an authorised commissioner for oaths. Every second-hand fact must identify its source; annexures must be genuine, complete and labelled consistently.',
    'affidavit-civil': 'Affidavit template only. Do not generate a jurat or a completed oath; swearing takes place before an authorised commissioner for oaths. Every second-hand fact must identify its source; annexures must be genuine, complete and labelled consistently.',
    'supplementary-affidavit': 'Affidavit template only. Do not generate a jurat or a completed oath; swearing takes place before an authorised commissioner for oaths. Every second-hand fact must identify its source; annexures must be genuine, complete and labelled consistently.',
    'additional-affidavit': 'Affidavit template only. Do not generate a jurat or a completed oath; swearing takes place before an authorised commissioner for oaths. Every second-hand fact must identify its source; annexures must be genuine, complete and labelled consistently.',
    'application-for-execution': 'Advocate/party-drawn application template only. Not legal advice and not a filed document; verify the procedural basis, the jurisdiction, the time limits and the cited authorities before filing.',
    'writ-of-fieri-facias': 'Court-issued/court-entered instrument template only. Never sign, seal or issue it; the authorised officer of the court does so. Verify the underlying judgment, decree or order, the current rules and the registry practice before applying for issue or execution.',
    'warrant-of-attachment': 'Court-issued/court-entered instrument template only. Never sign, seal or issue it; the authorised officer of the court does so. Verify the underlying judgment, decree or order, the current rules and the registry practice before applying for issue or execution.',
    'warrant-of-arrest': 'Court-issued/court-entered instrument template only. Never sign, seal or issue it; the authorised officer of the court does so. Verify the underlying judgment, decree or order, the current rules and the registry practice before applying for issue or execution.',
    'application-for-renewal-of-warrant-of-arrest': 'Advocate/party-drawn application template only. Not legal advice and not a filed document; verify the procedural basis, the jurisdiction, the time limits and the cited authorities before filing.',
    'notice-to-show-cause': 'Notice template only. Not legal advice; verify the power invoked, the service requirements and the current rules before issuing or serving.',
    'bill-of-costs-additional': 'Schedule/list template only. Not legal advice; verify the court’s directions on bundles, records and lists before lodging or serving.',
    'application-for-taxation': 'Advocate/party-drawn application template only. Not legal advice and not a filed document; verify the procedural basis, the jurisdiction, the time limits and the cited authorities before filing.',
    'certificate-of-taxation': 'Court-issued/court-entered instrument template only. Never sign, seal or issue it; the authorised officer of the court does so. Verify the underlying judgment, decree or order, the current rules and the registry practice before applying for issue or execution.',
    'taxed-bill-of-costs': 'Schedule/list template only. Not legal advice; verify the court’s directions on bundles, records and lists before lodging or serving.',
    'bill-of-quantities': 'Schedule/list template only. Not legal advice; verify the court’s directions on bundles, records and lists before lodging or serving.',
    'decree': 'Court-issued/court-entered instrument template only. Never sign, seal or issue it; the authorised officer of the court does so. Verify the underlying judgment, decree or order, the current rules and the registry practice before applying for issue or execution.',
    'application-for-default-judgment': 'Advocate/party-drawn application template only. Not legal advice and not a filed document; verify the procedural basis, the jurisdiction, the time limits and the cited authorities before filing.',
    'eccmis-default-judgment': 'Court-issued/court-entered instrument template only. Never sign, seal or issue it; the authorised officer of the court does so. Verify the underlying judgment, decree or order, the current rules and the registry practice before applying for issue or execution.',
    'interlocutory-judgment': 'Court-issued/court-entered instrument template only. Never sign, seal or issue it; the authorised officer of the court does so. Verify the underlying judgment, decree or order, the current rules and the registry practice before applying for issue or execution.',
    'order-civil': 'Court-issued/court-entered instrument template only. Never sign, seal or issue it; the authorised officer of the court does so. Verify the underlying judgment, decree or order, the current rules and the registry practice before applying for issue or execution.',
    'notice-of-appeal-civil': 'Notice template only. Not legal advice; verify the power invoked, the service requirements and the current rules before issuing or serving.',
    'memorandum-of-appeal': 'Pleading template only. Not legal advice and not a filed document; verify the procedural route, jurisdiction, limitation and the current rules before filing.',
    'record-of-appeal': 'Schedule/list template only. Not legal advice; verify the court’s directions on bundles, records and lists before lodging or serving.',
    'notice-of-withdrawal-of-appeal': 'Notice template only. Not legal advice; verify the power invoked, the service requirements and the current rules before issuing or serving.',
    'notice-of-withdrawal-civil': 'Notice template only. Not legal advice; verify the power invoked, the service requirements and the current rules before issuing or serving.',
    'eccmis-hearing-notice': 'Notice template only. Not legal advice; verify the power invoked, the service requirements and the current rules before issuing or serving.',
    'fixed-for-mention': 'Notice template only. Not legal advice; verify the power invoked, the service requirements and the current rules before issuing or serving.',
    'request-for-hearing-date': 'Notice template only. Not legal advice; verify the power invoked, the service requirements and the current rules before issuing or serving.',
    'court-directions': 'Notice template only. Not legal advice; verify the power invoked, the service requirements and the current rules before issuing or serving.',
    'notice-of-instructions': 'Notice template only. Not legal advice; verify the power invoked, the service requirements and the current rules before issuing or serving.',
    'notice-of-change-of-advocates': 'Notice template only. Not legal advice; verify the power invoked, the service requirements and the current rules before issuing or serving.',
    'notice-civil': 'Notice template only. Not legal advice; verify the power invoked, the service requirements and the current rules before issuing or serving.',
    'letter-civil': 'Notice template only. Not legal advice; verify the power invoked, the service requirements and the current rules before issuing or serving.',
    'agreement-civil': 'Schedule/list template only. Not legal advice; verify the court’s directions on bundles, records and lists before lodging or serving.',
    'consent-civil': 'Schedule/list template only. Not legal advice; verify the court’s directions on bundles, records and lists before lodging or serving.',
    'licence-civil': 'Schedule/list template only. Not legal advice; verify the court’s directions on bundles, records and lists before lodging or serving.',
    'unclassified-filing': 'Notice template only. Not legal advice; verify the power invoked, the service requirements and the current rules before issuing or serving.',
}

ECCMIS_TEMPLATES = {
    'eccmis-plaint': {
        'title': 'Plaint (civil corpus format)',
        'description': 'Civil corpus format: ordinary plaint commencing a civil suit, pleading the parties, the facts and cause of action, particulars and the relief claimed; an additional worked format alongside the ordinary plaint guide. Advocate-drawn; not court-issued.',
        'fields': ['court', 'station', 'suit number', 'year', 'plaintiff', 'defendant', 'relief', 'day', 'month', 'signature', 'capacity', 'filing details'],
    },
    'specially-endorsed-plaint': {
        'title': 'Specially endorsed plaint',
        'description': 'Civil corpus format: specially endorsed plaint for a debt or liquidated demand, endorsed with a concise statement of claim and the summary-procedure basis; an additional worked format alongside the summary plaint guide. Advocate-drawn; not court-issued.',
        'fields': ['court', 'station', 'suit number', 'year', 'plaintiff', 'defendant', 'relief', 'day', 'month', 'signature', 'capacity', 'filing details'],
    },
    'plaint-under-summary-procedure': {
        'title': 'Plaint under summary procedure',
        'description': 'Civil corpus format: plaint under summary procedure, incorporating a verifying affidavit and the grounds for summary disposal; an additional worked format alongside the summary plaint guide. Advocate-drawn; not court-issued.',
        'fields': ['court', 'station', 'suit number', 'year', 'plaintiff', 'defendant', 'relief', 'day', 'month', 'signature', 'capacity', 'filing details'],
    },
    'amended-plaint': {
        'title': 'Amended plaint',
        'description': 'Civil corpus format: amended plaint superseding the pleading originally filed, with the proposed amendments identified and leave (where required) alleged; grounding the procedural basis for amendment by the court or by leave. Advocate-drawn; not court-issued.',
        'fields': ['court', 'station', 'suit number', 'year', 'plaintiff', 'defendant', 'facts', 'relief', 'day', 'month', 'signature', 'capacity', 'filing details'],
    },
    'summons-to-file-defence': {
        'title': 'Summons to file defence (civil corpus format)',
        'description': 'Civil corpus format: court-issued summons to file a defence, requiring the defendant to enter appearance and file the defence within the prescribed period; may only be signed and sealed by the court; not to be issued by any party.',
        'fields': ['court', 'station', 'suit number', 'year', 'plaintiff', 'defendant', 'day', 'month', 'filing details'],
    },
    'summons-in-summary-suit': {
        'title': 'Summons in summary suit',
        'description': 'Civil corpus format: court-issued summons in summary suit, requiring the defendant to give security, show cause or attend, per the summary procedure rules; may only be signed and sealed by the court.',
        'fields': ['court', 'station', 'suit number', 'year', 'plaintiff', 'defendant', 'day', 'month', 'filing details'],
    },
    'summons-for-directions': {
        'title': 'Summons for directions',
        'description': 'Civil corpus format: court-issued summons for directions fixing the pleadings, scheduling and hearing of the matter; compliance is mandatory and may only be signed and sealed by the court.',
        'fields': ['court', 'station', 'suit number', 'year', 'plaintiff', 'defendant', 'day', 'month', 'filing details'],
    },
    'summons-civil': {
        'title': 'Summons (civil corpus format)',
        'description': 'Civil corpus format: court-issued summons in a civil matter of a class not indicated on the face of the instrument, directing the named party to appear and answer within the prescribed period; may only be signed and sealed by the court.',
        'fields': ['court', 'station', 'suit number', 'year', 'plaintiff', 'defendant', 'day', 'month', 'filing details'],
    },
    'petition-civil': {
        'title': 'Petition (civil corpus format)',
        'description': 'Civil corpus format: petition commencing special jurisdiction proceedings (e.g. election, company, matrimonial, land or public law matters), pleading standing, the material facts, the grounds and the relief sought. Advocate-drawn; not court-issued.',
        'fields': ['court', 'station', 'cause number', 'year', 'plaintiff', 'defendant', 'relief', 'day', 'month', 'signature', 'capacity', 'filing details'],
    },
    'written-submissions': {
        'title': 'Written submissions (civil corpus format)',
        'description': 'Civil corpus format: party-drawn written submissions addressed to the court on the issues fixed for argument, marshalled chronologically and by ground, with a costs prayer; furtherance of the right to be heard under Article 28 of the Constitution. Party-drawn; not court-issued.',
        'fields': ['court', 'station', 'application number', 'year', 'suit number', 'applicant', 'respondent', 'day', 'month', 'signature', 'capacity', 'filing details'],
    },
    'submissions-in-rejoinder': {
        'title': 'Written submissions in rejoinder',
        'description': 'Civil corpus format: written submissions in rejoinder, confined to answering matters raised in reply, introducing no new case, and replying on both law and fact with the authorities restated; costs prayer included. Party-drawn; not court-issued.',
        'fields': ['court', 'station', 'application number', 'year', 'suit number', 'applicant', 'respondent', 'day', 'month', 'signature', 'capacity', 'filing details'],
    },
    'submissions-in-reply': {
        'title': 'Written submissions in reply',
        'description': 'Civil corpus format: written submissions in reply, answering the written submissions of the opposite party, confined to points properly taken and raising no new ground; costs prayer included. Party-drawn; not court-issued.',
        'fields': ['court', 'station', 'application number', 'year', 'suit number', 'applicant', 'respondent', 'day', 'month', 'signature', 'capacity', 'filing details'],
    },
    'submissions-in-support-of-application': {
        'title': 'Submissions in support of the application',
        'description': 'Civil corpus format: written submissions in support of an application, setting out the grounds, the supporting evidence and the authorities for the orders prayed for, with the costs prayer. Party-drawn; not court-issued.',
        'fields': ['court', 'station', 'application number', 'year', 'suit number', 'applicant', 'respondent', 'day', 'month', 'signature', 'capacity', 'filing details'],
    },
    'submissions-on-preliminary-objections': {
        'title': 'Submissions on preliminary objections',
        'description': 'Civil corpus format: written submissions on preliminary objections (e.g. jurisdiction, competence, res judicata, prematureness, or abuse of process), arguing points of law capable of disposing of the matter without fact-finding. Party-drawn; not court-issued.',
        'fields': ['court', 'station', 'application number', 'year', 'suit number', 'applicant', 'respondent', 'day', 'month', 'signature', 'capacity', 'filing details'],
    },
    'written-preliminary-objection': {
        'title': 'Written preliminary objection',
        'description': 'Civil corpus format: written preliminary objection raising a point of law fit for determination before the hearing, identifying the point, the authority and the disposal sought; no fact-finding is invited. Party-drawn; not court-issued.',
        'fields': ['court', 'station', 'application number', 'year', 'suit number', 'applicant', 'respondent', 'day', 'month', 'signature', 'capacity', 'filing details'],
    },
    'submissions-on-arbitration': {
        'title': 'Submissions on arbitration',
        'description': 'Civil corpus format: written submissions in arbitral or arbitration-related proceedings, confined to the reference, the agreed issues and the authorities on the seat, the procedure and the tribunal’s jurisdiction; modify per the arbitration agreement. Party-drawn; not court-issued.',
        'fields': ['court', 'station', 'application number', 'year', 'suit number', 'applicant', 'respondent', 'day', 'month', 'signature', 'capacity', 'filing details'],
    },
    'submissions-on-points-of-service': {
        'title': 'Submissions on points of service',
        'description': 'Civil corpus format: written submissions on points of service, addressing the mode, proof and sufficiency of service and the consequences of non-service, with the applicable rules and authorities; costs prayer included. Party-drawn; not court-issued.',
        'fields': ['court', 'station', 'application number', 'year', 'suit number', 'applicant', 'respondent', 'day', 'month', 'signature', 'capacity', 'filing details'],
    },
    'written-statement-of-defence-additional': {
        'title': 'Written statement of defence (civil corpus format)',
        'description': 'Civil corpus format: written statement of defence, answering each allegation and plea in confession, denial or avoidance, raising the defences available, and stating the relief sought; an additional worked format. Advocate-drawn; not court-issued.',
        'fields': ['court', 'station', 'suit number', 'year', 'plaintiff', 'defendant', 'day', 'month', 'signature', 'capacity', 'filing details'],
    },
    'reply-to-written-statement-of-defence': {
        'title': 'Reply to written statement of defence',
        'description': 'Civil corpus format: reply to written statement of defence, confined to answering new matter raised in the defence and not re-pleading the plaint, with the particulars of the reply and the confirmation of the claim. Advocate-drawn; not court-issued.',
        'fields': ['court', 'station', 'suit number', 'year', 'plaintiff', 'defendant', 'day', 'month', 'signature', 'capacity', 'filing details'],
    },
    'reply-to-counterclaim': {
        'title': 'Reply to counterclaim',
        'description': 'Civil corpus format: reply to counterclaim, answering the counterclaim in confession, denial or avoidance, and stating the relief claimed on the reply; may amount to a full defence of the counterclaim. Advocate-drawn; not court-issued.',
        'fields': ['court', 'station', 'suit number', 'year', 'plaintiff', 'defendant', 'relief', 'day', 'month', 'signature', 'capacity', 'filing details'],
    },
    'counterclaim': {
        'title': 'Counterclaim',
        'description': 'Civil corpus format: counterclaim by a defendant, pleading the defendant’s own claim arising out of or connected with the transactions in the plaint, with particulars and the relief claimed; joins with the defence in one pleading. Advocate-drawn; not court-issued.',
        'fields': ['court', 'station', 'suit number', 'year', 'plaintiff', 'defendant', 'relief', 'day', 'month', 'signature', 'capacity', 'filing details'],
    },
    'joint-scheduling-memorandum': {
        'title': 'Joint scheduling memorandum',
        'description': 'Civil corpus format: joint scheduling memorandum recording the parties’ agreement or contention on the issues, the witnesses, the documents, the timelines and the hearing, as contemplated by case-management practice; endorsed by both counsel. Party-drawn; not court-issued.',
        'fields': ['court', 'station', 'application number', 'year', 'suit number', 'applicant', 'respondent', 'day', 'month', 'signature', 'capacity', 'filing details'],
    },
    'conferencing-notes': {
        'title': 'Conferencing notes',
        'description': 'Civil corpus format: counsel’s conferencing notes for the case-management conference, summarising the agreements reached, the outstanding issues and the directions proposed to the court; endorsement by the court may be invited. Party-drawn; not court-issued.',
        'fields': ['court', 'station', 'application number', 'year', 'suit number', 'applicant', 'respondent', 'day', 'month', 'signature', 'capacity', 'filing details'],
    },
    'mediation-summary': {
        'title': 'Mediation case summary',
        'description': 'Civil corpus format: concise mediation statement summarising the facts, the issues, each party’s position, the relief sought and the costs, for the assistance of the mediator at the mediation session. Party-drawn; not court-issued.',
        'fields': ['court', 'station', 'application number', 'year', 'suit number', 'applicant', 'respondent', 'filing details'],
    },
    'trial-bundle': {
        'title': 'Trial bundle (civil corpus format)',
        'description': 'Civil corpus format: indexed and paginated trial bundle of pleadings, evidence and authorities for the hearing, prepared in accordance with the directions of the court; an additional worked format alongside the trial bundle document list guide. Party-drawn; not court-issued.',
        'fields': ['court', 'station', 'application number', 'year', 'suit number', 'applicant', 'respondent', 'day', 'month', 'signature', 'capacity', 'filing details'],
    },
    'list-of-authorities': {
        'title': 'List of authorities (civil corpus format)',
        'description': 'Civil corpus format: party’s list of authorities relied on at the hearing, each citation verified as good law and correctly reported, together with copies for the court and the opposite party. Party-drawn; not court-issued.',
        'fields': ['court', 'station', 'application number', 'year', 'suit number', 'applicant', 'respondent', 'day', 'month', 'signature', 'capacity', 'filing details'],
    },
    'summary-of-evidence-additional': {
        'title': 'Summary of evidence (civil corpus format)',
        'description': 'Civil corpus format: concise summary of the evidence a party intends to adduce, together with the lists of witnesses, documents and authorities, as required by the case-management directions; an additional worked format. Party-drawn; not court-issued.',
        'fields': ['court', 'station', 'application number', 'year', 'suit number', 'applicant', 'respondent', 'day', 'month', 'signature', 'capacity', 'filing details'],
    },
    'witness-statement-civil': {
        'title': 'Witness statement (civil corpus format)',
        'description': 'Civil corpus format: witness statement of the facts within the witness’s own knowledge, in numbered paragraphs, signed and dated as directed by the court, standing as evidence in chief at the hearing; service in accordance with the timelines directed by the court. Witness-signed; not court-issued.',
        'fields': ['court', 'station', 'application number', 'year', 'suit number', 'applicant', 'respondent', 'deponent', 'day', 'month', 'signature', 'capacity', 'filing details'],
    },
    'notice-of-motion-civil': {
        'title': 'Notice of motion (civil corpus format)',
        'description': 'Civil corpus format: notice of motion for interlocutory relief of a class not covered by the specific motion guides, stated with orders sought, grounds and evidence directions; an additional worked format. Advocate-drawn; not court-issued.',
        'fields': ['court', 'station', 'application number', 'year', 'suit number', 'applicant', 'respondent', 'deponent', 'day', 'month', 'signature', 'capacity', 'filing details'],
    },
    'notice-of-motion-ex-parte': {
        'title': 'Notice of motion (ex parte)',
        'description': 'Civil corpus format: ex parte notice of motion founded on urgency or statutory ex parte jurisdiction, with a duty of full and frank disclosure and a short return date; never to be obtained by suppression of material facts. Advocate-drawn; not court-issued.',
        'fields': ['court', 'station', 'application number', 'year', 'suit number', 'applicant', 'respondent', 'deponent', 'day', 'month', 'signature', 'capacity', 'filing details'],
    },
    'notice-of-motion-stay-execution': {
        'title': 'Notice of motion for stay of execution',
        'description': 'Civil corpus format: notice of motion for stay of execution of a decree pending appeal or other event, showing substantial loss, a triable appeal and security where appropriate; costs prayer included. Advocate-drawn; not court-issued.',
        'fields': ['court', 'station', 'application number', 'year', 'suit number', 'applicant', 'respondent', 'deponent', 'day', 'month', 'signature', 'capacity', 'filing details'],
    },
    'chamber-summons-civil': {
        'title': 'Chamber summons (civil corpus format)',
        'description': 'Civil corpus format: chamber summons for orders or directions in chambers, identifying the application, the order sought and the supporting evidence and time fixed; chamber matters are heard with reduced formality. Advocate-drawn; not court-issued.',
        'fields': ['court', 'station', 'application number', 'year', 'suit number', 'applicant', 'respondent', 'deponent', 'day', 'month', 'signature', 'capacity', 'filing details'],
    },
    'interim-injunction': {
        'title': 'Notice of motion for an interim injunction',
        'description': 'Civil corpus format: notice of motion for an interim injunction pending the hearing, showing a prima facie case with a probability of success, irreparable damage and the balance of convenience, with the usual undertaking as to damages. Advocate-drawn; not court-issued.',
        'fields': ['court', 'station', 'application number', 'year', 'suit number', 'applicant', 'respondent', 'deponent', 'day', 'month', 'signature', 'capacity', 'filing details'],
    },
    'application-for-revision': {
        'title': 'Application for revision',
        'description': 'Civil corpus format: application for revision of an order or exercise of jurisdiction, under the revisionary provisions of the Civil Procedure Act and the Judicature Act, showing patent illegality or a material irregularity apparent on the record; costs prayer included. Advocate-drawn; not court-issued.',
        'fields': ['court', 'station', 'application number', 'year', 'suit number', 'applicant', 'respondent', 'deponent', 'day', 'month', 'signature', 'capacity', 'filing details'],
    },
    'application-for-inspection': {
        'title': 'Application for inspection',
        'description': 'Civil corpus format: application for inspection of property or documents, identifying the property or documents, the ground of inspection and the time and manner proposed; costs prayer included. Advocate-drawn; not court-issued.',
        'fields': ['court', 'station', 'application number', 'year', 'suit number', 'applicant', 'respondent', 'deponent', 'day', 'month', 'signature', 'capacity', 'filing details'],
    },
    'application-for-substituted-service': {
        'title': 'Application for substituted service',
        'description': 'Civil corpus format: application for substituted service where ordinary service is impossible, impracticable or has failed, adducing evidence of diligent efforts to serve and praying for the mode of service proposed. Advocate-drawn; not court-issued.',
        'fields': ['court', 'station', 'application number', 'year', 'suit number', 'applicant', 'respondent', 'deponent', 'day', 'month', 'signature', 'capacity', 'filing details'],
    },
    'application-for-leave-to-appear-and-defend': {
        'title': 'Application for leave to appear and defend',
        'description': 'Civil corpus format: application by a defendant served under summary procedure for leave to appear and defend, showing a triable issue or a proper ground of defence with affidavit evidence; costs prayer included. Advocate-drawn; not court-issued.',
        'fields': ['court', 'station', 'application number', 'year', 'suit number', 'applicant', 'respondent', 'deponent', 'day', 'month', 'signature', 'capacity', 'filing details'],
    },
    'application-for-leave-to-appeal': {
        'title': 'Application for leave to appeal',
        'description': 'Civil corpus format: application for leave to appeal where leave is required by statute or rules, identifying the decision complained of, the grounds of appeal and the proposed question of law or fact meriting appellate consideration. Advocate-drawn; not court-issued.',
        'fields': ['court', 'station', 'application number', 'year', 'suit number', 'applicant', 'respondent', 'deponent', 'day', 'month', 'signature', 'capacity', 'filing details'],
    },
    'application-to-add-parties': {
        'title': 'Application to add parties',
        'description': 'Civil corpus format: application to add, join or substitute parties, under the Civil Procedure Rules, showing the interest of the party to be added and the prejudice or convenience served by the order; costs prayer included. Advocate-drawn; not court-issued.',
        'fields': ['court', 'station', 'application number', 'year', 'suit number', 'applicant', 'respondent', 'deponent', 'day', 'month', 'signature', 'capacity', 'filing details'],
    },
    'affidavit-in-reply': {
        'title': 'Affidavit in reply',
        'description': 'Civil corpus format: affidavit in reply confined to answering new matter or evidence in the opposing affidavit, deposing on own knowledge or identified sources; an additional worked format to the respondent reply affidavit guide. Advocate-drawn; not court-issued.',
        'fields': ['court', 'station', 'application number', 'year', 'suit number', 'applicant', 'respondent', 'deponent', 'facts', 'day', 'month', 'signature', 'capacity', 'filing details'],
    },
    'affidavit-in-rejoinder': {
        'title': 'Affidavit in rejoinder',
        'description': 'Civil corpus format: affidavit in rejoinder confined to answering new matter in the affidavit in reply, raising no fresh issues and annexing only documents responsive to it. Advocate-drawn; not court-issued.',
        'fields': ['court', 'station', 'application number', 'year', 'suit number', 'applicant', 'respondent', 'deponent', 'facts', 'day', 'month', 'signature', 'capacity', 'filing details'],
    },
    'affidavit-in-support': {
        'title': 'Affidavit in support',
        'description': 'Civil corpus format: affidavit in support of a motion or application, deposing to the material facts relied on and annexing supporting documents in the prescribed manner; an additional worked format to the specific supporting affidavits. Advocate-drawn; not court-issued.',
        'fields': ['court', 'station', 'application number', 'year', 'suit number', 'applicant', 'respondent', 'deponent', 'facts', 'day', 'month', 'signature', 'capacity', 'filing details'],
    },
    'affidavit-civil': {
        'title': 'Affidavit (civil corpus format)',
        'description': 'Civil corpus format: affidavit in a civil matter whose subject is not caught by the specific affidavit guides (support, reply, rejoinder, supplementary), sworn before an authorised commissioner; an additional worked format. Deponent-sworn; not court-issued.',
        'fields': ['court', 'station', 'application number', 'year', 'suit number', 'applicant', 'respondent', 'deponent', 'facts', 'day', 'month', 'signature', 'capacity', 'filing details'],
    },
    'supplementary-affidavit': {
        'title': 'Supplementary affidavit',
        'description': 'Civil corpus format: supplementary affidavit confined to supplementing or adding to matters already clearly pleaded or in evidence, requiring (where so directed) leave of court; introducing no fresh case. Advocate-drawn; not court-issued.',
        'fields': ['court', 'station', 'application number', 'year', 'suit number', 'applicant', 'respondent', 'deponent', 'facts', 'day', 'month', 'signature', 'capacity', 'filing details'],
    },
    'additional-affidavit': {
        'title': 'Additional affidavit',
        'description': 'Civil corpus format: additional affidavit adducing further evidence strictly supplementing what is already of record; admissibility and necessity to be argued before the court on the usual undertakings. Advocate-drawn; not court-issued.',
        'fields': ['court', 'station', 'application number', 'year', 'suit number', 'applicant', 'respondent', 'deponent', 'facts', 'day', 'month', 'signature', 'capacity', 'filing details'],
    },
    'application-for-execution': {
        'title': 'Application for execution of decree',
        'description': 'Civil corpus format: application for execution of a decree by the appropriate mode (attachment, arrest, delivery, possession, or prohibitory orders), adducing the decree sought to be executed and the certificate of costs; costs prayer included. Advocate-drawn; not court-issued.',
        'fields': ['court', 'station', 'application number', 'year', 'suit number', 'applicant', 'respondent', 'deponent', 'day', 'month', 'signature', 'capacity', 'filing details'],
    },
    'writ-of-fieri-facias': {
        'title': 'Writ of fieri facias',
        'description': 'Civil corpus format: writ of fieri facias for levy of the judgment debtor’s movable property to satisfy a money decree, directing the appropriate officer to seize and sell; may only be issued, signed and sealed by the court; not to be served by a party.',
        'fields': ['court', 'station', 'suit number', 'year', 'plaintiff', 'defendant', 'day', 'month', 'filing details'],
    },
    'warrant-of-attachment': {
        'title': 'Warrant of attachment',
        'description': 'Civil corpus format: warrant of attachment of property (movable or immovable) directed to the appropriate officer to seize, attach and keep under attachment pending further orders; may only be issued, signed and sealed by the court.',
        'fields': ['court', 'station', 'suit number', 'year', 'plaintiff', 'defendant', 'day', 'month', 'filing details'],
    },
    'warrant-of-arrest': {
        'title': 'Warrant of arrest',
        'description': 'Civil corpus format: warrant of arrest of a person disobeying a court order or decree (civil contempt) or otherwise liable to civil arrest; may only be issued, signed and sealed by the court.',
        'fields': ['court', 'station', 'suit number', 'year', 'plaintiff', 'defendant', 'day', 'month', 'filing details'],
    },
    'application-for-renewal-of-warrant-of-arrest': {
        'title': 'Application for renewal of warrant of arrest',
        'description': 'Civil corpus format: application for renewal of an expired or unexecuted warrant of arrest, showing diligent but unsuccessful attempts to execute and praying for renewal and re-issue; costs prayer included. Advocate-drawn; not court-issued.',
        'fields': ['court', 'station', 'application number', 'year', 'suit number', 'applicant', 'respondent', 'deponent', 'day', 'month', 'signature', 'capacity', 'filing details'],
    },
    'notice-to-show-cause': {
        'title': 'Notice to show cause',
        'description': 'Civil corpus format: notice to show cause directed at conduct said to amount to contempt of court or disobedience of a decree/order, identifying the act complained of and the requirement to show cause on the date specified. Party/advocate-drawn; not court-issued.',
        'fields': ['court', 'station', 'application number', 'year', 'suit number', 'applicant', 'respondent', 'day', 'month', 'signature', 'capacity', 'filing details'],
    },
    'bill-of-costs-additional': {
        'title': 'Bill of costs (civil corpus format)',
        'description': 'Civil corpus format: bill of costs itemising instructions fees, appearance fees and disbursements for taxation by the taxing officer; an additional worked format to the bill of costs guide. Advocate-drawn (taxed by the court).',
        'fields': ['court', 'station', 'application number', 'year', 'suit number', 'applicant', 'respondent', 'day', 'month', 'signature', 'capacity', 'filing details'],
    },
    'application-for-taxation': {
        'title': 'Application for taxation',
        'description': 'Civil corpus format: application for taxation of a bill of costs by the taxing officer, specifying the items, the scales relied on and the grounds for the taxation; costs of taxation included. Advocate-drawn; not court-issued.',
        'fields': ['court', 'station', 'application number', 'year', 'suit number', 'applicant', 'respondent', 'deponent', 'day', 'month', 'signature', 'capacity', 'filing details'],
    },
    'certificate-of-taxation': {
        'title': 'Certificate of taxation',
        'description': 'Civil corpus format: certificate of taxation recording the items allowed on taxation and the total taxed costs; may only be issued, signed and sealed by the taxing officer of the court.',
        'fields': ['court', 'station', 'suit number', 'year', 'plaintiff', 'defendant', 'day', 'month', 'filing details'],
    },
    'taxed-bill-of-costs': {
        'title': 'Taxed bill of costs',
        'description': 'Civil corpus format: taxed bill of costs recording the taxing officer’s allowance on each item and the final certified amount, furnished with the allocatur for enforcement; reference to the certificate of taxation. Advocate-drawn; taxed by the court.',
        'fields': ['court', 'station', 'application number', 'year', 'suit number', 'applicant', 'respondent', 'day', 'month', 'signature', 'capacity', 'filing details'],
    },
    'bill-of-quantities': {
        'title': 'Bill of quantities',
        'description': 'Civil corpus format: bill of quantities itemising units, measurements and rates for construction or valuation-related relief or costs, prepared and signed by the author; commonly an annexure to expert evidence. Party/expert-drawn; not court-issued.',
        'fields': ['court', 'station', 'application number', 'year', 'suit number', 'applicant', 'respondent', 'day', 'month', 'signature', 'capacity', 'filing details'],
    },
    'decree': {
        'title': 'Decree (civil corpus format)',
        'description': 'Civil corpus format: formal decree drawn from the judgment, setting out the parties, the subject matter, the orders and the directions as to costs; may only be signed and sealed by the court.',
        'fields': ['court', 'station', 'suit number', 'year', 'plaintiff', 'defendant', 'day', 'month', 'filing details'],
    },
    'application-for-default-judgment': {
        'title': 'Application for default judgment',
        'description': 'Civil corpus format: application for default judgment upon failure to file a defence or appearance, adducing proof of service and praying for the judgment appropriate to the nature of the claim; costs prayer included. Advocate-drawn; not court-issued.',
        'fields': ['court', 'station', 'application number', 'year', 'suit number', 'applicant', 'respondent', 'deponent', 'day', 'month', 'signature', 'capacity', 'filing details'],
    },
    'eccmis-default-judgment': {
        'title': 'Default judgment',
        'description': 'Civil corpus format: default judgment entered upon default, liquidated or unliquidated as appropriate, recording the default and the decree to follow; may only be entered and signed by the court.',
        'fields': ['court', 'station', 'suit number', 'year', 'plaintiff', 'defendant', 'day', 'month', 'filing details'],
    },
    'interlocutory-judgment': {
        'title': 'Interlocutory judgment',
        'description': 'Civil corpus format: interlocutory judgment upon formal proof or admission, determining a step or issue and directing the assessment of damages or further proceedings; may only be entered and signed by the court.',
        'fields': ['court', 'station', 'suit number', 'year', 'plaintiff', 'defendant', 'day', 'month', 'filing details'],
    },
    'order-civil': {
        'title': 'Order (civil corpus format)',
        'description': 'Civil corpus format: formal order of the court drawn from a ruling or judgment in an application, setting out the application, the orders made and the directions as to costs; may only be signed and sealed by the court.',
        'fields': ['court', 'station', 'suit number', 'year', 'plaintiff', 'defendant', 'day', 'month', 'filing details'],
    },
    'notice-of-appeal-civil': {
        'title': 'Notice of appeal (civil corpus format)',
        'description': 'Civil corpus format: notice of appeal to an appellate court within the prescribed time, identifying the decision appealed from, the whole or part appealed against, and the appellate court; party/advocate-drawn; not court-issued.',
        'fields': ['court', 'station', 'application number', 'year', 'suit number', 'applicant', 'respondent', 'day', 'month', 'signature', 'capacity', 'filing details'],
    },
    'memorandum-of-appeal': {
        'title': 'Memorandum of appeal',
        'description': 'Civil corpus format: memorandum of appeal setting out the grounds of appeal in numbered propositions with the orders sought, the parties and the decision below; appeals not called for and heard on a point of law saved from the memorandum alone. Advocate-drawn; not court-issued.',
        'fields': ['court', 'station', 'application number', 'year', 'suit number', 'plaintiff', 'defendant', 'date', 'signature', 'day', 'month', 'capacity', 'filing details'],
    },
    'record-of-appeal': {
        'title': 'Record of appeal',
        'description': 'Civil corpus format: record of appeal (pleadings, exhibits, evidence and proceedings below) prepared under the directions of the appellate court, indexed and paginated and certified by the proper officer; filed within the time directed by the court. Officer/advocate-drawn; certification by the court officer.',
        'fields': ['court', 'station', 'application number', 'year', 'suit number', 'applicant', 'respondent', 'day', 'month', 'signature', 'capacity', 'filing details'],
    },
    'notice-of-withdrawal-of-appeal': {
        'title': 'Notice of withdrawal of appeal',
        'description': 'Civil corpus format: notice of withdrawal of an appeal under the withdrawal provisions of the appellate rules, identifying the appeal and praying for the appeal to be withdrawn subject to any order as to costs. Advocate-drawn; not court-issued.',
        'fields': ['court', 'station', 'application number', 'year', 'suit number', 'applicant', 'respondent', 'day', 'month', 'signature', 'capacity', 'filing details'],
    },
    'notice-of-withdrawal-civil': {
        'title': 'Notice of withdrawal (civil corpus format)',
        'description': 'Civil corpus format: notice of withdrawal of a suit, application, appeal or pleading, under the withdrawal provisions of the Civil Procedure Rules, praying for withdrawal subject to any order as to costs. Advocate-drawn; not court-issued.',
        'fields': ['court', 'station', 'application number', 'year', 'suit number', 'applicant', 'respondent', 'day', 'month', 'signature', 'capacity', 'filing details'],
    },
    'eccmis-hearing-notice': {
        'title': 'Hearing notice',
        'description': 'Civil corpus format: hearing notice requiring the named party to attend the hearing at the time and place stated, issued/served in accordance with the timelines and practice of the court. Party/court/advocate as directed; not to be issued with an unauthorised date.',
        'fields': ['court', 'station', 'application number', 'year', 'suit number', 'applicant', 'respondent', 'day', 'month', 'signature', 'capacity', 'filing details'],
    },
    'fixed-for-mention': {
        'title': 'Notice that the matter is fixed for mention',
        'description': 'Civil corpus format: notice informing parties that the matter is fixed for mention for directions or compliance, with the date stated; service per the rules and the timelines directed. Party/advocate-drawn; not court-issued.',
        'fields': ['court', 'station', 'application number', 'year', 'suit number', 'applicant', 'respondent', 'day', 'month', 'signature', 'capacity', 'filing details'],
    },
    'request-for-hearing-date': {
        'title': 'Request for hearing date',
        'description': 'Civil corpus format: written request to the court for a hearing date, indicating readiness, the time required and the parties’ availability, filed in good faith. Party/advocate-drawn; not court-issued.',
        'fields': ['court', 'station', 'application number', 'year', 'suit number', 'applicant', 'respondent', 'day', 'month', 'signature', 'capacity', 'filing details'],
    },
    'court-directions': {
        'title': 'Court directions',
        'description': 'Civil corpus format: directions sought or issued on the conduct of the matter (timelines, compliance, hearing, disclosure), recorded by the registrar/court; adherence mandatory. Registry-entered direction, recorded by the court.',
        'fields': ['court', 'station', 'application number', 'year', 'suit number', 'applicant', 'respondent', 'day', 'month', 'signature', 'capacity', 'filing details'],
    },
    'notice-of-instructions': {
        'title': 'Notice of instructions',
        'description': 'Civil corpus format: advocate’s notice to the former advocate and/or the court of instructions to act or to cease to act, and to the client, preserving the rights of the parties as to service and correspondence. Advocate-drawn; not court-issued.',
        'fields': ['court', 'station', 'application number', 'year', 'suit number', 'applicant', 'respondent', 'day', 'month', 'signature', 'capacity', 'filing details'],
    },
    'notice-of-change-of-advocates': {
        'title': 'Notice of change of advocates',
        'description': 'Civil corpus format: notice of change of advocates, stating the incoming advocate’s name and address for service and revoking the former advocate, as required by the rules on change and retirement of advocates. Advocate-drawn; not court-issued.',
        'fields': ['court', 'station', 'application number', 'year', 'suit number', 'applicant', 'respondent', 'day', 'month', 'signature', 'capacity', 'filing details'],
    },
    'notice-civil': {
        'title': 'Notice of hearing and service (civil corpus format)',
        'description': 'Civil corpus format: notice in a civil matter stating the fixed hearing date, time and place and the documents served with proof of service; requires attendance; does not enlarge or shorten time. Party/advocate-drawn; not court-issued.',
        'fields': ['court', 'station', 'application number', 'year', 'suit number', 'applicant', 'respondent', 'day', 'month', 'signature', 'capacity', 'filing details'],
    },
    'letter-civil': {
        'title': 'Letter to the court on the conduct of the matter (civil corpus format)',
        'description': 'Civil corpus format: one-purpose letter to the court or registry placing a fact or compliance update on the record, or requesting an administrative act; not a vehicle for orders (move by application instead). Advocate-drawn; not court-issued.',
        'fields': ['court', 'station', 'application number', 'year', 'suit number', 'applicant', 'respondent', 'day', 'month', 'signature', 'capacity', 'filing details'],
    },
    'agreement-civil': {
        'title': 'Agreement in settlement filed in the proceedings (civil corpus format)',
        'description': 'Civil corpus format: settlement agreement filed in the proceedings, with operative payment/performance terms, releases, costs and an enforcement mechanism (adoption as a consent order or agreed disposal). Party-drawn; adopted by the court if consent is sought.',
        'fields': ['court', 'station', 'application number', 'year', 'suit number', 'applicant', 'respondent', 'day', 'month', 'signature', 'capacity', 'filing details'],
    },
    'consent-civil': {
        'title': 'Consent for adoption as consent order (civil corpus format)',
        'description': 'Civil corpus format: signed consent of all parties providing for adoption of the settlement as a consent order in imperative terms, with default consequence, enforcement route and an express costs term. Party-drawn; adopted by the court.',
        'fields': ['court', 'station', 'application number', 'year', 'suit number', 'applicant', 'respondent', 'day', 'month', 'signature', 'capacity', 'filing details'],
    },
    'licence-civil': {
        'title': 'Licence relied on in the proceedings (civil corpus format)',
        'description': 'Civil corpus format: licence/permit filed as evidence of the parties’ rights and obligations (issuing authority, term, scope, conditions, compliance), in its identified procedural role. Party-drawn; not court-issued.',
        'fields': ['court', 'station', 'application number', 'year', 'suit number', 'applicant', 'respondent', 'day', 'month', 'signature', 'capacity', 'filing details'],
    },
    'unclassified-filing': {
        'title': 'Untyped / OCR-garbled filing (catch-all civil corpus format)',
        'description': 'Civil corpus format: catch-all format for civil filings in the checkpoint whose title cannot be resolved by OCR (untyped index entries, OCR-garbled stems or filings with no discernible heading); publishes the generic caption, component blocks and signature/service block such filings carry. Cannot be safely attributed to one family; read the actual filing and apply the nearest archetype before acting. Party/advocate-drawn unless it is a court-issued instrument.',
        'fields': ['court', 'station', 'application number', 'year', 'suit number', 'applicant', 'respondent', 'day', 'month', 'signature', 'capacity', 'filing details'],
    },
}
