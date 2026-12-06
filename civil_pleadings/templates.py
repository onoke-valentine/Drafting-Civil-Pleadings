"""Structured document skeletons for retrieval-assisted drafting.

These are illustrative drafting aids, not authoritative forms or legal advice.
Each section is deliberately a separate retrieval and review unit.
"""
import re
from .catalog import TEMPLATES
from .performance_contract import SECTIONS as PERFORMANCE_SECTIONS
from .series_loan import SECTIONS as SERIES_LOAN_SECTIONS
from .garnishee_application import SECTIONS as GARNISHEE_SECTIONS
from .interdiction_injunction import SECTIONS as INTERDICTION_SECTIONS
from .import_clearance_injunction import SECTIONS as IMPORT_CLEARANCE_SECTIONS
from .amend_plaint_application import SECTIONS as AMEND_PLAINT_SECTIONS
from .import_interim_motion import SECTIONS as IMPORT_INTERIM_SECTIONS
from .small_claim_stay import SECTIONS as SMALL_CLAIM_STAY_SECTIONS
from .consent_execution_interim import SECTIONS as CONSENT_INTERIM_SECTIONS
from .appeal_interim_summons import SECTIONS as APPEAL_INTERIM_SECTIONS
from .amend_motion_application import SECTIONS as AMEND_MOTION_SECTIONS
from .execution_service_summons import SECTIONS as EXECUTION_NOTICE_SECTIONS
from .default_execution_stay import SECTIONS as DEFAULT_EXECUTION_STAY_SECTIONS
from .show_cause_substituted_service import SECTIONS as SHOW_CAUSE_SUBSTITUTED_SERVICE_SECTIONS
from .security_costs_chamber_summons import SECTIONS as SECURITY_COSTS_CHAMBER_SUMMONS_SECTIONS
from .leave_to_appeal_motion import SECTIONS as LEAVE_TO_APPEAL_MOTION_SECTIONS
from .reinstatement_motion import SECTIONS as REINSTATEMENT_MOTION_SECTIONS
from .social_media_injunction import SECTIONS as SOCIAL_MEDIA_INJUNCTION_SECTIONS
from .shareholder_derivative_injunction import SECTIONS as SHAREHOLDER_DERIVATIVE_INJUNCTION_SECTIONS
from .set_aside_taxation_motion import SECTIONS as SET_ASIDE_TAXATION_SECTIONS
from .set_aside_ex_parte_motion import SECTIONS as SET_ASIDE_EX_PARTE_SECTIONS
from .enlarge_time_defence_motion import SECTIONS as ENLARGE_TIME_DEFENCE_SECTIONS
from .security_costs_appeal_motion import SECTIONS as SECURITY_COSTS_APPEAL_SECTIONS
from .stay_execution_appeal_motion import SECTIONS as STAY_EXECUTION_APPEAL_SECTIONS
from .stay_execution_submissions import SECTIONS as STAY_EXECUTION_SUBMISSIONS_SECTIONS
from .substituted_service_submissions import SECTIONS as SUBSTITUTED_SERVICE_SUBMISSIONS_SECTIONS
from .appeal_strike_out_motion import SECTIONS as APPEAL_STRIKE_OUT_SECTIONS
from .election_petition_appeal_strike_out_motion import SECTIONS as ELECTION_PETITION_APPEAL_STRIKE_OUT_SECTIONS
from .attachment_before_judgment_summons import SECTIONS as ATTACHMENT_BEFORE_JUDGMENT_SUMMONS_SECTIONS
from .administrator_ad_litem_execution_motion import SECTIONS as ADMINISTRATOR_AD_LITEM_EXECUTION_SECTIONS
from .execution_stay_reply_affidavit import SECTIONS as EXECUTION_STAY_REPLY_AFFIDAVIT_SECTIONS
from .taxation_bill_of_costs_submissions import SECTIONS as TAXATION_BILL_OF_COSTS_SUBMISSIONS_SECTIONS
from .small_claims_demand_notice import SECTIONS as SMALL_CLAIMS_DEMAND_NOTICE_SECTIONS
from .change_of_advocates_notice import SECTIONS as CHANGE_OF_ADVOCATES_NOTICE_SECTIONS
from .summary_suit_set_aside_summons import SECTIONS as SUMMARY_SUIT_SET_ASIDE_SUMMONS_SECTIONS
from .contempt_court_motion import SECTIONS as CONTEMPT_COURT_MOTION_SECTIONS
from .election_petition_po_submissions_respondent import SECTIONS as ELECTION_PETITION_PO_SUBMISSIONS_RESPONDENT_SECTIONS
from .election_petition_po_submissions_petitioner import SECTIONS as ELECTION_PETITION_PO_SUBMISSIONS_PETITIONER_SECTIONS
from .execution_application_decree import SECTIONS as EXECUTION_APPLICATION_DECREE_SECTIONS
from .execution_show_cause_notice import SECTIONS as EXECUTION_SHOW_CAUSE_NOTICE_SECTIONS
from .taxation_hearing_notice import SECTIONS as TAXATION_HEARING_NOTICE_SECTIONS
from .notice_of_withdrawal import SECTIONS as NOTICE_OF_WITHDRAWAL_SECTIONS
from .taxation_application import SECTIONS as TAXATION_APPLICATION_SECTIONS
from .taxation_opposition_submissions import SECTIONS as TAXATION_OPPOSITION_SUBMISSIONS_SECTIONS
from .taxation_rejoinder_submissions import SECTIONS as TAXATION_REJOINDER_SUBMISSIONS_SECTIONS
from .preliminary_points_of_law_submissions import SECTIONS as PRELIMINARY_POINTS_OF_LAW_SUBMISSIONS_SECTIONS
from .constitutional_notice_of_presentation import SECTIONS as CONSTITUTIONAL_NOTICE_OF_PRESENTATION_SECTIONS
from .consent_judgment_execution_application import SECTIONS as CONSENT_JUDGMENT_EXECUTION_APPLICATION_SECTIONS
from .small_claims_execution_application import SECTIONS as SMALL_CLAIMS_EXECUTION_APPLICATION_SECTIONS
from .substituted_party_submissions import SECTIONS as SUBSTITUTED_PARTY_SUBMISSIONS_SECTIONS
from .interim_administrators_opposition import SECTIONS as INTERIM_ADMINISTRATORS_OPPOSITION_SECTIONS
from .respondent_reply_affidavit import SECTIONS as RESPONDENT_REPLY_AFFIDAVIT_SECTIONS
from .reinstate_appeal_submissions import SECTIONS as REINSTATE_APPEAL_SUBMISSIONS_SECTIONS
from .stay_execution_opposition import SECTIONS as STAY_EXECUTION_OPPOSITION_SECTIONS
from .interim_escrow_submissions import SECTIONS as INTERIM_ESCROW_SUBMISSIONS_SECTIONS
from .reopening_opposition_affidavit import SECTIONS as REOPENING_OPPOSITION_AFFIDAVIT_SECTIONS
from .administrator_pendente_lite_opposition import SECTIONS as ADMINISTRATOR_PENDENTE_LITE_OPPOSITION_SECTIONS
from .stay_proceedings_motion import SECTIONS as STAY_PROCEEDINGS_MOTION_SECTIONS
from .stay_leave_appeal_motion import SECTIONS as STAY_LEAVE_APPEAL_MOTION_SECTIONS
from .administrator_ad_litem_motion import SECTIONS as ADMINISTRATOR_AD_LITEM_MOTION_SECTIONS
from .set_aside_non_service_submissions import SECTIONS as SET_ASIDE_NON_SERVICE_SECTIONS
from .bill_of_costs_taxation import SECTIONS as BILL_OF_COSTS_TAXATION_SECTIONS
from .counterclaim_strike_out_opposition import SECTIONS as COUNTERCLAIM_STRIKE_OUT_OPPOSITION_SECTIONS
from .security_guard_injury import SECTIONS as SECURITY_INJURY_SECTIONS
from .hospital_treatment_debt import SECTIONS as HOSPITAL_DEBT_SECTIONS
from .registrar_appointment import SECTIONS as REGISTRAR_SECTIONS
from .outdoor_advertising_refund import SECTIONS as OUTDOOR_REFUND_SECTIONS
from .gps_subscription_plaint import SECTIONS as GPS_SUBSCRIPTION_SECTIONS
from .perimeter_wall_contract import SECTIONS as PERIMETER_WALL_SECTIONS
from .attorney_loan_plaint import SECTIONS as ATTORNEY_LOAN_SECTIONS
from .land_sale_balance import SECTIONS as LAND_SALE_BALANCE_SECTIONS
from .shop_goods_trespass import SECTIONS as SHOP_GOODS_SECTIONS
from .agency_marketing_refund import SECTIONS as AGENCY_MARKETING_SECTIONS
from .fatal_security_shooting import SECTIONS as FATAL_SECURITY_SECTIONS
from .treatment_misrepresentation import SECTIONS as TREATMENT_MISREPRESENTATION_SECTIONS
from .pledged_vehicle_loan import SECTIONS as PLEDGED_LOAN_SECTIONS
from .undelivered_vehicle import SECTIONS as UNDELIVERED_VEHICLE_SECTIONS
from .electronic_service_affidavit import SECTIONS as ELECTRONIC_SERVICE_SECTIONS
from .two_loan_claim import PLAINT as TWO_LOAN_PLAINT, AFFIDAVIT as TWO_LOAN_AFFIDAVIT, EVIDENCE as TWO_LOAN_EVIDENCE
from .salary_loan import PLAINT as SALARY_PLAINT, AFFIDAVIT as SALARY_AFFIDAVIT
from .motions import DOCUMENTS as PAIRED_APPLICATION_DOCUMENTS, PAIRS as APPLICATION_PAIRS
from .insurance_premium_plaint import SECTIONS as INSURANCE_PREMIUM_SECTIONS
from .summary_default_application import SECTIONS as SUMMARY_DEFAULT_SECTIONS
from .vehicle_price_plaint import SECTIONS as VEHICLE_PRICE_SECTIONS
from .mortgage_sale_plaint import SECTIONS as MORTGAGE_SALE_SECTIONS
from .unpaid_parts_plaint import SECTIONS as UNPAID_PARTS_SECTIONS
from .execution_service_plaint import SECTIONS as EXECUTION_SERVICE_SECTIONS
from .fatal_accident_plaint import SECTIONS as FATAL_ACCIDENT_SECTIONS
from .employment_defamation import SECTIONS as EMPLOYMENT_DEFAMATION_SECTIONS
from .utility_dispute import SECTIONS as UTILITY_DISPUTE_SECTIONS
from .conditional_offer_defence import SECTIONS as OFFER_DEFENCE_SECTIONS
from .project_funds_defence import SECTIONS as PROJECT_DEFENCE_SECTIONS
from .chattel_templates import SUMMONS, AFFIDAVIT, section_records
from .family_source import PLAINT as FAMILY_PLAINT, EVIDENCE as FAMILY_EVIDENCE
from .disability_source import SECTIONS as DISABILITY_SECTIONS
from .vehicle_dispute import DEFENCE as VEHICLE_DEFENCE, REPLY as VEHICLE_REPLY, EVIDENCE as VEHICLE_EVIDENCE
from .loan_dispute import SECTIONS as LOAN_SECTIONS
from .wrongful_arrest import SECTIONS as ARREST_SECTIONS, EVIDENCE_SECTIONS as ARREST_EVIDENCE_SECTIONS
from .land_sale import SECTIONS as LAND_SALE_SECTIONS
from .park_eviction import SECTIONS as PARK_SECTIONS
from .estate_account import SECTIONS as ESTATE_ACCOUNT_SECTIONS
from .vehicle_sale_evidence import SECTIONS as VEHICLE_SALE_EVIDENCE_SECTIONS
from .property_rates import SECTIONS as RATES_SECTIONS, EVIDENCE_SECTIONS as RATES_EVIDENCE_SECTIONS
from .batch_plaints import DATA as BATCH_PLAINTS
from .arrest_warrant_execution import SECTIONS as ARREST_WARRANT_EXECUTION_SECTIONS
from .arrest_warrant_renewal_application import SECTIONS as ARREST_WARRANT_RENEWAL_SECTIONS
from .bailiff_recommendation_letter import SECTIONS as BAILIFF_RECOMMENDATION_LETTER_SECTIONS
from .garnishee_reply_affidavit_insolvency import SECTIONS as GARNISHEE_REPLY_AFFIDAVIT_INSOLVENCY_SECTIONS
from .insolvency_liquidation_petition import SECTIONS as INSOLVENCY_LIQUIDATION_PETITION_SECTIONS
from .show_cause_government_objection_submissions import SECTIONS as SHOW_CAUSE_GOVERNMENT_OBJECTION_SECTIONS
from .show_cause_reply_submissions_applicant import SECTIONS as SHOW_CAUSE_REPLY_SUBMISSIONS_APPLICANT_SECTIONS
from .representative_action_chamber_summons import SECTIONS as REPRESENTATIVE_ACTION_CHAMBER_SUMMONS_SECTIONS
from .representative_action_supporting_affidavit import SECTIONS as REPRESENTATIVE_ACTION_SUPPORTING_AFFIDAVIT_SECTIONS
from .motor_vehicle_declaration_transfer import SECTIONS as MOTOR_VEHICLE_DECLARATION_TRANSFER_SECTIONS
from .trial_bundle_document_list import SECTIONS as TRIAL_BUNDLE_DOCUMENT_LIST_SECTIONS
from .eviction_order_application import SECTIONS as EVICTION_ORDER_APPLICATION_SECTIONS
from .eviction_notice import SECTIONS as EVICTION_NOTICE_SECTIONS
from .bailiff_return_of_warrant_letter import SECTIONS as BAILIFF_RETURN_OF_WARRANT_LETTER_SECTIONS
from .warrant_of_attachment_sale import SECTIONS as WARRANT_OF_ATTACHMENT_SALE_SECTIONS
from .stay_execution_opposition_submissions import SECTIONS as STAY_EXECUTION_OPPOSITION_SUBMISSIONS_SECTIONS
from .judicial_review_notice_motion import SECTIONS as JUDICIAL_REVIEW_NOTICE_MOTION_SECTIONS
from .human_rights_enforcement_motion import SECTIONS as HUMAN_RIGHTS_ENFORCEMENT_MOTION_SECTIONS
from .caveat_removal_motion import SECTIONS as CAVEAT_REMOVAL_MOTION_SECTIONS
from .vehicle_seizure_release_motion import SECTIONS as VEHICLE_SEIZURE_RELEASE_MOTION_SECTIONS
from .mental_health_adjudication_motion import SECTIONS as MENTAL_HEALTH_ADJUDICATION_MOTION_SECTIONS
from .nira_disclosure_motion import SECTIONS as NIRA_DISCLOSURE_MOTION_SECTIONS
from .distress_for_rent_certificate_motion import SECTIONS as DISTRESS_FOR_RENT_CERTIFICATE_MOTION_SECTIONS
from .tenant_lockout_re_entry_motion import SECTIONS as TENANT_LOCKOUT_RE_ENTRY_MOTION_SECTIONS
from .review_of_decree_motion import SECTIONS as REVIEW_OF_DECREE_MOTION_SECTIONS
from .election_petition_expunge_affidavits_submissions import SECTIONS as ELECTION_PETITION_EXPUNGE_AFFIDAVITS_SUBMISSIONS_SECTIONS

SOURCE = 'https://judiciary.go.ug/files/downloads/Civil%20Proceedings.pdf'
PATTERN = re.compile(r'\{\{([^{}]+)\}\}')

# Section text is document text; instructions explain what evidence goes in it.
SPECS = {
'land-witness-statement': [
 ('Witness introduction', 'I, {{witness}} of {{witness address}}, do state as follows:', 'Identify the witness and an appropriate address for service. Never publish an actual person’s identity in this template.'),
 ('Identity and capacity', '1. That I am {{witness capacity}} and make this statement in that capacity.\n\n2. That my relevant personal background is {{witness background}}.', 'Give the witness’s capacity and only relevant identifying background. Confirm the current requirements for a witness statement.'),
 ('Relationships and family background', '3. That the relationship between the parties is {{parties relationship}}.\n\n4. That the relevant family background is {{family background}}.', 'Explain relationships only to the extent relevant. Use consistent aliases for each individual.'),
 ('Earlier history and land origins', '5. That the relevant earlier history is {{earlier history}}.\n\n6. That the account of the origin or acquisition of the land is {{land origins}}.', 'Set out a chronological account and clearly distinguish what the witness saw from information received from others.'),
 ('Occupation and customary context', '7. That the relevant occupation, habitation and use of the land are {{occupation and use}}.\n\n8. That the relevant customary practices, if any, are {{customary practices}}.', 'Describe the events in chronological order. Explain the source of knowledge; do not assume a customary practice applies.'),
 ('Boundaries and subsequent occupation', '9. That the relevant boundaries or landmarks are {{boundaries}}.\n\n10. That the subsequent occupation and use are {{subsequent occupation}}.', 'Identify land and boundaries accurately in a real case. The public illustration intentionally omits actual landmarks and property identifiers.'),
 ('Family movements and management', '11. That the relevant movements or use by family members are {{family movements}}.\n\n12. That the account of management, inheritance or succession is {{management and succession}}.', 'Give separate paragraphs for relevant events and participants. Verify any legal status or succession claim independently.'),
 ('Later events and alleged interference', '13. That the material later events are {{later events}}.\n\n14. That the alleged interference is {{alleged interference}}.', 'Describe what happened, when, how the witness knows it and any supporting evidence. Do not present allegations as established findings.'),
 ('Report and mediation', '15. That the relevant report and mediation history is {{report and mediation}}.\n\n16. That the account of any settlement or arrangement is {{settlement account}}.', 'Distinguish a report, a proposal and a concluded agreement. Identify available records without disclosing real case numbers or names.'),
 ('Later dispute and present use', '17. That the subsequent dispute is {{later dispute}}.\n\n18. That the current use of the land is {{present use}}.', 'Set out later events and use separately. Replace actual dates, locations, measurements and distinctive facts in any public copy.'),
 ('Position and verification', '19. That my position on the matters in dispute is {{witness position}}.\n\n20. That {{truth statement}}.', 'State only evidence the witness can properly give; review whether requests for relief belong in the pleading rather than the statement.'),
 ('Jurat or signature block', 'SWORN / SIGNED by {{witness}} at {{jurat}}\n\n________________________\nDEPONENT / WITNESS\n\nBEFORE ME: {{commissioner}}', 'The source appears to contain a jurat. Verify whether the applicable court requires a sworn affidavit or an ordinary witness statement. Never simulate an actual signature or oath.'),
 ('Filing details', 'DRAWN AND FILED BY:\n{{filing address}}', 'Insert the authorised drafter and service details only in a real filing. No source lawyer or contact details are reproduced here.'),
 ('Translation certificate', 'CERTIFICATE OF TRANSLATION\n\nI, {{translator}}, certify as follows: {{translation certificate}}.\n\n________________________\nTRANSLATOR', 'Use only if translation actually occurred and the form is appropriate. Record the languages, interpreter’s competence, reading back and acknowledgement where applicable. Never fabricate a certificate.'),
],
'notice-intention-to-sue': [('Address and reference','TO: {{recipient}}\nDATE: {{date}}','Insert the recipient’s correct name and address and the date of the notice.'),('Client and history','We act for {{client}}. The relevant facts are: {{facts}}.','Give the client’s name and the material events in chronological order.'),('Complaint and request','Our client complains that {{complaint}}. The action requested is {{demand}}. Please respond to {{response details}}.','Describe the alleged wrong and the requested action, response channel and verified period.'),('Close','Yours faithfully,\n{{signature}}','Insert the sender’s name and capacity; do not fabricate a signature.')],
'plaint': [('Parties','1. The plaintiff and defendant are described as follows: {{parties}}.','State identity, capacity, addresses and any representation relevant to each party.'),('Claim','2. The plaintiff claims {{claim}}.','Identify the cause and claim, including amounts and their basis where applicable.'),('Material facts','3. The material facts are: {{facts}}.','Plead numbered chronological facts, breach, loss and annexures; add subparagraphs as needed.'),('Jurisdiction','4. This court has jurisdiction because {{jurisdiction}}.','State the facts supporting territorial and monetary jurisdiction.'),('Prayer','WHEREFORE the plaintiff seeks: {{relief}}.','Set out each remedy, particularised special damages, interest basis and costs as applicable.')],
'summary-plaint': [('Parties','1. The parties and their addresses are: {{parties}}.','State names, capacity and service particulars.'),('Summary claim','2. The plaintiff claims {{claim}} under summary procedure.','Identify the liquidated claim and check that the summary route is available.'),('Facts','3. The relevant agreement, advance, due date and alleged default are: {{facts}}.','Give transaction chronology, calculations, payments and referenced documents.'),('Jurisdiction','4. The jurisdictional facts are: {{jurisdiction}}.','Identify the territorial and monetary basis.'),('Prayer','WHEREFORE the plaintiff seeks {{relief}}.','Specify the amount, basis for interest and costs as appropriate.')],
'plaint-evidence': [('Evidence','SUMMARY OF EVIDENCE\n{{summary of evidence}}','Explain what evidence establishes each material issue.'),('Documents','LIST OF DOCUMENTS\n{{documents}}','Identify each document by title, date and relevance.'),('Witnesses','LIST OF WITNESSES\n{{witnesses}}','Identify witnesses and the matters each can address.'),('Authorities','LIST OF AUTHORITIES\n{{authorities}}','Provide accurate, verified current citations, not invented cases.')],
'summary-evidence': [('Evidence','SUMMARY OF EVIDENCE\n{{summary of evidence}}','Explain the evidence supporting the liquidated debt and calculation.'),('Documents','LIST OF DOCUMENTS\n{{documents}}','List the agreement and other relevant records with dates.'),('Witnesses','LIST OF WITNESSES\n{{witnesses}}','Identify witnesses and the evidence they can give.'),('Authorities','LIST OF AUTHORITIES\n{{authorities}}','List verified current authorities relevant to this claim.')],
'defence-evidence': [('Evidence','SUMMARY OF EVIDENCE\n{{summary of evidence}}','Summarise evidence supporting each disputed issue and defence.'),('Documents','LIST OF DOCUMENTS\n{{documents}}','Identify relevant defence records, dates and descriptions.'),('Witnesses','LIST OF WITNESSES\n{{witnesses}}','List the witnesses and their expected evidence.'),('Authorities','LIST OF AUTHORITIES\n{{authorities}}','List precise, verified current authorities.')],
'defence': [('Responses','1. In response to the plaint: {{response to allegations}}.','Address each numbered allegation specifically; distinguish admissions, denials and matters not admitted.'),('Defence facts','2. The defendant relies on the following material facts and defences: {{defence facts}}.','Provide the factual basis for each defence, relevant dates and referenced documents.'),('Prayer','WHEREFORE the defendant seeks {{relief}}.','Specify dismissal, costs or other relief supported by the case.')],
'summons-defence': [('Addressee and claim','TO: {{recipient}}\nThe plaintiff’s claim is {{claim}}.','Identify the recipient and attached claim; check the court’s prescribed form.'),('Response','You are required to respond by {{response deadline}}. If you do not, {{consequence}}.','Insert the court-approved obligation and independently verified deadline and consequences; do not assume the source’s sample period.'),('Court issue','GIVEN under the hand and seal of the court: {{court seal}}','Reserved for authorised court issuance, signature and seal; never generate a seal.')],
'summary-summons': [('Addressee and claim','TO: {{recipient}}\nThe summary claim is {{claim}}.','Identify the defendant and the attached summary plaint and annexures.'),('Leave to defend','Apply for leave to defend by {{response deadline}}. If no application is made, {{consequence}}.','Verify the applicable time, method and consequence with current law and the court.'),('Court issue','GIVEN under the hand and seal of the court: {{court seal}}','Reserved for an authorised court officer; no generated signature or seal.')],
'hearing-notice': [('Notice','TO: {{recipient}}\nTAKE NOTICE that this matter is fixed for {{hearing date}} at {{hearing time}}, at {{hearing place}}.','Use the actual court-fixed date, time, venue and correctly identified recipient.'),('Attendance','If no appearance is made: {{consequence}}.','State the applicable consequence in the approved court form.'),('Court issue','GIVEN under the hand and seal of the court: {{court seal}}','Complete only through the authorised court process.')],
'verifying-affidavit': [('Identity','I, {{deponent}}, state on oath or affirmation that my capacity is {{capacity}}.','Identify the deponent, address and relationship to the claim.'),('Claim','1. The facts and amount of the claim within my knowledge are {{claim}}.','State the amount and how the deponent knows it, with relevant records.'),('Verification','2. I verify the relevant contents of the plaint as follows: {{verification}}.','Distinguish personal knowledge from information and identify its source.')],
'affidavit-service': [('Identity','I, {{deponent}}, state on oath or affirmation that my capacity is {{capacity}}.','Identify the process server and relevant authority.'),('Process','1. I received {{documents served}} for service on {{recipient}}.','Identify each document and person to be served.'),('Service','2. On {{service date}}, at {{service place}}, I served the documents by {{method}}.','Give identification, exact method, acknowledgment or refusal, witnesses and supporting annexures.'),('Truth','3. The foregoing is true to my knowledge except where a source is identified.','Disclose the source for facts not personally known.')],
'failed-service-affidavit': [('Identity','I, {{deponent}}, state on oath or affirmation that my capacity is {{capacity}}.','Identify the process server and authority.'),('Process','1. I was instructed to serve {{documents served}} on {{recipient}}.','Identify the documents and intended recipient.'),('Attempts','2. My attempts to serve the recipient were: {{attempts}}.','Chronologically detail each date, place, inquiry and result; do not say service succeeded if it did not.'),('Alternative','3. The factual basis for the proposed method is: {{proposed method}}.','Explain why the method is likely to bring the matter to the recipient’s attention; identify supporting evidence.')],
'leave-defend-affidavit': [('Identity','I, {{deponent}}, state on oath or affirmation that my capacity is {{capacity}}.','Identify deponent and relationship to the application.'),('Service','1. The facts about service and how I learned of the suit are {{service facts}}.','State dates, personal knowledge and the source of any information.'),('Defence','2. My proposed defence is based on {{defence facts}}.','Explain the factual defence, not merely a conclusion that it is good.'),('Annexures','3. The relevant documents are attached and marked as follows: {{annexures}}.','Identify and label actual records and any draft defence consistently.')],
'set-aside-affidavit': [('Identity','I, {{deponent}}, state on oath or affirmation that my capacity is {{capacity}}.','Identify the deponent and role.'),('Judgment','1. The judgment and execution details known to me are {{judgment details}}.','Identify the order, when it was discovered and any execution, with sources.'),('Service','2. The relevant service facts are {{service facts}}.','State the chronology and evidence of any service problem and explain delay.'),('Defence','3. The facts supporting my proposed defence are {{defence facts}}.','Explain a concrete proposed defence and identify supporting evidence.'),('Annexures','4. The relevant documents are attached and marked as follows: {{annexures}}.','Attach and label actual records and draft defence as appropriate.')],
'reinstatement-affidavit': [('Identity','I, {{deponent}}, state on oath or affirmation that my capacity is {{capacity}}.','Identify deponent and how the deponent knows the facts.'),('Dismissal','1. The suit was fixed for {{hearing date}} and the dismissal details are {{dismissal details}}.','State the hearing and order accurately and identify supporting records.'),('Absence','2. The reason for non-appearance was {{reason for absence}}.','Give a candid factual account and identify sources of information.'),('Subsequent steps','3. The subsequent chronology is {{timeline}}.','State when the dismissal was discovered and what was done thereafter; explain delay.')],
'substituted-service-motion': [('Orders','LET the court hear the application for {{orders sought}}.','Specify the documents, respondent and proposed alternative method; verify ex parte procedure.'),('Grounds','The grounds are {{grounds}}.','Summarise diligent attempts and why the proposed method is likely to give notice.'),('Support','This application is supported by {{supporting affidavit}}.','Identify the deponent and the supporting affidavit and annexures.')],
'leave-defend-motion': [('Orders','TAKE NOTICE that the applicant seeks {{orders sought}}.','Specify leave to defend and any costs order sought.'),('Grounds','The grounds are {{grounds}}.','Summarise the genuine proposed defence and any substantiated service issue.'),('Support','The application is supported by {{supporting affidavit}}.','Identify the affidavit and proposed defence where appropriate.')],
'set-aside-motion': [('Judgment','The judgment and decree concerned are {{judgment details}}.','Identify the order, date, court and any execution.'),('Orders','TAKE NOTICE that the applicant seeks {{orders sought}}.','Specify setting aside, leave and any appropriate stay or other execution relief.'),('Grounds','The grounds are {{grounds}}.','Identify factual and procedural grounds; explain timing and urgency.'),('Support','The application is supported by {{supporting affidavit}}.','Identify the affidavit and relevant annexures.')],
'reinstatement-motion': [('Dismissal','The order dismissing the suit is {{dismissal details}}.','Identify the suit, date, court and order.'),('Orders','TAKE NOTICE that the applicant seeks {{orders sought}}.','Specify setting aside dismissal, reinstatement and any costs relief.'),('Grounds','The grounds are {{grounds}}.','Summarise the reason for absence, subsequent action and any delay.'),('Support','The application is supported by {{supporting affidavit}}.','Identify the factual affidavit and documentary support.')],
'default-judgment': [('Service','The defendant was served on {{service date}}; proof is {{proof of service}}.','Identify the actual service and the affidavit or other proof on record.'),('Default','The alleged default is {{default}}.','Verify the current response period, computation, record and any extension before asserting default.'),('Application','The plaintiff applies for {{relief}}.','Identify the exact judgment, amount, interest and costs sought, with verified legal basis.')],
'originating-summons': [('Matter','IN THE MATTER OF {{property}} AND {{interest}}.','Identify the property, title and claimed mortgage or other interest accurately.'),('Questions','The questions for determination are: {{questions}}.','State each question separately, tied to the underlying facts and lawful procedure.'),('Relief','The relief sought is {{relief}}.','Specify the relief requested, subject to current mortgage law and required notices.'),('Support and issue','TO: {{defendant}}\n\nYOU ARE HEREBY REQUIRED, if you wish to be heard, to appear personally or through an advocate on {{hearing details}}, as directed by the court.\n\nThis originating summons is supported by {{supporting affidavit}}.\n\nGIVEN under the hand and seal of the court: {{court seal}}.','Identify an affidavit by a knowledgeable person and leave court issue and seal to the authorised officer.')],
}


# More detailed fillable structures based on the corresponding source examples.
# Every bracketed fact remains a placeholder until supported by case materials.
DETAILS = {
'notice-intention-to-sue': {
 'Address and reference': 'OUR REFERENCE: {{reference}}\nDATE: {{date}}\n\nTO: {{recipient}}\n\nDear Sir / Madam,\n\nRE: NOTICE OF INTENTION TO SUE',
 'Client and history': 'We act for and on behalf of {{client}}, who instructs us as follows:\n\n{{facts}}',
 'Complaint and request': 'Our client is aggrieved by {{complaint}}.\n\nTAKE NOTICE that our client requests {{demand}}. Please respond using {{response details}}.\n\nIf the matter is not resolved, our client may consider appropriate proceedings, subject to legal advice and applicable notice requirements.',
},
'plaint': {
 'Parties': '1. The plaintiff is {{plaintiff description}}. The address for service is {{plaintiff address}}.\n\n2. The defendant is {{defendant description}}. The information relevant to service is {{defendant address}}.\n\nAdditional details concerning the parties: {{parties}}.',
 'Claim': '3. The plaintiff claims {{claim}}.',
 'Material facts': '4. The material facts giving rise to the claim are as follows:\n\n(a) {{transaction or background}}.\n(b) {{obligation or duty}}.\n(c) {{breach or wrongful act}}.\n(d) {{loss and damage}}.\n(e) {{demand or notice}}.\n\nFurther particulars and relevant annexures: {{facts}}.',
 'Jurisdiction': '5. The facts establishing the jurisdiction of this court are {{jurisdiction}}.',
 'Prayer': 'WHEREFORE the plaintiff prays for judgment against the defendant for:\n\n{{relief}}.\n\n[Set out each remedy in a separate subparagraph, including a supported interest basis and costs where applicable.]',
},
'summary-plaint': {
 'Parties': '1. The parties, their capacities and addresses for service are: {{parties}}.',
 'Summary claim': '2. The plaintiff claims {{claim}} under summary procedure. The basis for using this procedure is {{summary procedure basis}}.',
 'Facts': '3. The facts giving rise to the claim are:\n\n(a) {{agreement details}}.\n(b) {{advance or performance}}.\n(c) {{repayment terms and due date}}.\n(d) {{default and demands}}.\n(e) {{payments and balance calculation}}.\n\nFurther particulars and annexures: {{facts}}.',
 'Jurisdiction': '4. The jurisdictional facts are {{jurisdiction}}.',
 'Prayer': 'WHEREFORE the plaintiff prays for judgment for:\n\n{{relief}}.\n\n[Set out the liquidated sum, interest basis and costs as applicable.]',
},
'defence': {
 'Responses': '1. In response to the plaint, the defendant states as follows:\n\n{{response to allegations}}.\n\n[Address each paragraph separately, stating what is admitted, denied or explained.]',
 'Defence facts': '2. The material facts on which the defendant relies are {{defence facts}}.\n\n3. The specific grounds of defence and supporting particulars are {{defence particulars}}.\n\n4. The relevant documents and annexures are {{defence documents}}.',
 'Prayer': 'WHEREFORE the defendant prays for {{relief}}.',
},
'summons-defence': {'Addressee and claim': 'TO: {{recipient}}\n\nWHEREAS the plaintiff has instituted this suit upon the claim {{claim}}, particulars of which appear in the attached plaint.', 'Response': 'YOU ARE HEREBY REQUIRED to file a defence as directed by the court: {{response deadline}}.\n\nSHOULD YOU FAIL to respond as required, {{consequence}}.'},
'summary-summons': {'Addressee and claim': 'TO: {{recipient}}\n\nWHEREAS the plaintiff has instituted a summary suit upon the claim {{claim}}, particulars of which are set out in the attached plaint and annexures.', 'Leave to defend': 'YOU ARE HEREBY REQUIRED to apply for leave to appear and defend in the manner and by the date required: {{response deadline}}.\n\nSHOULD YOU FAIL to do so, {{consequence}}.'},
'hearing-notice': {'Notice': 'TO: {{recipient}}\n\nTAKE NOTICE that this matter has been fixed for hearing on {{hearing date}}, at {{hearing time}}, at {{hearing place}}, or as otherwise directed by the court.', 'Attendance': 'If no appearance is made by you or a person authorised to act on your behalf: {{consequence}}.'},
'originating-summons': {'Matter': 'IN THE MATTER OF {{property}}\n\nAND IN THE MATTER OF {{interest}}', 'Questions': 'The applicant seeks determination of the following questions:\n\n{{questions}}.\n\n[Set out each question separately, including the particular debt and property if relevant.]', 'Relief': 'The relief sought is {{relief}}.\n\n[Identify each order and costs sought. Verify that this procedure and remedy are available.]'},
}

DETAILS.update({
    'affidavit-service': {
        'Process': '1. I am the process server identified above and received {{documents served}} for service upon {{recipient}} on {{date process received}}.',
        'Service': '2. On {{service date}}, I went to {{service place}} for the purpose of service.\n\n3. I identified the recipient and effected service as follows: {{method}}.\n\n4. The recipient’s response, acknowledgement or refusal, and any identifying witness were: {{service response and witnesses}}.\n\n5. A copy of the proof of service is attached and marked as follows: {{service annexures}}.',
    },
    'failed-service-affidavit': {
        'Attempts': '2. My attempts to locate and personally serve the respondent were as follows:\n\n{{attempts}}.\n\n3. The enquiries made and persons who provided information were: {{service enquiries}}.',
        'Alternative': '4. I believe the following proposed method may bring the process to the respondent’s attention because {{proposed method}}.\n\n5. I refer to the following records of my attempts: {{attempt records}}.',
    },
    'verifying-affidavit': {
        'Claim': '1. I am familiar with the facts of the claim in my stated capacity.\n\n2. The facts and amount of the claim within my knowledge are {{claim}}.\n\n3. The documents supporting those facts are attached and marked as follows: {{claim annexures}}.',
        'Verification': '4. I verify the relevant contents of the plaint as follows: {{verification}}.\n\n5. Facts stated on information and belief and their sources, if any, are: {{information sources}}.',
    },
    'leave-defend-affidavit': {
        'Service': '1. The facts about service and how I learned of the suit are {{service facts}}.\n\n2. The relevant dates and sources of my information are {{information sources}}.',
        'Defence': '3. My proposed defence is based on {{defence facts}}.\n\n4. The evidence supporting that defence is {{defence evidence}}.',
    },
    'set-aside-affidavit': {
        'Judgment': '1. The judgment and execution details known to me are {{judgment details}}.\n\n2. I learned of these matters on {{discovery details}}.',
        'Service': '3. The relevant service facts are {{service facts}}.\n\n4. The steps I took after learning of the judgment, and any explanation for delay, are {{steps and delay}}.',
    },
    'reinstatement-affidavit': {
        'Absence': '2. The reason for non-appearance was {{reason for absence}}.\n\n3. The persons and records supporting this account are {{supporting sources}}.',
        'Subsequent steps': '4. The subsequent chronology is {{timeline}}.\n\n5. The steps taken to prosecute the suit and the explanation of any delay are {{steps and delay}}.',
    },
    'default-judgment': {
        'Service': 'The defendant was served with {{served process}} on {{service date}}. Proof of service on the court record is {{proof of service}}.',
        'Default': 'The applicable response period and how it was calculated are {{deadline calculation}}. The alleged default, after checking the court record for an application or extension, is {{default}}.',
        'Application': 'The plaintiff therefore applies for judgment for {{relief}}, on the verified procedural basis {{legal basis}}.\n\n[The entry of judgment is reserved for the authorised court officer.]',
    },
})

# Affidavits and applications retain their own fact-specific paragraphs while
# including the introductory and formal structure shown in the source.
for _slug in ('substituted-service-motion', 'leave-defend-motion', 'set-aside-motion', 'reinstatement-motion'):
    DETAILS.setdefault(_slug, {}).update({
        'Orders': 'TAKE NOTICE that the court will be moved on {{hearing details}} for the following orders:\n\n{{orders sought}}.\n\n[Number each order separately, including the order sought as to costs.]',
        'Grounds': 'TAKE FURTHER NOTICE that the grounds of this application are briefly:\n\n{{grounds}}.\n\n[Number each supported ground separately.]',
        'Support': 'The application is supported by {{supporting affidavit}}, which will be read and relied upon at the hearing.',
    })

for _slug in ('plaint-evidence', 'summary-evidence', 'defence-evidence'):
    DETAILS.setdefault(_slug, {}).update({
        'Evidence': 'SUMMARY OF EVIDENCE\n\nThe party will adduce evidence to establish:\n\n{{summary of evidence}}.',
        'Documents': 'LIST OF DOCUMENTS\n\n{{documents}}\n\n[Number each document and identify its date and description.]',
        'Witnesses': 'LIST OF WITNESSES\n\n{{witnesses}}\n\n[Number each witness and identify the evidence they can give.]',
        'Authorities': 'LIST OF AUTHORITIES\n\n{{authorities}}\n\n[List verified current authorities and their precise citations.]',
    })

# These variants retain the source's witness-statement structure.
SPECS['land-neighbour-witness'] = list(SPECS['land-witness-statement'])
SPECS['land-community-witness'] = list(SPECS['land-witness-statement'])

AFFIDAVITS = {'verifying-affidavit','affidavit-service','failed-service-affidavit','leave-defend-affidavit','set-aside-affidavit','reinstatement-affidavit','garnishee-reply-affidavit-insolvency','representative-action-supporting-affidavit'}
COURT_ISSUED = {'summons-defence','summary-summons','hearing-notice','originating-summons','arrest-warrant-execution','eviction-notice','warrant-of-attachment-sale'}
EVIDENCE = {'plaint-evidence','summary-evidence','defence-evidence'}
MOTIONS = {'substituted-service-motion','leave-defend-motion','set-aside-motion','reinstatement-motion'}


def _get_template(slug):
    """Return a JSON-serializable ordered template and provenance."""
    entry = TEMPLATES[slug]
    from .worked_formats import WORKED_FORMAT_SECTIONS, WORKED_FORMAT_SAFETY
    if slug in WORKED_FORMAT_SECTIONS:
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(WORKED_FORMAT_SECTIONS[slug]), 'safety': WORKED_FORMAT_SAFETY[slug]}
    source_modules = {
        'arrest-warrant-execution': (ARREST_WARRANT_EXECUTION_SECTIONS, 'Court-issued warrant template only. Do not sign, seal or issue it; verify Order 22 rule 35 CPR, the decree, notice to show cause, ability to pay, return date, police assistance and the lawful basis for arrest before the court signs and seals any warrant.'),
        'arrest-warrant-renewal-application': (ARREST_WARRANT_RENEWAL_SECTIONS, 'Court-process request only. Verify the expired warrants, trace report, decree balance, consent-guarantor position, licence and current execution practice; do not represent a renewed warrant as available before the court grants it.'),
        'bailiff-recommendation-letter': (BAILIFF_RECOMMENDATION_LETTER_SECTIONS, 'Letter requests lawful assistance only; it does not appoint a bailiff, direct the court, or authorise execution beyond the warrant actually issued and sealed.'),
        'garnishee-reply-affidavit-insolvency': (GARNISHEE_REPLY_AFFIDAVIT_INSOLVENCY_SECTIONS, 'Illustrative affidavit. Verify the decree, taxation dispute, insolvency petition and current moratorium provisions; identify sources of information; do not execute jurat outside an authorised commissioner.'),
        'insolvency-liquidation-petition': (INSOLVENCY_LIQUIDATION_PETITION_SECTIONS, 'Petition template for liquidation. Verify the Insolvency Act and Regulations in force, statutory demand service and currency, debt proof, solvency test, consent or court directions and possible debtor applications; do not allege insolvency without evidence.'),
        'show-cause-government-objection-submissions': (SHOW_CAUSE_GOVERNMENT_OBJECTION_SECTIONS, 'Submissions template. Verify the Government Proceedings Act, Constitution Articles 153-154, Civil Procedure (Government Proceedings) Rules, Principal Judge Circular No. 3 of 2026, Nampogo v Attorney General and the respondent entity status; citations must be checked for current standing.'),
        'show-cause-reply-submissions-applicant': (SHOW_CAUSE_REPLY_SUBMISSIONS_APPLICANT_SECTIONS, 'Submissions template. Verify the orders, garnishee absolute position, circular timing, authorities on collateral attacks and the actual balance transferred; do not misstate the legal effect of a circular.'),
        'representative-action-chamber-summons': (REPRESENTATIVE_ACTION_CHAMBER_SUMMONS_SECTIONS, 'Order 1 rule 8 CPR representative-action request. Verify the common interest, authority to represent, public notice or evidence of the class, supporting affidavit and service directions before filing.'),
        'representative-action-supporting-affidavit': (REPRESENTATIVE_ACTION_SUPPORTING_AFFIDAVIT_SECTIONS, 'Affidavit template. Verify the authority or mandate, class size evidence, subject-matter records and annexures; identify disclosed information sources; complete jurat only before an authorised commissioner.'),
        'motor-vehicle-declaration-transfer': (MOTOR_VEHICLE_DECLARATION_TRANSFER_SECTIONS, 'Notice of motion template. Verify the vehicle registration process, sale-chain documents, search efforts, publication and non-objection before seeking transfer directions; false statements about ownership or searches may have serious consequences.'),
        'trial-bundle-document-list': (TRIAL_BUNDLE_DOCUMENT_LIST_SECTIONS, 'Reference document only. A trial bundle does not prove admissibility; verify court directions on pagination, exhibit marks, copies and service; do not mark originals beyond agreed exhibits.'),
        'eviction-order-application': (EVICTION_ORDER_APPLICATION_SECTIONS, 'Application template. Verify the Constitution (Land Evictions) (Practice) Directions, the judgment and decree, the registered title of the land, the specific persons and portions in scope, the prescribed Form A and the prescribed notice and period before praying for a warrant of eviction.'),
        'eviction-notice': (EVICTION_NOTICE_SECTIONS, 'Court-issued notice template only. Do not sign, date or purport to issue it; verify the eviction order actually made, the persons and portions identified, the land description and the date specified by the court; the notice must not purport to authorise eviction beyond the order.'),
        'bailiff-return-of-warrant-letter': (BAILIFF_RETURN_OF_WARRANT_LETTER_SECTIONS, 'Bailiff’s letter returning process and requesting renewal only. Verify the returned warrant, the trace efforts and the decree balance; the letter requests, it does not renew or extend any warrant; only the court issues a fresh warrant.'),
        'warrant-of-attachment-sale': (WARRANT_OF_ATTACHMENT_SALE_SECTIONS, 'Court-issued warrant template only. Do not sign, seal or issue it; verify Order 22 rule 40 CPR, the decree, the attachment schedule and registration numbers, the 30-day notification-of-sale publication modes, the brokers circular and the return date before the court issues any warrant.'),
        'stay-execution-opposition-submissions': (STAY_EXECUTION_OPPOSITION_SUBMISSIONS_SECTIONS, 'Written submissions template. Verify the chronology of the appeal (section 79 CPA, Order 43 rules 1, 3, 4 and 10 CPR), service history and record management system entries (Order 49 rule 2 and Order 5 rule 19(2) CPR), the decretal sum and delay period, and the standing of the cited decisions; do not assert non-service against a record that shows service; costs prayers must follow the event.'),
        'judicial-review-notice-motion': (JUDICIAL_REVIEW_NOTICE_MOTION_SECTIONS, 'Notice of motion template. Verify amenability to judicial review (a public authority or person acting in the exercise of public power), the precise impugned decision(s), the statutory basis of the power claimed and whether it was exceeded, notice and the opportunity to be heard, the remedies exhausted (and the absence of an equally convenient, beneficial and effective alternative), the absence of unreasonable delay, any leave-of-court requirement or time limit under the Judicature (Judicial Review) Rules, 2009 as amended, and whether the damages prayer discloses a cause of action; prerogative orders are discretionary and are refused against a record showing delay, acquiescence or failure to pursue available remedies.'),
        'human-rights-enforcement-motion': (HUMAN_RIGHTS_ENFORCEMENT_MOTION_SECTIONS, 'Article 50 enforcement template. Verify that the impugned conduct was committed by a person, authority or body contravening fundamental rights and freedoms (not a purely private dispute), the rights actually infringed, the evidence of the violation, the responsibility or vicarious liability of the respondent, the heads of damages claimed (general, exemplary, aggravated), interest, and that service is addressed to the correct office (for the Attorney General, the Attorney General’s Chambers); Article 50 remedies are discretionary and the quantum of damages must be supported by evidence of loss.'),
        'caveat-removal-motion': (CAVEAT_REMOVAL_MOTION_SECTIONS, 'Caveat vacation template. Verify the land and the register (volume/folio, instrument and transaction numbers from an up-to-date search), the statutory ground for vacation (no sufficient interest, interest satisfied, waiver/estoppel, bad faith), the purchase, due diligence and search history, the efforts to locate the caveator, and that any co-owner’s authority or consent is attached; consequential orders must name the Commissioner Land Registration; compensation requires loss flowing from the caveat.'),
        'vehicle-seizure-release-motion': (VEHICLE_SEIZURE_RELEASE_MOTION_SECTIONS, 'Ex parte release template. Verify the vehicle and chassis numbers against the logbook, the police case reference and the stage of the criminal proceedings, the applicant’s registered title, the lease and recovery history, the authority of the authorised taker, and full and frank disclosure of material facts; obtain confirmation of release and return to the registry after the order is executed; do not use the order to prejudice a genuine investigation or to dispose of the vehicle.'),
        'mental-health-adjudication-motion': (MENTAL_HEALTH_ADJUDICATION_MOTION_SECTIONS, 'Mental Health Act adjudication template. Verify the medical evidence (current diagnosis, treatment, capacity), the relationship and informed consent of the proposed manager, the assets at risk, any admission or cognitive assessment, and service on the patient and any person the court directs; appointment is discretionary and subject to periodic review; do not use proceedings of this kind to obtain control of property for collateral advantage.'),
        'nira-disclosure-motion': (NIRA_DISCLOSURE_MOTION_SECTIONS, 'NIRA disclosure template. Verify the records sought and the persons they concern (names, national identification numbers, dates of birth), the purpose and the pending proceedings (summons/cause number and hearing date) in which they will be used, the confidentiality and data-protection safeguards, and the designated office for service on the National Identification and Registration Authority; the order must not authorise retention or use beyond the stated purpose; privacy and fair-hearing rights must be balanced.'),
        'distress-for-rent-certificate-motion': (DISTRESS_FOR_RENT_CERTIFICATE_MOTION_SECTIONS, 'Distress for rent template. Verify the title, the tenancy and the rent ledger; the arrears and their exact months; demands and service; the goods and premises liable and exempt; that the distress is for rent only and not other debts; that the bailiff/auctioneer instructed is lawfully authorised; execute strictly within the certificate; a special certificate expires and must be returned if unexecuted.'),
        'tenant-lockout-re-entry-motion': (TENANT_LOCKOUT_RE_ENTRY_MOTION_SECTIONS, 'Tenant re-entry template. Verify the tenancy and payment history, the lockout date and circumstances, continuity of occupation, any parallel eviction or tribunal proceedings, the respondent’s capacity, irreparable damage and the status quo sought to be preserved; do not re-enter forcibly; the order does not determine the merits of the landlord’s claim; comply with any undertaking as to damages.'),
        'review-of-decree-motion': (REVIEW_OF_DECREE_MOTION_SECTIONS, 'Review-of-decree template. Verify the decree or order actually made (including any consent decree) and the suit in which it was passed; anchor each ground strictly to Order 46 rule 1 CPR and section 82 CPA (discovery of new and important evidence, some mistake or error apparent on the face of the record, or any other sufficient reason analogous to the other two limbs, as in Re Nakivubo Chemists (U) Ltd (1988) HCB 311); for a consent decree, identify the specific vitiating factor and the material fact ignored; the application is not an appeal in disguise and cannot re-weigh evidence; bring it promptly; disclose all prior applications or appeals touching the same decree.'),
        'election-petition-expunge-affidavits-submissions': (ELECTION_PETITION_EXPUNGE_AFFIDAVITS_SUBMISSIONS_SECTIONS, 'Election expungement submissions template. Verify the petition and the enabling Act, the filing and service chronology, the impugned affidavits and their deponents against the petitioner’s summary of evidence, the Local Governments Act provisions in force and their numbering, the S.I. 141-2 rules and Order 6 rule 2 CPR, the standing of Bakireke [2009] UGCA 12, Mutembuli Yusuf (EP 13/2016, CA 43/2016) and Isabirye Iddi (EP 9/2016), and the ECCMIS upload versus service point; do not argue the merits of the petition; the relief is expungement, a deemed-closed pleading and costs.'),
    }
    if slug in source_modules:
        sections, safety = source_modules[slug]
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'source': {'title': 'Anonymised source document type', 'scope': 'Source-informed structure; private filings and identifiers omitted; independently worded. Verify current law and facts.'}, 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(sections), 'safety': safety}
    if slug in PAIRED_APPLICATION_DOCUMENTS:
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['title'] + '.', 'fields': entry['fields'], 'sections': section_records(PAIRED_APPLICATION_DOCUMENTS[slug]), 'related_documents': [APPLICATION_PAIRS[slug]], 'safety': 'Verify the appropriate form, factual grounds, current law, service and execution requirements.'}
    if slug == 'treatment-misrepresentation-plaint':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(TREATMENT_MISREPRESENTATION_SECTIONS), 'safety': 'Verify standing, statements, reliance, medical evidence, causation, privacy and current law.'}
    if slug == 'fatal-security-shooting-plaint':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(FATAL_SECURITY_SECTIONS), 'safety': 'Verify next-friend authority, eligible dependants, income, liability, calculation and current law.'}
    if slug == 'agency-marketing-refund-plaint':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(AGENCY_MARKETING_SECTIONS), 'safety': 'Verify the agreement, funds, expenditure, accounting, limitation and current law.'}
    if slug == 'shop-goods-trespass-plaint':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(SHOP_GOODS_SECTIONS), 'safety': 'Verify possession, ownership, inventory, loss, limitation and current law.'}
    if slug == 'land-sale-balance-summary-plaint':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(LAND_SALE_BALANCE_SECTIONS), 'safety': 'Verify the agreement, translation, standing, payments, affidavit, summary procedure and current law.'}
    if slug == 'attorney-loan-recovery-plaint':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(ATTORNEY_LOAN_SECTIONS), 'safety': 'Verify the attorney’s authority, agreement, payment history, limitation and current law.'}
    if slug == 'perimeter-wall-contract-plaint':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(PERIMETER_WALL_SECTIONS), 'safety': 'Verify contract variations, invoices, payments, calculations, limitation and current law.'}
    if slug == 'gps-subscription-summary-plaint':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(GPS_SUBSCRIPTION_SECTIONS), 'safety': 'Verify the contract, account, summary procedure, available relief and current law.'}
    if slug == 'outdoor-advertising-refund-plaint':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(OUTDOOR_REFUND_SECTIONS), 'safety': 'Verify legal authority, prior judgment, payments, limitation, jurisdiction and current procedure.'}
    if slug == 'registrar-appointment-plaint':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(REGISTRAR_SECTIONS), 'safety': 'Verify the ruling and forum, calculation, contributions, limitation and applicable law.'}
    if slug == 'hospital-treatment-debt-plaint':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(HOSPITAL_DEBT_SECTIONS), 'safety': 'Verify the defendant’s obligation, authorisation, charges, payments, confidentiality, limitation and current procedure.'}
    if slug == 'security-guard-injury-plaint':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(SECURITY_INJURY_SECTIONS), 'safety': 'Verify negligence, employment and vicarious liability, treatment, special damages, limitation and current procedure.'}
    if slug == 'enlarge-time-defence-motion':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(ENLARGE_TIME_DEFENCE_SECTIONS), 'safety': 'Verify service, attendance at Court, the financial and personal circumstances, the proposed written statement, prejudice to the respondent, procedural basis and current law.'}
    if slug == 'security-costs-appeal-motion':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(SECURITY_COSTS_APPEAL_SECTIONS), 'safety': 'Verify the decree and taxation, the appeal and its record, the appellant\'s means, the request for security for the decreed sums, suit costs and further appeal costs, procedural basis and current law.'}
    if slug == 'stay-execution-appeal-motion':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(STAY_EXECUTION_APPEAL_SECTIONS), 'safety': 'Verify the judgment and decree, the appeal and its record, the acts of execution complained of, the photographs and annexures, the timing, the prospects of the appeal, procedural basis and current law.'}
    if slug == 'stay-execution-submissions':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(STAY_EXECUTION_SUBMISSIONS_SECTIONS), 'safety': 'Verify the judgment and decree, the appeal and its record, the acts of execution complained of, the citations and current law, the prospects of the appeal and procedural practice for filing submissions.'}
    if slug == 'substituted-service-submissions':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(SUBSTITUTED_SERVICE_SUBMISSIONS_SECTIONS), 'safety': 'Verify the issue and lapse of summons, the attempts at service and any electronic service, the fifteen-day extension window, the citations and current law and procedural practice for filing submissions.'}
    if slug == 'appeal-strike-out-motion':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(APPEAL_STRIKE_OUT_SECTIONS), 'safety': 'Verify the notice of appeal, the appeal file in this Court, the statutory timelines for requesting the record and lodging the memorandum of appeal, the citations and current law and procedural practice.'}
    if slug == 'election-petition-appeal-strike-out-motion':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(ELECTION_PETITION_APPEAL_STRIKE_OUT_SECTIONS), 'safety': 'Verify the record of the lower court, the oral notice of appeal, the service and filing dates of the written notice of appeal, the memorandum and record of appeal and their lapse dates, the current Court of Appeal Rules and the Parliamentary Elections (Election Petitions) Rules, and the citations and current law.'}
    if slug == 'attachment-before-judgment-summons':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(ATTACHMENT_BEFORE_JUDGMENT_SUMMONS_SECTIONS), 'safety': 'Verify the underlying suit, the debt and part payment against the annexed instrument, the precisely described movable property, the risk of dissipation and only-known-property assertion, the current rule numbering for attachment before judgment and the citations and current law.'}
    if slug == 'administrator-ad-litem-execution-motion':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(ADMINISTRATOR_AD_LITEM_EXECUTION_SECTIONS), 'safety': "Verify the underlying judgment and its execution status, the death of the judgment debtor, the respondents' relationship to the deceased, the absence of any step to take out a general grant, the limited scope of the ad litem grant and amendment orders, and the citations and current law."}
    if slug == 'execution-stay-reply-affidavit':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(EXECUTION_STAY_REPLY_AFFIDAVIT_SECTIONS), 'safety': 'Verify the application, the execution application and the underlying suit chain, the decree and the proof of effective service, the guarantee and facility annexures, the paragraph-by-paragraph replies and the source attribution and belief for information-based paragraphs, and the citations and current law.'}
    if slug == 'substituted-party-submissions':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(SUBSTITUTED_PARTY_SUBMISSIONS_SECTIONS), 'safety': 'Verify the grant of letters of administration, the pending proceedings, the non-abatement rules, the succession provision for limited grants and the citations and current law.'}
    if slug == 'interim-administrators-opposition':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(INTERIM_ADMINISTRATORS_OPPOSITION_SECTIONS), 'safety': 'Verify the subsisting judgment, the grant of letters of administration, the stay order, the intermeddling findings, the proposed escrow/estate account terms and the citations and current law.'}
    if slug == 'respondent-reply-affidavit':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(RESPONDENT_REPLY_AFFIDAVIT_SECTIONS), 'safety': 'Verify the affidavit in support paragraph by paragraph, the decision or order defended, the deponent\'s acquired interest, the annexures and the citations and current law.'}
    if slug == 'reinstate-appeal-submissions':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(REINSTATE_APPEAL_SUBMISSIONS_SECTIONS), 'safety': 'Verify the sufficient-cause authorities, the service evidence and acknowledgement, the record of change of advocates and the ECCMIS filing history, and the citations and current law.'}
    if slug == 'stay-execution-opposition':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(STAY_EXECUTION_OPPOSITION_SECTIONS), 'safety': 'Verify the decree under execution, every certificate of taxation and interest computation, the grounds of appeal, the history of applications and any bank guarantee counter-proposal, and the citations and current law.'}
    if slug == 'interim-escrow-submissions':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(INTERIM_ESCROW_SUBMISSIONS_SECTIONS), 'safety': 'Verify the estate distribution, the beneficiary entitlement, the rentable properties and income, the irrecoverability analysis, any preliminary point of law (first-instance rule), the escrow mechanics and the citations and current law.'}
    if slug == 'reopening-opposition-affidavit':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(REOPENING_OPPOSITION_AFFIDAVIT_SECTIONS), 'safety': 'Verify the judgment and decree, the payment finding, each allegedly new document\'s provenance and discovery timeline, the laches analysis and the citations and current law.'}
    if slug == 'administrator-pendente-lite-opposition':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(ADMINISTRATOR_PENDENTE_LITE_OPPOSITION_SECTIONS), 'safety': 'Verify the appeal and leave status, the succession provision (scope and strict neutrality), the preservatory orders, the estate stability annexures, the concealed leave application and the citations and current law.'}
    if slug == 'stay-proceedings-motion':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(STAY_PROCEEDINGS_MOTION_SECTIONS), 'safety': 'Verify the direct-filing gateway and current Court of Appeal Rules, the competence of the appeal, the ECCMIS chronology, the impugned orders (absence of any application on the record), the undue-prejudice and abuse-of-process averments and every citation.'}
    if slug == 'stay-leave-appeal-motion':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(STAY_LEAVE_APPEAL_MOTION_SECTIONS), 'safety': 'Verify the leave-to-appeal gateway and current Court of Appeal Rules, the ECCMIS chronology, the res judicata and new-evidence position, the search reports and photographs evidencing subdivision and waste, the withdrawn parallel applications and every citation.'}
    if slug == 'administrator-ad-litem-motion':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(ADMINISTRATOR_AD_LITEM_MOTION_SECTIONS), 'safety': 'Verify the Succession Act and Court of Appeal Rules provisions (limited grants and substitution of deceased parties), the death certificate and NIRA confirmation, the pending grant application, the mediation referral and willingness-to-settle letter, the proposed administrator consent and every citation.'}
    if slug == 'set-aside-non-service-submissions':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(SET_ASIDE_NON_SERVICE_SECTIONS), 'safety': 'Verify the ex parte date and decree, the affidavit-of-service challenge (method, date, email/phone, substituted-service order), the instructions-less representation allegations, the fraud particulars under Order 6 rule 7 CPR and every citation and current rule number.'}
    if slug == 'bill-of-costs-taxation':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(BILL_OF_COSTS_TAXATION_SECTIONS), 'safety': 'Verify the subject-matter valuation basis, every folio count against the pleadings, the tariff tiers for the appeal and each opposed application, every disbursement and transport attendance, the certification block and the current taxation rules, tariff and procedure.'}
    if slug == 'counterclaim-strike-out-opposition':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(COUNTERCLAIM_STRIKE_OUT_OPPOSITION_SECTIONS), 'safety': 'Verify the Order 8 rules (current numbering and wording), the counterclaim title and parties, the service and appearance record of the added parties, the Nampera Trading v Ssemwanje distinction, the costs and Article 126(2)(e) authorities and every citation.'}
    if slug == 'set-aside-ex-parte-motion':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(SET_ASIDE_EX_PARTE_SECTIONS), 'safety': 'Verify the hearing history, the cause-list and ECCMIS record, the absence of proof of service, the deed on estoppel, procedural basis and current law.'}
    if slug == 'set-aside-taxation-dismissal-motion':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(SET_ASIDE_TAXATION_SECTIONS), 'safety': entry['safety'] if 'safety' in entry else 'Verify the taxation application, dismissal order, illness and supporting medical evidence, the appeal ruling, procedural basis and current law.'}
    if slug == 'shareholder-derivative-injunction-summons':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(SHAREHOLDER_DERIVATIVE_INJUNCTION_SECTIONS), 'safety': 'Verify the shareholding, the account and statements, the withdrawals and their application, the derivative cause, the joint signatory alternative, procedural basis and current law.'}
    if slug == 'social-media-interim-injunction-motion':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(SOCIAL_MEDIA_INJUNCTION_SECTIONS), 'safety': 'Verify the publications, demand, serious questions, injury, balance of convenience, procedural basis and current law.'}
    if slug == 'reinstatement-dismissed-suit-motion':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(REINSTATEMENT_MOTION_SECTIONS), 'safety': 'Verify the dismissal order, service history, sufficient cause, procedural basis and current law.'}
    if slug == 'leave-to-appeal-ruling-motion':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(LEAVE_TO_APPEAL_MOTION_SECTIONS), 'safety': 'Verify the ruling, applicant capacity, amounts, case numbers, proposed grounds, procedural basis and current law.'}
    if slug == 'security-costs-chamber-summons':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(SECURITY_COSTS_CHAMBER_SUMMONS_SECTIONS), 'safety': 'Verify the foreign party, proceedings, prospects, security amount, procedural basis and current law.'}
    if slug == 'show-cause-substituted-service-motion':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(SHOW_CAUSE_SUBSTITUTED_SERVICE_SECTIONS), 'safety': 'Verify the notice, service history, prior orders, addresses, procedural basis and current law.'}
    if slug == 'default-judgment-execution-stay':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(DEFAULT_EXECUTION_STAY_SECTIONS), 'safety': 'Verify jurisdiction, service, judgment and execution chronology, set-aside application, stay requirements and notice.'}
    if slug == 'execution-substituted-service-summons':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(EXECUTION_NOTICE_SECTIONS), 'safety': 'Verify current execution and service procedure, ex parte entitlement, diligence, notice and service directions.'}
    if slug == 'amend-motion-chamber-summons':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(AMEND_MOTION_SECTIONS), 'safety': 'Verify procedure and whether relief concerning an already sworn affidavit is available; consider a fresh or supplementary affidavit if appropriate.'}
    if slug == 'appeal-interim-stay-summons':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(APPEAL_INTERIM_SECTIONS), 'safety': 'Verify appellate procedure, ex parte requirements, substantial loss, security and notice.'}
    if slug == 'consent-execution-interim-motion':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(CONSENT_INTERIM_SECTIONS), 'safety': 'Verify current law, urgency, notice, execution and the pending substantive stay application.'}
    if slug == 'small-claim-stay-motion':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(SMALL_CLAIM_STAY_SECTIONS), 'safety': 'Verify current law, jurisdiction, revision procedure, substantial loss, delay, security and service.'}
    if slug == 'import-clearance-interim-motion':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(IMPORT_INTERIM_SECTIONS), 'safety': 'Verify urgency, ex parte procedure, facts and availability of relief against government.'}
    if slug == 'amend-plaint-chamber-summons':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(AMEND_PLAINT_SECTIONS), 'safety': 'Verify the pleading, proposed amendments, timing, prejudice and current procedure.'}
    if slug == 'import-clearance-injunction':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(IMPORT_CLEARANCE_SECTIONS), 'safety': 'Verify the permit, challenged action, judicial review procedure and availability of relief against government.'}
    if slug == 'interdiction-injunction-summons':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(INTERDICTION_SECTIONS), 'safety': 'Verify the facts, relief against government, jurisdiction and current procedure.'}
    if slug == 'garnishee-chamber-summons':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(GARNISHEE_SECTIONS), 'safety': 'Verify the decree, debt, amounts, current procedure and requirements for service.'}
    if slug == 'series-loan-summary-plaint':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(SERIES_LOAN_SECTIONS), 'safety': 'Verify the transactions, outstanding balance, summary procedure, interest and jurisdiction.'}
    if slug == 'performance-contract-plaint':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(PERFORMANCE_SECTIONS), 'safety': 'Verify the contract, performance, loss, causation, interest and jurisdiction.'}
    if slug == 'pledged-vehicle-loan-plaint':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(PLEDGED_LOAN_SECTIONS), 'safety': 'Verify the agreement, account, security, interest, current procedure and execution requirements.'}
    if slug == 'undelivered-vehicle-plaint':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(UNDELIVERED_VEHICLE_SECTIONS), 'safety': 'Verify the contract, delivery, market value, alternatives, interest and jurisdiction.'}
    if slug == 'electronic-service-affidavit':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(ELECTRONIC_SERVICE_SECTIONS), 'safety': 'Verify the service method, court orders, evidence and execution requirements.'}
    if slug == 'two-loan-evidence':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(TWO_LOAN_EVIDENCE), 'safety': 'Verify the account, liability, witnesses, records and current filing requirements.'}
    if slug in {'two-loan-summary-plaint', 'two-loan-verifying-affidavit'}:
        sections = TWO_LOAN_PLAINT if slug == 'two-loan-summary-plaint' else TWO_LOAN_AFFIDAVIT
        companion = 'two-loan-verifying-affidavit' if slug == 'two-loan-summary-plaint' else 'two-loan-summary-plaint'
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(sections), 'related_documents': [companion], 'safety': 'Verify each party’s liability, loan terms, balance, current procedure and execution requirements.'}
    if slug in {'salary-loan-summary-plaint', 'salary-loan-verifying-affidavit'}:
        sections = SALARY_PLAINT if slug == 'salary-loan-summary-plaint' else SALARY_AFFIDAVIT
        companion = 'salary-loan-verifying-affidavit' if slug == 'salary-loan-summary-plaint' else 'salary-loan-summary-plaint'
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(sections), 'related_documents': [companion], 'safety': 'Verify facility terms, calculations, current procedure, jurisdiction and execution requirements.'}
    if slug == 'wrongful-arrest-evidence':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(ARREST_EVIDENCE_SECTIONS), 'safety': 'Verify evidence, witnesses, current law and court requirements.'}
    if slug == 'vehicle-sale-fraud-evidence':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(VEHICLE_SALE_EVIDENCE_SECTIONS), 'safety': 'Verify the evidence, sale records, current law and filing requirements.'}
    if slug == 'execution-service-refund-plaint':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(EXECUTION_SERVICE_SECTIONS), 'safety': 'Verify party capacity, service terms, court records, loss and applicable law.'}
    if slug == 'unpaid-parts-summary-plaint':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(UNPAID_PARTS_SECTIONS), 'safety': 'Verify the contract, goods, account, interest and current summary procedure.'}
    if slug == 'mortgage-sale-notice-plaint':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(MORTGAGE_SALE_SECTIONS), 'safety': 'Verify service, mortgage documents, payments, jurisdiction, current law and procedure.'}
    if slug == 'unpaid-vehicle-sale-price-plaint':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(VEHICLE_PRICE_SECTIONS), 'safety': 'Verify the agreement, payments, legal basis for relief and current procedure.'}
    if slug == 'summary-suit-default-application':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(SUMMARY_DEFAULT_SECTIONS), 'safety': 'Verify service, deadlines, relief and current procedure before applying.'}
    if slug == 'insurance-premium-summary-plaint':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(INSURANCE_PREMIUM_SECTIONS), 'safety': 'Illustrative only. Verify facts, law and procedure.'}
    if slug == 'fatal-road-accident-dependency-plaint':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(FATAL_ACCIDENT_SECTIONS), 'safety': 'Illustrative only. Verify standing, facts, law and procedure.'}
    if slug == 'project-funds-mismanagement-defence':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'source': {'title': 'Private project-fund defence', 'scope': 'Source-informed structure; private source and project records not reproduced.'}, 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(PROJECT_DEFENCE_SECTIONS), 'safety': 'Illustrative only. Verify pleadings, evidence, current law and procedure.'}
    if slug == 'conditional-offer-employment-defence':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'source': {'title': 'Private conditional-offer defence', 'scope': 'Source-informed structure; private source and attachments not reproduced.'}, 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(OFFER_DEFENCE_SECTIONS), 'safety': 'Illustrative only. Verify pleadings, evidence, applicable law and proper procedure.'}
    if slug == 'utility-billing-detention-plaint':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'source': {'title': 'Private utility dispute plaint', 'scope': 'Source-informed structure; private source and attachments not reproduced.'}, 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(UTILITY_DISPUTE_SECTIONS), 'safety': 'Illustrative only. Verify facts, individual liability, damages, current law and procedure.'}
    if slug == 'employment-reference-defamation-plaint':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'source': {'title': 'Private employment-related defamation plaint', 'scope': 'Source-informed structure; private source and attachments not reproduced.'}, 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(EMPLOYMENT_DEFAMATION_SECTIONS), 'safety': 'Illustrative only. Verify the exact words, publication, losses, current law and defences.'}
    if slug in BATCH_PLAINTS:
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'source': {'title': 'Anonymised private plaint', 'scope': 'Private OCR source. Verify source, annexures and current law.'}, 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(BATCH_PLAINTS[slug]['sections']), 'safety': BATCH_PLAINTS[slug]['warning']}
    if slug == 'property-rates-evidence':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(RATES_EVIDENCE_SECTIONS), 'safety': 'Verify the evidence, accounting, current law and filing requirements.'}
    if slug == 'property-rates-recovery-plaint':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'source': {'title': 'Anonymised property-rates plaint', 'scope': 'Private OCR source; verify inconsistent figures, valuation and annexure labels.'}, 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(RATES_SECTIONS), 'safety': 'Illustrative only. Verify facts, calculations, current law and procedure.'}
    if slug == 'estate-bank-account-plaint':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'source': {'title': 'Anonymised estate bank account plaint', 'scope': 'Private OCR source; verify grant, chronology and annexure labels.'}, 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(ESTATE_ACCOUNT_SECTIONS), 'safety': 'Illustrative only. Verify facts, authority, current law and procedure.'}
    if slug == 'taxi-park-eviction-plaint':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'source': {'title': 'Anonymised taxi-park eviction plaint', 'scope': 'Private OCR source; verify chronology, calculations and annexure labels.'}, 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(PARK_SECTIONS), 'safety': 'Illustrative only. Verify facts, current law, proper parties and procedure.'}
    if slug == 'land-sale-specific-performance':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'source': {'title': 'Anonymised land-sale plaint', 'scope': 'Private OCR source; verify agreement, title and annexure labels.'}, 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(LAND_SALE_SECTIONS), 'safety': 'Illustrative only. Verify facts, current law, proper parties and procedure.'}
    if slug == 'wrongful-arrest-plaint':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'source': {'title': 'Anonymised wrongful arrest plaint', 'scope': 'Private OCR source; sensitive details withheld and annexure references require verification.'}, 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(ARREST_SECTIONS), 'safety': 'Illustrative only. Verify facts, current law, proper parties and procedure.'}
    if slug == 'vehicle-dispute-evidence':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'source': {'title': 'Anonymised vehicle dispute summary of evidence', 'scope': 'Private OCR source; verify against original.'}, 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(VEHICLE_EVIDENCE), 'safety': 'Illustrative only. Verify facts, law and procedure.'}
    if slug == 'loan-dispute-plaint':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'source': {'title': 'Anonymised disputed loan plaint', 'scope': 'Private OCR source; check calculations and annexure labels against original.'}, 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(LOAN_SECTIONS), 'safety': 'Illustrative only. Verify facts, current law and applicable court procedure.'}
    if slug in {'vehicle-dispute-defence', 'vehicle-dispute-reply'}:
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'source': {'title': 'Anonymised vehicle dispute pleading', 'scope': 'Private OCR source; verify paragraph references and annexures against original.'}, 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(VEHICLE_DEFENCE if slug == 'vehicle-dispute-defence' else VEHICLE_REPLY), 'safety': 'Illustrative only; verify facts and current law. Do not invent evidence, signatures or annexures.'}
    if slug == 'disability-compensation-plaint':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'source': {'title': 'Anonymised disability compensation plaint', 'scope': 'Private OCR source. Individual medical details withheld; verify against original.'}, 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(DISABILITY_SECTIONS), 'safety': 'Illustrative only. Verify current law, facts, notice, limitation and remedies.'}
    if slug in {'family-investment-plaint', 'family-investment-evidence'}:
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'source': {'title': 'Anonymised family investment dispute', 'scope': 'Private OCR source; verify text and labels against original.'}, 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(FAMILY_PLAINT if slug == 'family-investment-plaint' else FAMILY_EVIDENCE), 'safety': 'Illustrative only; verify current law and facts. Do not invent signatures or attachments.'}
    if slug in {'chattel-originating-summons', 'chattel-supporting-affidavit'}:
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'source': {'title': 'Anonymised chattel mortgage proceeding', 'scope': 'Private source; OCR dates and amounts require verification. Annexure contents are not published.'}, 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(SUMMONS if slug == 'chattel-originating-summons' else AFFIDAVIT), 'safety': 'Illustrative only. Verify facts, current law and procedure; do not invent signatures, seals, oaths or annexures.'}
    if slug == 'taxation-bill-of-costs-submissions':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(TAXATION_BILL_OF_COSTS_SUBMISSIONS_SECTIONS), 'safety': 'Verify the taxation application and originating proceedings, the ECCMIS allocation directions, the Rule 9 Third Schedule tariff in force, the valuation basis and FX rate, the VAT certificate, the authorities cited and the current law.'}
    if slug == 'small-claims-demand-notice':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(SMALL_CLAIMS_DEMAND_NOTICE_SECTIONS), 'safety': 'Verify the small claims jurisdictional limit and current demand procedure, the claimant residence and the fourteen-day demand period against the rules in force, and keep the served notice and proof of service for the claim.'}
    if slug == 'change-of-advocates-notice':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(CHANGE_OF_ADVOCATES_NOTICE_SECTIONS), 'safety': 'Verify the proceedings number and underlying proceedings, the exact firm name and roll status, the instructing party capacity, the service address, service on the other side and a copy to the former firm.'}
    if slug == 'summary-suit-set-aside-summons':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(SUMMARY_SUIT_SET_ASIDE_SUMMONS_SECTIONS), 'safety': 'Verify the ex parte judgment and decree, the service failure alleged, the defence on the merits, the stay sought (execution or taxation), the amended-summons status and the citations to the Constitution, Judicature Act and Civil Procedure Rules.'}
    if slug == 'contempt-court-motion':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(CONTEMPT_COURT_MOTION_SECTIONS), 'safety': 'Verify the subsisting order and its exact terms, service or ECCMIS knowledge, the specific acts of disobedience, the annexed ruling, the return day, the contempt jurisdiction and the citations.'}
    if slug == 'election-petition-po-submissions-respondent':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(ELECTION_PETITION_PO_SUBMISSIONS_RESPONDENT_SECTIONS), 'safety': 'Verify the petition and the gazetting position, the fourteen-day window provision of the Local Governments Act and its mandatory nature, the cited authorities and their current standing.'}
    if slug == 'election-petition-po-submissions-petitioner':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(ELECTION_PETITION_PO_SUBMISSIONS_PETITIONER_SECTIONS), 'safety': 'Verify the provision governing village/parish elections and its numbering, the FDC v Electoral Commission and Wembabazi decisions, the swearing-in or clearance evidence, the conflict of provisions and the literal rule of interpretation.'}
    if slug == 'execution-application-decree':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(EXECUTION_APPLICATION_DECREE_SECTIONS), 'safety': 'Verify the decree, its assignability, the appeal status, adjustments and previous applications, the costs as taxed, the persons against whom execution is applied for and the mode of execution; attach the decree and taxation certificate.'}
    if slug == 'execution-show-cause-notice':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(EXECUTION_SHOW_CAUSE_NOTICE_SECTIONS), 'safety': 'Verify the assignment of the decree relied on, the suit number and the return day; the notice is court-issued and must be signed and sealed by the court; serve with proof of service.'}
    if slug == 'taxation-hearing-notice':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(TAXATION_HEARING_NOTICE_SECTIONS), 'safety': 'Verify the taxation application number, the date, time and seat fixed by the taxing officer, the ECCMIS security code confidentiality, and service on both parties; the notice may only be issued by the court.'}
    if slug == 'notice-of-withdrawal':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(NOTICE_OF_WITHDRAWAL_SECTIONS), 'safety': 'Verify the application number and originating proceedings, the respondents against whom the withdrawal operates, the documented settlement/consent instrument and the costs position, and lodge with the registry and serve before the next hearing date.'}
    if slug == 'taxation-application':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(TAXATION_APPLICATION_SECTIONS), 'safety': 'Verify the default judgment and costs award, the bill of costs as drawn and to scale, the Taxation Regulations and regulation numbers in force, the annexures (judgment and bill), the commissioner for oaths for the affidavit, and service with proof before the hearing.'}
    if slug == 'taxation-opposition-submissions':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(TAXATION_OPPOSITION_SUBMISSIONS_SECTIONS), 'safety': 'Verify each objection against the items it impugns, the scale/schedule authorities cited for every fee, the ECCMIS and receipts position on attendances and disbursements, and the counter-figures before filing; do not oppose any properly vouched item.'}
    if slug == 'taxation-rejoinder-submissions':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(TAXATION_REJOINDER_SUBMISSIONS_SECTIONS), 'safety': 'Verify the pre-taxation meeting date and the receipts attached to the bill, the ECCMIS verification of filing fees, the volume comparison against the record of appeal, the principal instruction-fee authority and current law, and the time fixed for filing the rejoinder.'}
    if slug == 'preliminary-points-of-law-submissions':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(PRELIMINARY_POINTS_OF_LAW_SUBMISSIONS_SECTIONS), 'safety': 'Verify the Order 6 rule 28 CPR basis, the exact statutory forum and mandatory provisions relied on, the cited authorities and their current standing, that the points arise from the pleadings alone (no fact-finding), and service on the other side.'}
    if slug == 'constitutional-notice-of-presentation':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(CONSTITUTIONAL_NOTICE_OF_PRESENTATION_SECTIONS), 'safety': 'Verify the petition number and originating proceedings exactly as filed, the period for the answer under the Constitutional Petitions Rules in force, that the copy of the petition attached is complete, and that the notice may only be signed and sealed by the Registrar; serve with proof.'}
    if slug == 'consent-judgment-execution-application':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(CONSENT_JUDGMENT_EXECUTION_APPLICATION_SECTIONS), 'safety': 'Verify the consent judgment was approved by the court and entered under its hand and seal, the execution mode (arrest and detention) is available for this decree and court, the ability-to-pay or means position, the application fee, and service of the show-cause notice before any warrant of arrest.'}
    if slug == 'small-claims-execution-application':
        return {'schema_version': '1.1', 'id': slug, 'title': entry['title'], 'jurisdiction': 'Uganda', 'purpose': entry['description'], 'fields': entry['fields'], 'sections': section_records(SMALL_CLAIMS_EXECUTION_APPLICATION_SECTIONS), 'safety': 'Verify the small claims decree (principal, filing fees, total), that no appeal or payment is pending, the means position for civil imprisonment, Order 22 rule 8 CPR and the Small Claims Procedure Rules, and service of the notice to show cause before a warrant of arrest issues.'}
    fields = entry['fields']
    sections = []
    if 'court' in fields:
        header = 'THE REPUBLIC OF UGANDA\nIN {{court}}\nCASE NO. {{case number}}'
        for field in ('plaintiff', 'defendant', 'applicant', 'respondent'):
            if field in fields:
                header += ('\n\nVERSUS\n' if field in ('defendant', 'respondent') else '\n\n') + '{{' + field + '}} ........................ ' + field.upper()
        if slug in MOTIONS:
            header += '\n(ARISING FROM {{related suit}})'
        header += '\n\n' + entry['title'].upper()
        if slug in MOTIONS:
            header += '\n(Brought under {{procedural basis}})'
        if slug == 'substituted-service-motion':
            header += '\n(EX PARTE, IF PERMITTED)'

        sections.append(('Caption', header, 'Insert the court, case reference and party names and roles exactly as in the court record. Leave the case number unresolved if not assigned.'))
    for heading, text, instruction in SPECS[slug]:
        sections.append((heading, DETAILS.get(slug, {}).get(heading, text), instruction))
    if slug in AFFIDAVITS:
        sections.append(('Jurat','What is stated above is true to the best of my knowledge, except where a source is identified.\n\nSWORN / AFFIRMED by the deponent\nAt the place and on the date stated: {{jurat}}\n\n____________________________\nDEPONENT\n\nBEFORE ME:\n{{commissioner}}\nCOMMISSIONER FOR OATHS','Insert the actual place and date and complete the jurat only before an authorised commissioner; do not generate an executed oath.'))
        sections.append(('Drawn and filed by', 'DRAWN AND FILED BY:\n{{filing address}}', 'Identify the actual filing party or representative and their address.'))
    elif slug not in COURT_ISSUED and slug not in {'notice-intention-to-sue', 'land-witness-statement', 'land-neighbour-witness', 'land-community-witness'}:
        closing = 'DATED: {{date}}\n\n____________________________\n{{signature}}'
        closing += '\n\nDRAWN AND FILED BY:\n{{filing address}}'
        sections.append(('Execution and filing', closing, 'Insert the actual date, signer and capacity and, where required, filing and service address. A placeholder is not a signature.'))
    return {
        'schema_version': '1.1', 'id': slug, 'title': entry['title'],
        'jurisdiction': 'Uganda', 'source': ({'title': 'Anonymised witness statement structure', 'scope': 'Adapted from one private scanned document. Identifiers and case facts omitted; OCR order and numbering require verification.'} if slug in {'land-witness-statement', 'land-neighbour-witness', 'land-community-witness'} else {'title': 'Civil Proceedings, Uganda Judiciary', 'url': SOURCE, 'scope': 'Illustrative examples; verify current law and court requirements.'}),
        'purpose': entry['description'], 'fields': fields,
        'sections': [{'id': f'section-{i}', 'heading': heading, 'text': text, 'fields': PATTERN.findall(text), 'instruction': instruction} for i, (heading, text, instruction) in enumerate(sections, 1)],
        'safety': 'Illustrative only; no legal advice. Verify current law and facts. Do not invent facts, citations, signatures, seals or sworn statements.'
    }


def get_template(slug):
    """Return the structured pleading template for retrieval and rendering."""
    template = _get_template(slug)
    if slug in {'two-loan-summary-plaint', 'two-loan-verifying-affidavit', 'two-loan-evidence'}:
        template['related_documents'] = [item for item in ('two-loan-summary-plaint', 'two-loan-verifying-affidavit', 'two-loan-evidence') if item != slug]
    if slug in {'chattel-originating-summons', 'chattel-supporting-affidavit'}:
        template['related_documents'] = ['chattel-supporting-affidavit' if slug == 'chattel-originating-summons' else 'chattel-originating-summons']
    if slug in {'wrongful-arrest-plaint', 'wrongful-arrest-evidence'}:
        template['related_documents'] = ['wrongful-arrest-evidence' if slug == 'wrongful-arrest-plaint' else 'wrongful-arrest-plaint']
    if slug in {'property-rates-recovery-plaint', 'property-rates-evidence'}:
        template['related_documents'] = ['property-rates-evidence' if slug == 'property-rates-recovery-plaint' else 'property-rates-recovery-plaint']
    if slug in {'vehicle-sale-fraud-plaint', 'vehicle-sale-fraud-evidence'}:
        template['related_documents'] = ['vehicle-sale-fraud-evidence' if slug == 'vehicle-sale-fraud-plaint' else 'vehicle-sale-fraud-plaint']
    template['source'] = {'title': 'Civil pleading template'}
    if template['purpose'].lower().startswith('the source'):
        template['purpose'] = template['title'] + '.'
    for section in template['sections']:
        instruction = section['instruction']
        instruction = instruction.replace('The source appears to contain a jurat. ', '')
        instruction = instruction.replace(' No source lawyer or contact details are reproduced here.', '')
        instruction = instruction.replace(' The OCR source contains inconsistent dates and amounts requiring verification.', '')
        instruction = instruction.replace('Verify the historical source citation before relying on it.', 'Verify applicable law and procedure.')
        instruction = instruction.replace('Verify the source inconsistency about the party in breach and the factual and legal basis for every requested order.', 'Verify the party in breach and the factual and legal basis for every requested order.')
        instruction = instruction.replace(' The source example says 10 days; independently verify the current period and computation.', ' Independently verify the current period and computation.')
        instruction = instruction.replace(' the source example says 15 days, not a universally verified deadline.', ' independently verify the applicable deadline.')
        instruction = instruction.replace('do not assume the source’s sample period', 'independently verify the applicable deadline')
        section['instruction'] = instruction
    return template


def render(slug, values):
    """Substitute supplied string values once; preserve unknown placeholders."""
    if not isinstance(values, dict):
        raise ValueError('Input must be a JSON object')
    def replace(match):
        value = values.get(match.group(1))
        return value if isinstance(value, str) and value.strip() else match.group(0)
    return '\n\n'.join(PATTERN.sub(replace, section['text']) for section in get_template(slug)['sections'])
