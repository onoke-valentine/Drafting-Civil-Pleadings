"""Fictional, deterministic worked illustrations; not evidence or court records."""
from .templates import get_template
from .batch_plaints import DATA as BATCH_PLAINTS
from .motions import DOCUMENTS as PAIRED_APPLICATION_DOCUMENTS, example_values as application_example_values

# One invented scenario, adapted to each document's procedural position.
BASE = {
 'court':'THE HIGH COURT OF UGANDA AT KAMPALA', 'case number':'CS 000 of 20XX (illustrative only)',
 'plaintiff':'NABIRYE AMINA', 'defendant':'KATO SAMUEL', 'applicant':'NABIRYE AMINA', 'respondent':'KATO SAMUEL',
 'recipient':'Kato Samuel, Kampala, Uganda', 'client':'Nabirye Amina', 'reference':'EXAMPLE/001',
 'date':'10 March 20XX (illustrative)', 'signature':'[unsigned illustration, counsel for Nabirye Amina]',
 'filing address':'Example Legal Chambers, Kampala, Uganda (fictional)',
 'parties':'The parties are adult individuals resident in Kampala',
 'plaintiff description':'Nabirye Amina, an adult resident of Kampala', 'plaintiff address':'care of Example Legal Chambers, Kampala',
 'defendant description':'Kato Samuel, an adult resident of Kampala', 'defendant address':'Kampala, with service particulars to be confirmed',
 'claim':'recovery of UGX 3,000,000 said to be outstanding under a loan agreement',
 'transaction or background':'on 5 January 20XX the plaintiff and defendant signed an agreement concerning a loan of UGX 3,000,000',
 'obligation or duty':'the agreement provided for repayment on 5 February 20XX',
 'breach or wrongful act':'the plaintiff alleges that the amount was not paid when due',
 'loss and damage':'the plaintiff alleges loss of use of the money, with further particulars to be proved',
 'demand or notice':'a written demand dated 15 February 20XX was sent to the defendant',
 'facts':'the written agreement and demand are identified as Annexures A and B respectively in this fictional illustration',
 'jurisdiction':'the agreement was made and performance was due in Kampala, subject to confirmation of the court’s jurisdiction',
 'relief':'(a) UGX 3,000,000; (b) interest on a verified legal basis; and (c) costs',
 'complaint':'the alleged non-payment of UGX 3,000,000 after the agreed repayment date',
 'demand':'payment of UGX 3,000,000 or a written proposal for settlement',
 'response details':'Example Legal Chambers, Kampala; the applicable notice period must be independently verified',
 'summary procedure basis':'a claim for a fixed debt said to arise from a written agreement, subject to verification of eligibility',
 'agreement details':'the parties signed a written loan agreement on 5 January 20XX',
 'advance or performance':'UGX 3,000,000 was advanced on that date',
 'repayment terms and due date':'the agreed repayment date was 5 February 20XX',
 'default and demands':'no repayment was received by the due date and a demand followed on 15 February 20XX',
 'payments and balance calculation':'the plaintiff alleges no payment has been made, leaving UGX 3,000,000 outstanding',
 'summary of evidence':'Nabirye Amina would testify about the agreement, transfer and demand; the agreement and transfer record would be produced',
 'documents':'1. Loan agreement dated 5 January 20XX\n2. Transfer record dated 5 January 20XX\n3. Demand dated 15 February 20XX',
 'witnesses':'1. Nabirye Amina, on the agreement and payment\n2. A relevant records witness, if required',
 'authorities':'[Current applicable legislation, rules and authorities to be verified by counsel]',
 'response deadline':'the period specified in the summons after service, to be verified under current rules',
 'consequence':'the plaintiff may seek appropriate orders if the defendant does not respond, subject to the rules and court direction',
 'court seal':'[reserved for the court; not issued or sealed]',
 'deponent':'Nabirye Amina of Kampala', 'capacity':'the plaintiff, with personal knowledge of the agreement',
 'verification':'the account of the agreement and amount in the plaint is true to my personal knowledge',
 'jurat':'[place and date of actual swearing or affirmation to be completed]',
 'commissioner':'[authorised commissioner to complete; no oath taken]',
 'claim annexures':'the agreement and transfer record, identified as Annexures A and B',
 'information sources':'no second-hand information is relied on in this fictional example',
 'documents served':'the summons and plaint', 'service date':'20 March 20XX', 'service place':'a fictional address in Kampala',
 'method':'I identified Kato Samuel by his confirmation of his name and handed the documents to him personally',
 'date process received':'18 March 20XX', 'service response and witnesses':'he acknowledged receipt; the plaintiff’s agent was present',
 'service annexures':'a copy of the acknowledged summons, marked Annexure A',
 'response to allegations':'paragraph 1 is admitted; paragraph 2 is admitted as to identity; paragraph 3 is denied as to the outstanding balance',
 'defence facts':'Kato Samuel says that he repaid UGX 3,000,000 on 1 February 20XX',
 'defence particulars':'the alleged payment was made by transfer and was intended to settle the loan in full',
 'defence documents':'a transfer receipt dated 1 February 20XX, marked Annexure A',
 'hearing date':'15 June 20XX', 'hearing time':'10:00 a.m.', 'hearing place':'the court at Kampala',
 'orders sought':'1. The requested procedural order be granted.\n2. Costs be provided for',
 'grounds':'1. The relevant factual grounds are set out in the supporting affidavit.\n2. The applicant seeks a hearing on the merits',
 'supporting affidavit':'the affidavit of Nabirye Amina, filed with this illustration',
 'hearing details':'a date and time to be fixed by the court',
 'related suit':'Civil Suit 000 of 20XX (fictional)',
 'procedural basis':'[current applicable rules to be verified]',
 'attempts':'on 20 March and 22 March 20XX I attended the last known address in Kampala, but found no one there',
 'service enquiries':'a neighbour stated that Kato Samuel had moved and did not know his present address',
 'attempt records':'a process server’s attendance note marked Annexure A',
 'proposed method':'publication in a newspaper reasonably likely to reach him, subject to court approval',
 'property':'the fictional land described as Block 000 Plot 00, Kampala',
 'interest':'an alleged equitable mortgage over that property arising from a deposit of title',
 'questions':'1. What interest, if any, does the applicant hold?\n2. What orders, if any, are available under current law?',
 'service facts':'Kato Samuel says he did not receive the summons and first learned of the suit from counsel on 1 April 20XX',
 'annexures':'the proposed defence and payment receipt, marked Annexures A and B',
 'defence evidence':'a bank transfer receipt dated 1 February 20XX',
 'proof of service':'the process server’s affidavit on the fictional court record',
 'default':'no application is shown on the assumed court record, subject to an actual registry check',
 'served process':'the summary summons and plaint',
 'deadline calculation':'the applicable period and any extension must be verified from the actual court record',
 'legal basis':'the applicable current procedural rule must be verified',
 'judgment details':'a hypothetical default judgment entered in the suit on 20 April 20XX',
 'discovery details':'the applicant learned of the judgment on 25 April 20XX from counsel',
 'steps and delay':'the applicant contacted counsel promptly and asked for the court record; no unexplained delay is alleged',
 'dismissal details':'a hypothetical order dismissing the suit for non-appearance on 15 June 20XX',
 'reason for absence':'counsel mistakenly recorded the hearing on the wrong date',
 'timeline':'the dismissal was discovered on 16 June 20XX and counsel took steps to seek reinstatement',
 'supporting sources':'counsel’s diary and registry information, to be attached as an annexure if available',
}


def example_values(slug):
    if slug == 'treatment-misrepresentation-plaint':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'plaintiff': 'XXXX', 'defendant': 'YYYY', 'filing details': 'MMMM Advocates, [address withheld]'})
        return values
    if slug == 'fatal-security-shooting-plaint':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'plaintiffs and next friends': '1. XXXX\n2. YYYY\n3. ZZZZ, suing through next friends AAAA and BBBB', 'defendants': '1. CCCC\n2. DDDD\n3. EEEE SECURITY LIMITED', 'filing details': 'MMMM Advocates, [address withheld]'})
        return values
    if slug == 'agency-marketing-refund-plaint':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'plaintiff': 'THE REGISTERED TRUSTEES OF XXXX RETIREMENT BENEFITS SCHEME', 'defendant': 'YYYY LIMITED', 'filing details': 'MMMM Advocates, [address withheld]'})
        return values
    if slug == 'shop-goods-trespass-plaint':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'plaintiff': 'XXXX', 'defendants': '1. YYYY\n2. ZZZZ', 'filing details': 'MMMM Advocates, [address withheld]'})
        return values
    if slug == 'land-sale-balance-summary-plaint':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'plaintiff': 'XXXX', 'defendant': 'YYYY', 'signature and filing details': 'PLAINTIFF'})
        return values
    if slug == 'attorney-loan-recovery-plaint':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'plaintiff': 'XXXX', 'attorney': 'YYYY', 'defendant': 'ZZZZ', 'filing details': 'MMMM Advocates, [address withheld]'})
        return values
    if slug == 'perimeter-wall-contract-plaint':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'plaintiff': 'XXXX CONSTRUCTION LIMITED', 'defendants': '1. YYYY\n2. ZZZZ', 'filing details': 'MMMM Advocates, [address withheld]'})
        return values
    if slug == 'gps-subscription-summary-plaint':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'plaintiff': 'XXXX', 'defendant': 'YYYY LIMITED', 'filing details': 'MMMM Advocates, [address withheld]'})
        return values
    if slug == 'outdoor-advertising-refund-plaint':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'plaintiffs': '1. XXXX LIMITED\n2. YYYY LIMITED', 'defendant': 'ZZZZ AUTHORITY', 'filing details': 'MMMM Advocates, [address withheld]'})
        return values
    if slug == 'registrar-appointment-plaint':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'plaintiff': 'XXXX', 'defendant': 'YYYY UNIVERSITY', 'filing details': 'MMMM Advocates, [address withheld]'})
        return values
    if slug == 'hospital-treatment-debt-plaint':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'plaintiff': 'XXXX HOSPITAL LIMITED', 'defendant': 'YYYY LIMITED', 'filing details': 'MMMM Advocates, [address withheld]'})
        return values
    if slug == 'security-guard-injury-plaint':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'plaintiff': 'XXXX', 'first defendant': '1. YYYY', 'second defendant': '2. ZZZZ SECURITY LIMITED', 'filing details': 'MMMM Advocates, [address withheld]'})
        return values
    if slug == 'enlarge-time-defence-motion':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'applicant': 'CCCC', 'respondent': 'YYYY', 'filing details': 'MMMM Advocates, [address withheld]'})
        return values
    if slug == 'security-costs-appeal-motion':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'applicant': 'AAAA', 'respondent': 'BBBB', 'deponent': 'AAAA', 'filing details': 'MMMM Advocates, [address withheld]'})
        return values
    if slug == 'stay-execution-appeal-motion':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'applicant': 'AAAA', 'respondents': '1. BBBB SUB-COUNTY LOCAL GOVERNMENT\n2. CCCC\n3. DDDD\n4. EEEE\n5. FFFF\n6. GGGG\n7. HHHH\n8. IIII MINISTRIES', 'deponent': 'AAAA', 'filing details': 'MMMM Advocates, [address withheld]'})
        return values
    if slug == 'stay-execution-submissions':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'applicants': '1. AAAA\n2. BBBB\n3. CCCC\n4. DDDD (Administrators of the estate of the late EEEE)', 'respondent': 'FFFF LIMITED', 'deponent': 'AAAA', 'filing details': 'MMMM Advocates, [address withheld]'})
        return values
    if slug == 'substituted-service-submissions':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'applicant': 'AAAA', 'respondent': 'BBBB', 'deponent': 'AAAA', 'filing details': 'MMMM Advocates, [address withheld]'})
        return values
    if slug == 'appeal-strike-out-motion':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'applicant': 'AAAA', 'respondent': 'BBBB', 'deponent': 'AAAA', 'filing details': 'MMMM Advocates, [address withheld]'})
        return values
    if slug == 'election-petition-appeal-strike-out-motion':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'applicant': 'AAAA', 'respondent': 'BBBB', 'deponent': 'AAAA', 'filing details': '[FIRM ONE] Advocates, [address withheld], jointly with [FIRM TWO] Advocates, [address withheld]', 'joint filing details': '[FIRM ONE] Advocates, [address withheld]\n[FIRM TWO] Advocates, [address withheld]', 'applicant counsel': '[FIRM ONE] ADVOCATES', 'co-counsel': '[FIRM TWO] ADVOCATES', 'commissioner details': '[COMMISSIONER FOR OATHS]'})
        return values
    if slug == 'attachment-before-judgment-summons':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'applicant': 'AAAA LIMITED', 'respondent': 'BBBB', 'deponent': 'AAAA', 'applicant counsel': '[FIRM] ADVOCATES', 'filing details': '[FIRM] Advocates, [address withheld]', 'jurisdiction note': '[court station]'})
        return values
    if slug == 'administrator-ad-litem-execution-motion':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'applicant': 'CCCC', 'respondent 1': 'DDDD', 'respondent 2': 'EEEE', 'deceased': 'FFFF', 'deponent': 'CCCC'})
        return values
    if slug == 'execution-stay-reply-affidavit':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'applicant': 'AAAA', 'respondent': 'BBBB SACCO LTD', 'deponent': 'DDDD', 'legal officer': 'CCCC', 'filing details': 'M/S BBBB SACCO - Legal Department, [address withheld]'})
        return values
    if slug == 'substituted-party-submissions':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'applicants': '1. AAAA\n2. BBBB (Administrators of the estate of the late CCCC)', 'respondents': '1. DDDD\n2. EEEE', 'deponent': 'AAAA', 'filing details': 'MMMM Advocates, [address withheld]'})
        return values
    if slug == 'interim-administrators-opposition':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'applicants': '1. AAAA\n2. BBBB\n3. CCCC\n4. DDDD\n5. EEEE', 'respondents': 'FFFF', 'deponent': 'FFFF', 'filing details': 'MMMM Advocates, [address withheld]'})
        return values
    if slug == 'respondent-reply-affidavit':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'applicant': 'AAAA', 'respondents': '1. BBBB\n2. CCCC', 'deponent': 'BBBB', 'filing details': 'MMMM Advocates, [address withheld]'})
        return values
    if slug == 'reinstate-appeal-submissions':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'applicant': 'AAAA', 'respondent': 'BBBB', 'applicant deponent': 'AAAA', 'additional applicant deponent': 'CCCC', 'filing details': 'MMMM Advocates, [address withheld]'})
        return values
    if slug == 'stay-execution-opposition':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'applicant': 'AAAA', 'respondent': 'BBBB', 'deponent': 'BBBB', 'filing details': 'MMMM Advocates, [address withheld]'})
        return values
    if slug == 'interim-escrow-submissions':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'applicants': '1. AAAA\n2. BBBB\n3. CCCC', 'respondents': '1. DDDD\n2. EEEE\n3. FFFF', 'supporting deponent': 'AAAA', 'filing details': 'MMMM Advocates, [address withheld]'})
        return values
    if slug == 'reopening-opposition-affidavit':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'applicant': 'AAAA', 'respondent': 'BBBB', 'deponent': 'BBBB', 'filing details': 'MMMM Advocates, [address withheld]'})
        return values
    if slug == 'administrator-pendente-lite-opposition':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'applicant': 'AAAA', 'respondents': '1. BBBB\n2. CCCC\n3. DDDD', 'deponent': 'DDDD', 'filing details': 'MMMM Advocates, [address withheld]'})
        return values
    if slug == 'stay-proceedings-motion':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'applicant': 'AAAA', 'respondents': '1. BBBB\n2. CCCC\n3. DDDD', 'deponent': 'AAAA', 'filing details': 'EEEE Advocates, [address withheld]', 'counsel': 'EEEE Advocates'})
        return values
    if slug == 'stay-leave-appeal-motion':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'applicant': 'AAAA LIMITED', 'respondents': '1. REGISTRAR OF TITLES\n2. BBBB\n3. CCCC', 'deponent': 'AAAA', 'filing details': 'EEEE Advocates, [address withheld]'})
        return values
    if slug == 'administrator-ad-litem-motion':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'applicant': 'AAAA LIMITED', 'respondent': 'BBBB', 'deponent': 'CCCC', 'filing details': 'EEEE Advocates, [address withheld]', 'proposed administrator': 'BBBB'})
        return values
    if slug == 'set-aside-non-service-submissions':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'applicant': 'AAAA', 'respondent': 'BBBB', 'deponent': 'AAAA', 'filing details': 'HHHH Advocates, [address withheld]'})
        return values
    if slug == 'bill-of-costs-taxation':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'appellant': 'AAAA', 'respondent': 'BBBB', 'filing details': 'EEEE Advocates, [address withheld]'})
        return values
    if slug == 'counterclaim-strike-out-opposition':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'applicants': 'AAAA INVESTMENTS (U) LTD & 3 OTHERS', 'respondent': 'BBBB', 'filing details': 'EEEE Advocates, [address withheld]'})
        return values
    if slug == 'set-aside-ex-parte-motion':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'applicant': 'XXXX STEEL LIMITED', 'respondent': 'YYYY', 'filing details': 'MMMM Advocates, [address withheld]'})
        return values
    if slug == 'set-aside-taxation-dismissal-motion':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'applicant': 'MMMM-CLIENT COSTS RECOVERY PRACTICE', 'respondent': 'ZZZZ, A STATUTORY AUTHORITY', 'filing details': 'MMMM Advocates, [address withheld]'})
        return values
    if slug == 'shareholder-derivative-injunction-summons':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'applicant': 'AAAA INVESTMENT (U) LIMITED', 'respondents': '1. DDDD\n2. ZZZZ LIMITED', 'filing details': 'MMMM Advocates, [address withheld]'})
        return values
    if slug == 'social-media-interim-injunction-motion':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'applicant': 'XXXX', 'respondent': 'YYYY t/a [online account name withheld]', 'filing details': 'MMMM Advocates, [address withheld]'})
        return values
    if slug == 'reinstatement-dismissed-suit-motion':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'applicant': 'AAAA (U) LIMITED', 'respondent': '1. CCCC\n2. DDDD\n3. EEEE\n4. FFFF\n5. GGGG\n6. HHHH', 'filing details': 'MMMM Advocates, [address withheld]'})
        return values
    if slug == 'leave-to-appeal-ruling-motion':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'applicant': 'BBBB, as administrator of the estate of the late AAAA', 'respondent': 'THE ATTORNEY GENERAL', 'filing details': 'MMMM Advocates, [address withheld]'})
        return values
    if slug == 'security-costs-chamber-summons':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'applicant': 'XXXX', 'respondent': 'YYYY LIMITED', 'filing details': 'MMMM Advocates and Solicitors, [address withheld]'})
        return values
    if slug == 'show-cause-substituted-service-motion':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'applicant': 'XXXX', 'respondent': '1. YYYY\n2. ZZZZ', 'filing details': 'MMMM Advocates and Solicitors, [address withheld]'})
        return values
    if slug == 'default-judgment-execution-stay':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'applicant': 'XXXX', 'respondent': 'YYYY', 'deponent': 'XXXX', 'filing details': 'MMMM Advocates, [address withheld]'})
        return values
    if slug == 'execution-substituted-service-summons':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'applicant': 'XXXX', 'respondents': '1. YYYY\n2. ZZZZ', 'deponent': 'WWWW', 'filing details': 'MMMM Advocates, [address withheld]'})
        return values
    if slug == 'amend-motion-chamber-summons':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'applicant': 'XXXX', 'respondent': 'YYYY CAPITAL LIMITED', 'deponent': 'XXXX', 'filing details': 'MMMM Advocates, [address withheld]'})
        return values
    if slug == 'appeal-interim-stay-summons':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'applicant': 'XXXX ENGINEERING LIMITED', 'respondent': 'YYYY', 'deponent': 'ZZZZ', 'filing details': 'MMMM Advocates, [address withheld]'})
        return values
    if slug == 'consent-execution-interim-motion':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'applicant': 'XXXX', 'respondents': '1. YYYY ENTERPRISES LIMITED\n2. ZZZZ\n3. WWWW', 'deponent': 'XXXX', 'filing details': 'MMMM Advocates, [address withheld]'})
        return values
    if slug == 'small-claim-stay-motion':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'applicant': 'XXXX', 'respondent': 'YYYY', 'deponent': 'XXXX', 'filing details': 'MMMM Advocates, [address withheld]'})
        return values
    if slug == 'import-clearance-interim-motion':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'applicant': 'XXXX LIMITED', 'respondents': '1. THE ATTORNEY GENERAL\n2. UGANDA REVENUE AUTHORITY', 'deponent': 'ZZZZ', 'filing details': 'MMMM Advocates, [address withheld]'})
        return values
    if slug == 'amend-plaint-chamber-summons':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'applicant': 'XXXX', 'respondents': '1. YYYY BUSINESS SCHOOL\n2. ZZZZ UNIVERSITY', 'deponent': 'XXXX', 'filing details': 'MMMM Advocates, [address withheld]'})
        return values
    if slug == 'import-clearance-injunction':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'applicant': 'XXXX LIMITED', 'respondents': '1. THE ATTORNEY GENERAL\n2. UGANDA REVENUE AUTHORITY', 'deponent': 'ZZZZ', 'filing details': 'MMMM Advocates, [address withheld]'})
        return values
    if slug == 'interdiction-injunction-summons':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'applicant': 'XXXX', 'respondents': '1. Attorney General\n2. YYYY\n3. ZZZZ', 'deponent': 'XXXX', 'filing details': 'MMMM Advocates, [address withheld]'})
        return values
    if slug == 'garnishee-chamber-summons':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'applicant': 'XXXX', 'respondent': 'YYYY LIMITED', 'garnishee': 'ZZZZ BANK', 'deponent': 'XXXX', 'filing details': 'MMMM Advocates, [address withheld]'})
        return values
    if slug == 'series-loan-summary-plaint':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'plaintiff': 'XXXX COMPANY LIMITED', 'defendant': 'YYYY', 'deponent': 'ZZZZ', 'filing details': 'MMMM Advocates, [address withheld]'})
        return values
    if slug == 'performance-contract-plaint':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'plaintiff': 'XXXX LIMITED', 'defendant': 'YYYY', 'filing details': 'MMMM Advocates, [address withheld]'})
        return values
    if slug == 'pledged-vehicle-loan-plaint':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'plaintiff': 'XXXX', 'defendant': 'YYYY', 'deponent': 'XXXX', 'filing details': 'MMMM Advocates, [address withheld]'})
        return values
    if slug == 'undelivered-vehicle-plaint':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'plaintiff': 'XXXX', 'defendant': 'YYYY', 'filing details': 'MMMM Advocates, [address withheld]'})
        return values
    if slug == 'electronic-service-affidavit':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'plaintiff': 'XXXX', 'defendant': 'YYYY T/A ZZZZ', 'deponent': 'NNNN', 'filing details': 'MMMM Advocates, [address withheld]'})
        return values
    if slug in {'two-loan-summary-plaint', 'two-loan-verifying-affidavit', 'two-loan-evidence'}:
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'plaintiff': 'XXXX', 'defendants': '1. YYYY LIMITED\n2. ZZZZ', 'deponent': 'XXXX', 'filing details': 'MMMM Advocates, [address withheld]'})
        return values
    if slug in {'salary-loan-summary-plaint', 'salary-loan-verifying-affidavit'}:
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'plaintiff': 'XXXX BANK LTD', 'defendant': 'YYYY', 'filing details': 'MMMM Advocates, [address withheld]'})
        return values
    if slug in PAIRED_APPLICATION_DOCUMENTS:
        return application_example_values(slug)
    if slug in {'employment-reference-defamation-plaint', 'utility-billing-detention-plaint', 'conditional-offer-employment-defence', 'project-funds-mismanagement-defence', 'fatal-road-accident-dependency-plaint', 'insurance-premium-summary-plaint', 'summary-suit-default-application', 'unpaid-vehicle-sale-price-plaint', 'mortgage-sale-notice-plaint', 'unpaid-parts-summary-plaint', 'execution-service-refund-plaint'}:
        return {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
    if slug == 'vehicle-sale-fraud-evidence':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'plaintiff': 'XXXX', 'defendant': 'YYYY', 'filing details': 'MMMM Advocates, [address withheld]'})
        return values
    if slug in BATCH_PLAINTS:
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'plaintiff': 'XXXX', 'defendant': 'YYYY', 'filing details': 'MMMM Advocates, [address withheld]'})
        return values
    if slug in {'property-rates-recovery-plaint', 'property-rates-evidence'}:
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'plaintiff': 'XXXX TOWN COUNCIL', 'defendant': 'YYYY LIMITED', 'filing details': 'MMMM Advocates, [address withheld]'})
        return values
    if slug == 'estate-bank-account-plaint':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'plaintiffs': 'XXXX and YYYY', 'deceased': 'ZZZZ', 'defendant': 'NNNN BANK LTD', 'filing details': 'MMMM Advocates, [address withheld]'})
        return values
    if slug == 'taxi-park-eviction-plaint':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'plaintiff': 'XXXX ASSOCIATION LTD', 'defendant': 'YYYY MUNICIPAL COUNCIL', 'filing details': 'MMMM Advocates, [address withheld]'})
        return values
    if slug == 'land-sale-specific-performance':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'plaintiff': 'XXXX', 'defendant': 'YYYY', 'filing details': 'MMMM Advocates, [address withheld]'})
        return values
    if slug in {'wrongful-arrest-plaint', 'wrongful-arrest-evidence'}:
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'plaintiff': 'XXXX', 'defendant': 'YYYY BANK LTD', 'filing details': 'MMMM Advocates, [address withheld]'})
        return values
    if slug == 'vehicle-dispute-evidence':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'plaintiff': 'XXXX', 'defendant': 'YYYY', 'filing details': 'NNNN Advocates, [address withheld]'})
        return values
    if slug == 'loan-dispute-plaint':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'plaintiff': 'XXXX LTD', 'defendant': 'YYYY BANK LTD'})
        return values
    if slug in {'vehicle-dispute-defence', 'vehicle-dispute-reply'}:
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'plaintiff': 'XXXX', 'defendant': 'YYYY', 'filing details': 'MMMM Advocates, [address withheld]'})
        return values
    if slug == 'disability-compensation-plaint':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'plaintiffs': 'XXXX AND YYYY', 'defendant': 'ATTORNEY GENERAL', 'filing details': 'MMMM Advocates, [address withheld]'})
        return values
    if slug in {'family-investment-plaint', 'family-investment-evidence'}:
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'plaintiffs': 'XXXX AND YYYY', 'defendant': 'ZZZZ', 'filing details': 'MMMM Advocates, [address withheld]'})
        return values
    if slug in {'chattel-originating-summons', 'chattel-supporting-affidavit'}:
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'plaintiff': 'XXXX LTD', 'defendant': 'YYYY', 'deponent': 'ZZZZ', 'adviser': 'MMMM & Co. Advocates', 'filing address': 'MMMM & Co. Advocates, [address withheld]'})
        return values
    if slug in {'land-witness-statement', 'land-neighbour-witness', 'land-community-witness'}:
        # Deliberately illustrative labels, not a reconstruction of private facts.
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'court': 'THE [COURT] AT [COURT STATION]', 'case number': '[CASE NUMBER AND YEAR]', 'plaintiff': 'XXXX', 'defendant': 'YYYY', 'witness': 'XXXX', 'witness address': '[address withheld]', 'witness capacity': 'the plaintiff and witness', 'translator': 'ZZZZ', 'commissioner': '[authorised commissioner, if applicable]', 'filing address': 'MMMM, advocates [address withheld]', 'jurat': '[place and date to be completed]', 'translation certificate': '[languages, translation and reading-back details, if applicable]'})
        if slug != 'land-witness-statement':
            values.update({'witness': 'ZZZZ', 'witness capacity': 'a witness for the plaintiff', 'translator': 'NNNN'})
        return values
    if slug in {'joint-scheduling-memorandum-friendly-loan', 'affidavit-in-reply-leave-to-defend', 'witness-statement-defamation-clinic', 'written-submissions-leave-to-appear-defend', 'notice-of-motion-extension-time-serve-election-petition', 'consent-order-suit-cargo-security', 'written-statement-defence-fourth-defendant'}:
        fields = get_template(slug)['fields']
        values = {field: '[detail from the filed record to be verified]' for field in fields}
        batch_seven = {
            'station': 'MENGO', 'court': 'THE HIGH COURT OF UGANDA', 'suit number': 'XXX', 'application number': 'XXX', 'petition number': 'XXX', 'year': '20XX',
            'plaintiff': 'AAAA', 'defendant-1': 'BBBB', 'defendant-2': 'CCCC', 'defendant-3': 'DDDD', 'defendant-4': 'EEEE',
            'applicant': 'AAAA', 'respondent': 'BBBB', 'respondent-1': 'BBBB', 'respondent-2': 'ELECTORAL COMMISSION', 'respondent-3': 'DDDD', 'respondent-4': 'UGANDA REVENUE AUTHORITY', 'respondent-5': 'EEEE',
            'deponent': 'AAAA', 'filing details': '[FIRM] Advocates, [address withheld]', 'day': '[day]', 'month': '[month]',
            'plaintiff-1': 'AAAA', 'plaintiff-2': 'BBBB', 'defendant': 'CCCC', 'witness': 'FFFF', 'age': '51 years', 'occupation': 'nurse and clinic operator', 'residence': '[residence withheld]', 'profession': 'nurse', 'business type': 'clinic', 'place': 'MENGO', 'years': 'seventeen', 'witness-2': 'NNNN', 'person-1': 'DDDD', 'person-2': 'NNNN',
            'case 1': '[authority filed and verified by counsel]', 'case 2': '[authority filed and verified by counsel]', 'case 3': '[authority filed and verified by counsel]', 'case 4': '[authority filed and verified by counsel]', 'case 5': '[authority filed and verified by counsel]', 'case 6': '[authority filed and verified by counsel]', 'case 7': '[authority filed and verified by counsel]', 'amount': '[AMOUNT]',
            'office-1': '[OFFICE-1]', 'office-2': '[OFFICE-2]', 'notice name': 'Notice of Presentation', 'supreme-court authority': '[Supreme Court authority filed and verified]', 'number': 'XXX', 'office': '[OFFICE]',
            'appearing officer': '[officer withheld]', 'counsel-1': 'HHHH', 'counsel-2': '[name withheld]', 'amount-words': 'United States Dollars Forty Thousand', 'criminal number': 'XXX', 'revision number': 'XXX',
        }
        values.update(batch_seven)
        specific = {
            'joint-scheduling-memorandum-friendly-loan': {'station': 'MENGO', 'plaintiff': 'AAAA', 'defendant-1': 'BBBB', 'defendant-2': 'CCCC', 'filing details': '[FIRM] Advocates, P.O. Box [NUMBER] KAMPALA'},
            'affidavit-in-reply-leave-to-defend': {'court': 'THE HIGH COURT OF UGANDA', 'station': 'MBARARA', 'applicant': 'AAAA', 'respondent': 'BBBB AND CREDIT SOCIETY LIMITED', 'deponent': 'CCCC', 'filing details': '[FIRM] & CO. ADVOCATES, P.O. Box [NUMBER], KAMPALA'},
            'witness-statement-defamation-clinic': {'station': 'MENGO', 'plaintiff-1': 'AAAA', 'plaintiff-2': 'BBBB', 'defendant': 'CCCC', 'witness': 'FFFF', 'filing details': '[FIRM] ADVOCATES, [address withheld]'},
            'written-submissions-leave-to-appear-defend': {'station': 'MENGO', 'applicant': 'AAAA', 'respondent': 'BBBB', 'amount': '[AMOUNT]', 'filing details': '[FIRM] Advocates, [address withheld]'},
            'notice-of-motion-extension-time-serve-election-petition': {'court': 'MAGISTRATE’S COURT', 'station': 'MENGO', 'office-1': '[OFFICE-1]', 'office-2': '[OFFICE-2]', 'applicant': 'AAAA', 'respondent-1': 'BBBB', 'respondent-2': 'ELECTORAL COMMISSION', 'deponent': 'AAAA', 'office': '[OFFICE]', 'filing details': '[FIRM] & CO. ADVOCATES, P.O. Box [NUMBER] Nakawa, Kampala'},
            'consent-order-suit-cargo-security': {'station': 'MUKONO', 'application number': 'XXX', 'suit number': 'XXX', 'year': '20XX', 'applicant': 'AAAA', 'respondent-1': 'BBBB LIMITED', 'respondent-2': 'CCCC', 'respondent-3': 'DDDD LIMITED', 'respondent-4': 'UGANDA REVENUE AUTHORITY', 'respondent-5': 'EEEE', 'appearing officer': '[officer withheld]', 'counsel-1': 'HHHH', 'counsel-2': '[name withheld]', 'amount': '40,000', 'amount-words': 'United States Dollars Forty Thousand', 'place': 'Kenya', 'filing details': '[FIRM] Advocates, [address withheld]'},
            'written-statement-defence-fourth-defendant': {'court': 'THE CHIEF MAGISTRATE’S COURT', 'station': 'MUKONO', 'plaintiff': 'AAAA', 'defendant-1': 'BBBB', 'defendant-2': 'CCCC', 'defendant-3': 'DDDD', 'defendant-4': 'EEEE', 'criminal number': 'XXX', 'revision number': 'XXX', 'filing details': '[FIRM] & CO. ADVOCATES, Road [NAME], Mukono'},
        }
        values.update(specific[slug])
        return {field: values[field] for field in fields}
    if slug in {'joint-scheduling-memorandum-mortgage-restructure', 'submissions-enlarge-time-defence-counterclaim', 'plaint-commodity-supply', 'plaint-letters-of-administration', 'written-statement-of-defence-letters-of-administration', 'submissions-security-for-costs', 'plaint-parking-access-control'}:
        fields = get_template(slug)['fields']
        values = {field: '[detail from the filed record to be verified]' for field in fields}
        batch_nine = {
            'station': 'JINJA', 'suit number': 'XXX', 'application number': 'XXX', 'year': '20XX',
            'plaintiff-1': 'AAAA', 'plaintiff-2': 'BBBB', 'plaintiff-3': 'CCCC',
            'defendant-1': 'DDDD BANK (U) LIMITED', 'defendant-2': 'B&B EEEE COMPANY LIMITED', 'defendant-3': 'FFFF T/A NNNN (AUCTIONEER)',
            'applicant': 'AAAA', 'respondent': 'AAAA', 'respondent-1': 'BBBB', 'respondent-2': 'CCCC',
            'deceased': 'FFFF', 'trade-name': 'BBBB', 'plaintiff': 'AAAA', 'defendant': 'BBBB',
            'region': '[NAME NAME]', 'transaction day': '[day]', 'unit price': '[UNIT PRICE]',
            'translator': '[TRANSLATOR]', 'witness-1': '[WITNESS]', 'witness-2': '[WITNESS]',
            'grant day': '[day]', 'report day': '[day]', 'village': '[VILLAGE]', 'parish': '[PARISH]', 'town': '[TOWN]', 'district': '[DISTRICT]',
            'visit day': '[day]', 'police station': '[POLICE STATION]', 'inventory day': '[day]',
            'plot': '[PLOT]', 'service date': '[date]', 'instructions date': '[date]',
            'contract date': '7th December 20XX', 'notice date': '16th September 20XX', 'removal date': '18th September 20XX', 'disputed sum': '30,417,128/=',
            'day': '[day]', 'month': '[month]',
            'counsel': 'HHHH',
            'filing details': '[FIRM] & [ADVOCATES], Plot [ADDRESS], P.O. Box [NUMBER], KAMPALA',
        }
        specific = {
            'joint-scheduling-memorandum-mortgage-restructure': {'station': 'JINJA', 'filing details': '[FIRM] & [ADVOCATES] (Kampala Branch), Plot [ADDRESS], [ROAD] Road, P.O. Box [NUMBER], KAMPALA', 'counsel': 'HHHH'},
            'submissions-enlarge-time-defence-counterclaim': {'station': 'MBARARA', 'filing details': '[FIRM] & [ADVOCATES], P.O. Box [NUMBER], MBARARA'},
            'plaint-commodity-supply': {'station': 'MUKONO', 'region': '[SUB-COUNTY] Sub-County, [NAME OF] District and other parts of greater Masaka', 'filing details': '[FIRM] & [ADVOCATES], Plot [ADDRESS], P.O. Box [NUMBER], MUKONO'},
            'plaint-letters-of-administration': {'station': 'MUKONO', 'town': '[TOWN]', 'district': 'Mukono District', 'filing details': '[FIRM] & [ADVOCATES], P.O. Box [NUMBER], MUKONO'},
            'written-statement-of-defence-letters-of-administration': {'station': 'MUKONO', 'filing details': '[FIRM] & [ADVOCATES], Plot [ADDRESS], P.O. Box [NUMBER], MUKONO'},
            'submissions-security-for-costs': {'station': 'MUKONO', 'filing details': '[FIRM] & [ADVOCATES], Plot [ADDRESS], 3rd Floor, [BUILDING] House, P.O. Box [NUMBER], MUKONO'},
            'plaint-parking-access-control': {'filing details': '[FIRM] & [ADVOCATES], Plot [ADDRESS], P.O. Box [NUMBER], KAMPALA'},
        }
        values.update(batch_nine)
        values.update(specific[slug])
        return {field: values[field] for field in fields}
    if slug in {'notice-of-motion-mobile-money-reversal', 'notice-of-motion-reinstate-non-service', 'reply-to-written-statement-of-defence-service-agreement', 'written-submissions-land-encroachment', 'submissions-in-rejoinder-agent-authority', 'written-submissions-temporary-injunction-land', 'notice-of-motion-third-party-bank-disclosure'}:
        fields = get_template(slug)['fields']
        values = {field: '[detail from the filed record to be verified]' for field in fields}
        batch_ten = {
            'day': '[day]', 'month': '[month]', 'year': '20XX', 'filing details': '[FIRM] & [ADVOCATES], Plot [ADDRESS], P.O. Box [NUMBER], KAMPALA',
        }
        specific = {
            'notice-of-motion-mobile-money-reversal': {'court': 'THE CHIEF MAGISTRATE’S COURT', 'station': 'MAKINDYE', 'application number': 'XXX', 'applicant': 'AAAA', 'respondent': 'BBBB', 'time': '9:00 in the forenoon', 'line-1': '[LINE 1 withheld]', 'line-2': '[LINE 2 withheld]', 'line-1-international': '[+256 LINE 1 withheld]', 'line-2-international': '[+256 LINE 2 withheld]', 'residence': '[RESIDENCE withheld]', 'amount-total': '1,170,000/=', 'amount-words': 'One Million One Hundred Seventy Thousand Only', 'schedule': 'Date & Time | Recipient | Amount (UGX) | Transaction ID\n[06 MAY 20XX] 19:00 | [recipient 1] | 150,000/= | [ID withheld]\n[09 MAY 20XX] 12:10 | [recipient 2] | 200,000/= | [ID withheld]\n… (the full schedule as printed on the applicant’s statement is attached) …', 'place': 'KAMPALA', 'registry': 'MAKINDYE', 'jurat place': 'KAMPALA', 'filing details': '[FIRM] & [ADVOCATES], Plot [ADDRESS], P.O. Box [NUMBER], KAMPALA'},
            'notice-of-motion-reinstate-non-service': {'court': 'THE CHIEF MAGISTRATE’S COURT OF KAMPALA', 'station': 'MENGO', 'application number': 'XXX', 'suit number': 'XXX', 'suit year': '20XX', 'applicant': 'AAAA', 'respondent': 'BBBB', 'time': '9:00 in the forenoon', 'place': 'KAMPALA', 'jurat place': 'KAMPALA', 'filing details': '[FIRM] & [ADVOCATES], Plot [ADDRESS], P.O. Box [NUMBER], KAMPALA'},
            'reply-to-written-statement-of-defence-service-agreement': {'court': 'THE CHIEF MAGISTRATE’S COURT', 'station': 'MUKONO', 'suit number': 'XXX', 'plaintiff': 'AAAA', 'defendant': 'BBBB', 'amount': '16,850,000/=', 'amount-words': 'Sixteen Million Eight Hundred Fifty Thousand Only', 'place': 'MUKONO', 'filing details': '[FIRM] & [ADVOCATES], P.O. Box [NUMBER], MUKONO'},
            'written-submissions-land-encroachment': {'court': 'THE CHIEF MAGISTRATE’S COURT', 'station': 'NAKAWA AT NAKAWA', 'suit number': 'XXX', 'plaintiff': 'AAAA', 'defendant': 'BBBB', 'block': 'BLOCK 185', 'plot': 'PLOT 224/279', 'locality': 'NAKYANJA KYADONDO', 'district': 'WAKISO', 'new plot': 'PLOT 279', 'encroachment': '0.025 acres', 'place': 'KAMPALA', 'filing details': '[FIRM] & ADVOCATES, [address withheld], KAMPALA'},
            'submissions-in-rejoinder-agent-authority': {'court': 'THE CHIEF MAGISTRATE COURT', 'station': 'NAKAWA AT NAKAWA', 'suit number': '467', 'year': '2024', 'plaintiff': 'AAAA', 'defendant-1': 'BBBB', 'defendant-2': 'CCCC', 'outstanding balance': 'UGX 9,900/=', 'filing details': '[FIRM] & [ADVOCATES], Plot 30, [ROAD] Road, Ntinda, P.O. Box [NUMBER], KAMPALA'},
            'written-submissions-temporary-injunction-land': {'court': 'THE CHIEF MAGISTRATE COURT', 'station': 'GULU AT GULU', 'suit number': 'XXX', 'applicant': 'AAAA', 'respondent-1': 'BBBB', 'respondent-2': 'CCCC', 'respondent-3': 'DDDD', 'respondent-4': 'EEEE', 'head suit': 'XXX OF 20XX', 'village': '[VILLAGE]', 'sub-county': '[SUB-COUNTY]', 'district': 'GULU', 'filing details': '[FIRM] & [ADVOCATES], Plot [ADDRESS], P.O. Box [NUMBER], GULU'},
            'notice-of-motion-third-party-bank-disclosure': {'court': 'THE CHIEF MAGISTRATES COURT', 'station': 'NAKAWA HOLDEN AT NAKAWA', 'application number': 'XXX', 'applicant': 'AAAA', 'respondent-1': 'BBBB', 'respondent-2': 'CCCC', 'respondent-3': 'DDDD', 'respondent-4': 'EEEE', 'respondent-5': 'FFFF', 'sixth respondent': 'GGGG', 'time': '9:00 in the forenoon', 'account-1': '[account 1 withheld]', 'account-2': '[account 2 withheld]', 'account-3': '[account 3 withheld]', 'account-4': '[account 4 withheld]', 'account-5': '[account 5 withheld]', 'bank': 'GGGG', 'deponent': 'JJJJ', 'place': 'KAMPALA', 'filing details': '[FIRM] & [ADVOCATES], Suite 2, [ADDRESS], [ROAD] Road, Ntinda, P.O. Box [NUMBER], KAMPALA'},
        }
        values.update(batch_ten)
        values.update(specific[slug])
        return {field: values[field] for field in fields}
    if slug in {'notice-of-motion-injunction-franchise', 'answer-election-petition-lc1'}:
        fields = get_template(slug)['fields']
        values = {field: '[detail from the filed record to be verified]' for field in fields}
        batch_six_completion = {
            'notice-of-motion-injunction-franchise': {'court': 'THE HIGH COURT OF UGANDA', 'station': 'KAMPALA', 'application number': 'XXX', 'year': '20XX', 'applicant': 'AAAA', 'respondent-1': 'BBBB LIMITED', 'respondent-2': 'CCCC', 'place': 'Block 38 Plot [NUMBER], [PLACE]', 'day': '[day]', 'month': '[month]', 'filing details': '[FIRM] & [ADVOCATES], Plot [ADDRESS], P.O. Box [NUMBER], KAMPALA'},
            'answer-election-petition-lc1': {'court': 'THE CHIEF MAGISTRATES COURT', 'station': 'BUGANDA ROAD AT KAMPALA', 'petition number': 'XXX', 'year': '20XX', 'village': 'XXXX', 'petitioner': 'AAAA', 'respondent': 'BBBB', 'candidate-1': 'CCCC', 'candidate-2': 'DDDD', 'polling place': 'XXXX VILLAGE TRADING CENTRE', 'sub county': 'YYYY', 'constituency': 'ZZZZ', 'district': 'KAMPALA', 'day': '[day]', 'month': '[month]', 'filing details': '[FIRM] & CO., Plot [ADDRESS], P.O. Box [NUMBER], KAMPALA'},
        }
        values.update(batch_six_completion[slug])
        return {field: values[field] for field in fields}
    if slug in {'affidavit-in-rejoinder-review', 'notice-of-motion-execution-stay', 'affidavit-in-rejoinder-administrator-general', 'submissions-joint-account-mandate', 'notice-to-show-cause-execution', 'affidavit-in-reply-sound-level'}:
        fields = get_template(slug)['fields']
        values = {field: '[detail from the filed record to be verified]' for field in fields}
        batch_six_late = {
            'affidavit-in-rejoinder-review': {'deceased': 'EEEE', 'ministry': 'MINISTRY OF LANDS', 'company': '[VENDOR COMPANY withheld]', 'reference': 'NNN/NN/NN', 'report reference': 'NNN/NN/NN', 'opinion reference': 'NNN/NN/NN', 'contract reference': '[CONTRACT withheld]', 'filing address': 'c/o the Applicants’ Advocates, Plot [ADDRESS], P.O. Box [NNN] KAMPALA'},
            'notice-of-motion-execution-stay': {'execution application number': 'XXX', 'officer': 'THE OFFICER EFFECTING THE WARRANT'},
            'affidavit-in-rejoinder-administrator-general': {'deceased': 'THE LATE FFFF', 'village': '[VILLAGE]', 'parish': '[PARISH]', 'sub county': '[SUB-COUNTY]', 'district': 'WAKISO', 'wife-1': 'GGGG', 'wife-2': 'HHHH', 'applicant-2': 'BBBB', 'child-1': 'IIII', 'child-2': 'JJJJ', 'child-3': 'KKKK', 'child-4': 'LLLL', 'child-5': 'MMMM', 'other-children': '[CHILDREN withheld]', 'residence': '[RESIDENCE withheld]', 'grandfather': 'QQQQ', 'grandmother': 'RRRR', 'uncle': 'SSSS', 'translator': 'TTTT'},
            'submissions-joint-account-mandate': {'bank': 'BBBB BANK LIMITED', 'co-signatory': 'CCCC'},
            'notice-to-show-cause-execution': {'counsel for the decree holder': '[FIRM] & CO. ADVOCATES, COUNSEL FOR THE DECREE-HOLDER'},
            'affidavit-in-reply-sound-level': {'business': 'BBBB’S BAR'},
        }
        values.update(batch_six_late[slug])
        return {field: values[field] for field in fields}
    if slug in {'joint-scheduling-memorandum-estate-property', 'election-petition-local-government-results', 'written-submissions-opposition-leave-to-appear-defend', 'written-submissions-strike-out-appeal-out-of-time', 'specially-endorsed-plaint-import-contract', 'affidavit-in-support-injunction-swearing-in', 'chamber-summons-injunction-swearing-in'}:
        fields = get_template(slug)['fields']
        values = {field: '[detail from the filed record to be verified]' for field in fields}
        batch_eight = {
            'station': 'MENGO', 'court': 'THE HIGH COURT OF UGANDA', 'suit number': 'XXX', 'application number': 'XXX', 'petition number': '0005', 'year': '20XX',
            'plaintiff-1': 'AAAA', 'plaintiff-2': 'BBBB', 'plaintiff-3': 'CCCC', 'next-friend': 'NNNN', 'defendant': 'EEEE',
            'petitioner': 'AAAA', 'applicant': 'AAAA', 'applicant-1': 'BBBB', 'applicant-2': 'INDUSTRIAL BBBB KKKK LIMITED', 'respondent': 'AAAA', 'respondent-1': 'BBBB',
            'appeal number': '386', 'appeal year': '2022',
            'notice date': '14th April 2026', 'notification date': '29th April 2026', 'collection date': '22nd June 2026', 'record date': '19th August 2026',
            'office': 'WOMAN COUNCILLOR', 'ward': '[WARD]', 'village': '[VILLAGE] “A” VILLAGE', 'parish': '[PARISH]', 'sub-county': '[SUB-COUNTY]', 'district': 'WAKISO', 'reference': '[REF]',
            'election date': '28th July 20XX', 'clearance date': '16th September 20XX', 'time': '9:00 in the forenoon',
            'plaintiff': 'AAAA LIMITED', 'amount-usd': '22,154', 'amount-ugx': '82,584,839/=', 'contract-total': '184,944',
            'mother': 'GGGG', 'date-of-death': '9th [month] 2012', 'witness-1': 'CCCC', 'witness-2': 'DDDD', 'witness-3': 'EEEE', 'witness-4': 'FFFF',
            'witness-pl': 'HHHH', 'witness-def-1': 'IIII', 'witness-def-2': 'KKKK',
            'case-1': '[authority as cited in the filing]', 'case-2': '[authority as cited in the filing]', 'case-3': '[authority as cited in the filing]',
            'case-4': '[authority as cited in the filing]', 'case-5': '[authority as cited in the filing]', 'case-6': '[authority as cited in the filing]',
            'amount': '80,900,000/=',
            'day': '[day]', 'month': '[month]',
            'filing details': '[FIRM] & [ADVOCATES], Plot [ADDRESS], P.O. Box [NUMBER], KAMPALA',
            'counsel-2': '[FIRM TWO], Plot [ADDRESS], P.O. Box [NUMBER], KAMPALA',
        }
        specific = {
            'joint-scheduling-memorandum-estate-property': {'station': 'MENGO', 'plaintiff-1': 'AAAA', 'plaintiff-2': 'BBBB', 'plaintiff-3': 'CCCC', 'next-friend': 'NNNN', 'defendant': 'EEEE', 'filing details': '[FIRM ONE], Plot [ADDRESS], Ntinda Road, P.O. Box [NUMBER], KAMPALA'},
            'election-petition-local-government-results': {'station': 'WAKISO', 'office': 'WOMAN COUNCILLOR', 'ward': '[WARD] WARD, [DIVISION] DIVISION, NANSANA MUNICIPALITY', 'filing details': '[FIRM] & [ADVOCATES], Plot [ADDRESS], P.O. Box [NUMBER], KAMPALA'},
            'written-submissions-opposition-leave-to-appear-defend': {'court': 'THE HIGH COURT OF UGANDA AT MUKONO', 'station': 'MUKONO', 'applicant-1': 'BBBB', 'applicant-2': 'INDUSTRIAL BBBB KKKK LIMITED', 'respondent': 'AAAA', 'amount': '80,900,000/=', 'filing details': '[FIRM] & CO. ADVOCATES, P.O. Box [NUMBER] MUKONO'},
            'written-submissions-strike-out-appeal-out-of-time': {'station': 'KAMPALA', 'appeal number': '386', 'appeal year': '2022', 'applicant': 'AAAA', 'respondent': 'BBBB', 'filing details': '[FIRM] Advocates, [address withheld]'},
            'specially-endorsed-plaint-import-contract': {'station': 'WAKISO', 'plaintiff': 'AAAA LIMITED', 'defendant': 'BBBB LIMITED', 'filing details': '[FIRM] & [ADVOCATES], Plot [ADDRESS], P.O. Box [NUMBER], KAMPALA'},
            'affidavit-in-support-injunction-swearing-in': {'station': 'WAKISO', 'office': 'LC1 CHAIRPERSON', 'village': '[VILLAGE] “A” VILLAGE', 'district': 'WAKISO', 'filing details': '[FIRM] & [ADVOCATES], P.O. Box [NUMBER], KAMPALA'},
            'chamber-summons-injunction-swearing-in': {'station': 'WAKISO', 'office': 'LC1 CHAIRPERSON', 'village': '[VILLAGE] “A” VILLAGE', 'district': 'WAKISO', 'filing details': '[FIRM] & [ADVOCATES], Plot [ADDRESS], [ROAD] Road, P.O. Box [NUMBER], KAMPALA'},
        }
        values.update(batch_eight)
        values.update(specific[slug])
        return {field: values[field] for field in fields}
    from .worked_formats import WORKED_FORMAT_SLUGS
    if slug in WORKED_FORMAT_SLUGS:
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'court': 'THE HIGH COURT OF UGANDA', 'station': 'KAMPALA', 'application number': 'XXX', 'suit number': 'XXX', 'cause number': 'XXX', 'year': '20XX', 'applicant': 'AAAA', 'respondent': 'BBBB', 'plaintiff': 'AAAA', 'defendant': 'BBBB', 'petitioner': 'AAAA', 'deponent': 'AAAA', 'parties': 'AAAA', 'respondents': 'BBBB & CCCC', 'suit year': '20XX', 'applicants': '1. AAAA\n2. BBBB\n3. CCCC\n4. DDDD', 'place': 'Kampala', 'day': '[day]', 'month': '[month]', 'date': '[day] [month] 20XX', 'signature': '[unsigned illustration]', 'capacity': '[capacity of signer]', 'filing details': '[FIRM] Advocates, [address withheld]', 'defendant-1': 'BBBB (U) LTD', 'defendant-2': 'CCCC (U) LTD', 'witness': 'DDDD', 'hearing details': '[date and time fixed by the court]', 'jurat place': 'Kampala', 'jurat date': '[day] [month] 20XX', 'relief': 'the sums particularised in the schedule, with interest and costs', 'claim': 'recovery of the sums particularised', 'facts': 'the documents identified in the plaint/affidavit and annexed hereto', 'security': '[the security fixed by this Honourable Court, if any]', 'record of appeal': 'the record of the proceedings below', 'appeal number': '[number] OF 20XX', 'title': '[Worship / Lordship / Ladyship]', 'reason': '[reason to be verified]', 'party': 'AAAA', 'petition number': 'XXX', 'constituency': 'AAAA SOUTH CONSTITUENCY', 'court officer': '[authorised court officer]', 'orders sought': 'the orders set out in the notice of motion', 'grounds': 'the grounds set out in the grounds section above'})
        return {field: values[field] for field in get_template(slug)['fields']}
    values = dict(BASE)
    if slug in {'defence', 'defence-evidence', 'leave-defend-motion', 'leave-defend-affidavit', 'set-aside-motion', 'set-aside-affidavit'}:
        values.update({'applicant':'KATO SAMUEL', 'respondent':'NABIRYE AMINA', 'deponent':'Kato Samuel of Kampala', 'capacity':'the defendant with personal knowledge of the alleged repayment', 'signature':'[unsigned illustration, counsel for Kato Samuel]'})
    if slug in {'affidavit-service', 'failed-service-affidavit'}:
        values.update({'deponent':'Musa Okello of Kampala', 'capacity':'a process server with personal knowledge of the steps described'})
    if slug == 'notice-intention-to-sue': values['facts'] = 'on 5 January 20XX our client advanced UGX 3,000,000 to Kato Samuel under a written agreement, repayable on 5 February 20XX'
    if slug == 'defence': values['relief'] = 'dismissal of the suit with costs'
    if slug == 'defence-evidence': values.update({'summary of evidence':'Kato Samuel would testify that he repaid the loan, supported by the transfer receipt', 'documents':'1. Transfer receipt dated 1 February 20XX', 'witnesses':'1. Kato Samuel\n2. A relevant records witness, if required'})
    if slug == 'substituted-service-motion': values.update({'orders sought':'1. Leave to serve the summons and plaint by the method approved by court.\n2. Costs be provided for', 'grounds':'1. The process server made unsuccessful attempts at personal service.\n2. The proposed method is likely to bring notice of the suit to the respondent', 'supporting affidavit':'the affidavit of Musa Okello, process server'})
    if slug == 'leave-defend-motion': values.update({'orders sought':'1. Leave to appear and defend the summary suit.\n2. Costs be provided for', 'grounds':'1. The applicant disputes the alleged outstanding balance.\n2. The proposed defence is supported by the payment receipt', 'supporting affidavit':'the affidavit of Kato Samuel'})
    if slug == 'set-aside-motion': values.update({'orders sought':'1. The default judgment and decree be set aside.\n2. Leave to defend be granted.\n3. Appropriate relief concerning execution be granted.\n4. Costs be provided for', 'grounds':'1. The applicant says summons was not received.\n2. The applicant alleges repayment and seeks to defend', 'supporting affidavit':'the affidavit of Kato Samuel'})
    if slug == 'reinstatement-motion': values.update({'orders sought':'1. The dismissal order be set aside.\n2. The suit be reinstated for hearing.\n3. Costs be provided for', 'grounds':'1. Counsel says the hearing date was mistakenly recorded.\n2. The applicant seeks to pursue the suit', 'supporting affidavit':'the affidavit of counsel in personal conduct of the matter'})
    if slug == 'reinstatement-affidavit': values.update({'deponent':'Grace Naki of Kampala', 'capacity':'counsel in personal conduct of the fictional suit'})
    if slug == 'originating-summons': values['relief']='determination of the questions, any lawful consequential relief, and costs'
    if slug == 'taxation-bill-of-costs-submissions':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'applicant': 'AAAA', 'respondent': 'BBBB', 'capacity': 'APPLICANT', 'filing details': '[FIRM] Advocates, [address withheld]', 'counsel': '[FIRM] Advocates'})
    if slug == 'small-claims-demand-notice':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'claimant': 'AAAA', 'defendant': 'BBBB', 'claimant telephone': '[TELEPHONE]'})
    if slug == 'change-of-advocates-notice':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'plaintiff': 'AAAA', 'defendant': 'BBBB', 'instructing party': 'Plaintiff/Respondent', 'incoming firm': '[FIRM ONE] Advocates', 'incoming firm address': '[address withheld]', 'incoming firm address2': '[address withheld]', 'former firm': '[FORMER FIRM]', 'other side firm': '[OTHER SIDE FIRM]', 'other side address': '[address withheld]', 'former firm address': '[address withheld]'})
    if slug == 'summary-suit-set-aside-summons':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'applicant': 'AAAA', 'respondent': 'BBBB', 'deponent': 'AAAA', 'filing details': '[FIRM] Advocates, [address withheld]'})
    if slug == 'contempt-court-motion':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'applicant': 'AAAA', 'respondent': 'BBBB', 'deponent': 'AAAA', 'filing details': '[FIRM] Advocates, [address withheld]'})
    if slug == 'election-petition-po-submissions-respondent':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'petitioner': 'AAAA', 'first respondent': 'BBBB', 'second respondent': 'ELECTORAL COMMISSION', 'filing details': '[FIRM] Advocates, [address withheld]'})
    if slug == 'election-petition-po-submissions-petitioner':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'petitioner': 'AAAA', 'first respondent': 'BBBB', 'second respondent': 'ELECTORAL COMMISSION', 'filing details': '[FIRM] Advocates, [address withheld]'})
    if slug == 'execution-application-decree':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'plaintiff': 'AAAA', 'defendants': 'BBBB & CCCC', 'filing details': '[FIRM] Advocates, [address withheld]', 'counsel for the decree holder': '[FIRM] Advocates'})
    if slug == 'execution-show-cause-notice':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'plaintiff': 'AAAA', 'defendants': 'BBBB & CCCC', 'filing details': '[FIRM] Advocates, [address withheld]'})
    if slug == 'taxation-hearing-notice':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'applicant': 'AAAA', 'respondent': 'BBBB', 'filing details': '[FIRM] Advocates, [address withheld]'})
    if slug == 'notice-of-withdrawal':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'applicant': 'AAAA', 'respondent': 'BBBB', 'advocates': '[FIRM] Advocates', 'capacity': 'APPLICANTS'})
    if slug == 'taxation-application':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'applicant': 'AAAA', 'respondents': 'BBBB & CCCC', 'deponent': 'AAAA', 'filing details': '[FIRM] Advocates, [address withheld]', 'magistrate or registrar': 'MAGISTRATE'})
    if slug == 'taxation-opposition-submissions':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'applicant': 'AAAA', 'respondent': 'BBBB', 'filing details': '[FIRM] Advocates, [address withheld]'})
    if slug == 'taxation-rejoinder-submissions':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'applicant': 'AAAA', 'respondent': 'BBBB', 'filing details': '[FIRM] Advocates, [address withheld]', 'title': 'Worship'})
    if slug == 'preliminary-points-of-law-submissions':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'applicant': 'AAAA', 'respondent': 'BBBB', 'filing details': '[FIRM] Advocates, [address withheld]', 'title': 'Worship'})
    if slug == 'constitutional-notice-of-presentation':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'petitioner': 'AAAA', 'respondent': 'ATTORNEY GENERAL', 'respondent title': 'ATTORNEY GENERAL OF THE REPUBLIC OF UGANDA'})
    if slug == 'review-of-decree-motion':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'court': 'THE CHIEF MAGISTRATE’S COURT OF [STATION] AT [PLACE]', 'station': '[STATION]', 'application number': '[NUMBER]', 'year': '20[YEAR]', 'suit reference': 'CIVIL SUIT NO. [NUMBER] OF 20[year]', 'applicant': 'AAAA', 'respondent': 'BBBB', 'deponent': 'AAAA', 'filing details': '[FIRM] Advocates, [address withheld]', 'place and date': '[place] [day] [month] 20[year]', 'issue date': '[day] [month] 20[year]', 'jurat place': '[place]', 'jurat date': '[day] [month] 20[year]'})
    if slug == 'election-petition-expunge-affidavits-submissions':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'court': 'IN THE HIGH COURT OF UGANDA HOLDEN AT [STATION] AT [PLACE]', 'station': '[STATION]', 'application number': '[NUMBER]', 'year': '20[YEAR]', 'petition reference': 'ELECTION PETITION NO. [NUMBER] OF 20[year]', 'applicants': '1. AAAA\n2. ELECTORAL COMMISSION', 'respondent': 'BBBB', 'applicant deponents': 'AAAA and CCCC', 'number': '28', 'dates filed': '24 August 20[year], 29 August 20[year] and 3 September 20[year]', 'impugned filing dates': '24 August 20[year], 29 August 20[year] and 3 September 20[year]', 'filing details': '[FIRM] Advocates, [address withheld]', 'place and date': '[place] [day] [month] 20[year]'})
    if slug == 'consent-judgment-execution-application':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'applicant': 'AAAA', 'respondent': 'BBBB & CCCC', 'filing details': '[FIRM] Advocates, [address withheld]', 'counsel': '[FIRM] Advocates'})
    if slug == 'small-claims-execution-application':
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'claimant': 'AAAA', 'respondent': 'BBBB', 'filing details': 'CLAIMANT'})
    if slug in {'notice-of-motion-extract-summary-suit-summons', 'summary-plaint-study-leave-bonding-refund', 'election-petition-strike-out-submissions-no-jurisdiction', 'affidavit-in-rejoinder-election-petition-service', 'application-add-parties-land-sale', 'company-single-director-meeting', 'company-single-member-meeting', 'reply-to-counterclaim-loan-mukono', 'reply-to-counterclaim-land-amalgamation', 'notice-of-motion-mobile-money-wrong-number', 'application-leave-to-defend-summary-suit', 'notice-of-motion-mobile-money-fraud-release', 'opposition-stay-execution-power-of-attorney', 'affidavit-in-rejoinder-ex-parte-land-estate', 'affidavit-in-rejoinder-election-petition-late-affidavits', 'written-submissions-election-petition-no-cause', 'affidavit-in-reply-workmens-compensation-third-party', 'index-of-authorities-judicial-review-public-acquisition', 'submissions-judicial-review-public-acquisition', 'notice-of-motion-adolescent-srh-consent', 'witness-statement-estate-land-fraud', 'witness-statement-land-trespass-mediation'}:
        fields = get_template(slug)['fields']
        values = {field: '[detail from the filed record to be verified]' for field in fields}
        batch_eleven = {
            'day': '[day]', 'month': '[month]', 'year': '20XX', 'time': '9:00 in the forenoon', 'place': 'KAMPALA',
            'filing details': '[FIRM] & [ADVOCATES], Plot [ADDRESS], P.O. Box [NUMBER], KAMPALA',
        }
        specific = {
            'notice-of-motion-extract-summary-suit-summons': {'court': 'THE CHIEF MAGISTRATE’S COURT OF KAMPALA AT MENGO', 'station': 'MENGO', 'application number': 'XXX', 'suit number': 'XXX', 'suit year': '20XX', 'applicant': 'AAAA', 'respondent-1': 'BBBB', 'respondent-2': 'CCCC', 'deponent': 'AAAA', 'signatory': 'AAAA'},
            'summary-plaint-study-leave-bonding-refund': {'station': 'KAMPALA', 'suit number': 'XXX', 'year': '20XX', 'plaintiff': 'AAAA UNIVERSITY LIMITED', 'defendant': 'BBBB', 'plaintiff address': 'P.O. Box [NUMBER], KAMPALA', 'amount-words': 'Four Hundred Ninety-Three Million Five Hundred Sixty-Nine Thousand Three Hundred Seventy-Eight Only', 'amount': '493,569,378/=', 'appointment day': '[day]', 'appointment month': '[month]', 'appointment year': '20XX', 'leave-start year': '20XX', 'leave start': '[month] 20XX', 'leave end': '[month] 20XX', 'host university': '[HOST UNIVERSITY]', 'host country': '[COUNTRY]', 'extension one': '[extension as filed]', 'extension two': '[extension as filed]', 'deponent': 'AAAA', 'deponent title': 'UNIVERSITY SECRETARY'},
            'election-petition-strike-out-submissions-no-jurisdiction': {'station': 'KAMPALA', 'application number': 'XXX', 'year': '20XX', 'petition number': 'XXX', 'petition year': '20XX', 'applicant': 'AAAA', 'respondent': 'BBBB', 'petition file date': '[date as filed]', 'notice date': '[date as filed]', 'application date': '[date as filed]', 'ruling date': '[date as filed]', 'publication date': '[date as filed]', 'election petition authority': '[Local Governments Act, Cap. 138 as filed]', 'service deadline': '[date as filed]', 'days late': '[number]', 'days late statutory': '[number]', 'extension deadline': '[date as filed]', 'dismissal date': '[date as filed]'},
            'affidavit-in-rejoinder-election-petition-service': {'station': 'KAMPALA', 'office': '[OFFICE OF THE LOSING CANDIDATE, withheld]', 'locality': '[LOCALITY]', 'election date': '[date as filed]', 'application number': 'XXX', 'petition number': 'XXX', 'competition number': '[withheld]', 'petition year': '20XX', 'applicant': 'AAAA', 'respondent': 'BBBB', 'reply date': '[date as filed]', 'ssa number': 'XXX', 'ssa date': '[date as filed]', 'answer date': '[date as filed]'},
            'application-add-parties-land-sale': {'station': 'JINJA', 'application number': 'XXX', 'suit number': 'XXX', 'suit year': '20XX', 'applicant': 'AAAA', 'respondent-1': 'BBBB', 'respondent-2': 'CCCC', 'respondent-3': 'DDDD LIMITED', 'title reference': 'LRV [reference withheld]', 'hectares': '81', 'connected suit number': 'XXX', 'connected suit year': '20XX', 'place': 'JINJA'},
            'company-single-director-meeting': {'cause number': 'XXX', 'company name': 'AAAA LIMITED', 'deponent': 'AAAA', 'deceased': 'BBBB', 'death date': '[date as filed]'},
            'company-single-member-meeting': {'cause number': 'XXX', 'company name': 'AAAA LIMITED', 'deponent': 'AAAA', 'deceased': 'BBBB', 'majority shares': '99', 'minority shares': '1', 'death date': '[date as filed]', 'surviving director': 'CCCC', 'company secretary': 'DDDD'},
            'reply-to-counterclaim-loan-mukono': {'station': 'MUKONO', 'suit number': 'XXX', 'year': '20XX', 'plaintiff': 'AAAA', 'defendant-1': 'BBBB', 'defendant-2': 'CCCC LIMITED', 'deceased': 'DDDD', 'defendant-4': 'EEEE', 'defendant-5': 'FFFF', 'acknowledgment date': '[date as filed]', 'meeting note date': '[date as filed]', 'diagnosis year': '20XX', 'diagnosis': '[DIAGNOSIS withheld]', 'amount': 'USD 160,000/=', 'place': 'MUKONO'},
            'reply-to-counterclaim-land-amalgamation': {'station': 'NAKASEKE', 'suit number': 'XXX', 'year': '20XX', 'plaintiff': 'AAAA', 'defendant-1': 'BBBB', 'defendant-2': 'CCCC', 'defendant-3': 'DDDD', 'grant description': 'Letter of Administration', 'grant court': 'Chief Magistrate’s Court', 'deceased': '[the deceased, withheld]', 'death month': '[month]', 'death year': '20XX', 'grant holder': 'BBBB', 'district': 'NAKASEKE', 'consideration': 'UGX 350,000,000/=', 'consent date': '[date as filed]', 'loan agreement date': '[date as filed]', 'amalgamation description': 'AMALGAMATION OF [BLOCK REFERENCES withheld]', 'amalgamation application': 'AMALGAMATION APPLICATION [number withheld]'},
            'notice-of-motion-mobile-money-wrong-number': {'application number': 'XXX', 'suit number': 'XXX', 'suit year': '20XX', 'applicant': 'AAAA', 'respondent-1': 'BBBB', 'respondent-2': 'CCCC MOBILE MONEY (U) LIMITED', 'auction date': '[date as filed]', 'decretal amount': 'UGX 1,000,000/=', 'amount transferred': 'UGX 1,000,000/=', 'transfer date': '[date as filed]', 'number segment': '077X-XXXXXX', 'intended number': '075X-XXXXXX', 'mobile operator': 'CCCC MOBILE MONEY', 'outlet': '[OUTLET withheld]', 'police station': 'KAWEMPE POLICE STATION', 'reversal date': '[date as filed]'},
            'application-leave-to-defend-summary-suit': {'station': 'KAMPALA', 'suit number': 'XXX', 'year': '20XX', 'plaintiff': 'AAAA', 'defendant': 'BBBB', 'amount': 'UGX 57,109,987/=', 'service date': '[date as filed]', 'facilitated amount': 'UGX 50,000,000/=', 'demanded amount': 'UGX 57,109,987/=', 'filing details': 'BBBB (self-represented)'},
            'notice-of-motion-mobile-money-fraud-release': {'station': 'KAMPALA', 'room': 'BUGANDA ROAD', 'scheme name': '[SCHEME NAME withheld]', 'number': '078X-XXXXXX', 'cause number': 'XXX', 'applicant': 'AAAA', 'respondent': 'BBBB MOBILE MONEY (U) LIMITED', 'amount': '295,000/=', 'amount words': 'Two Hundred and Ninety-five Thousand Shillings Only', 'district': 'KAMPALA', 'sender 1': 'AAAA', 'recipient 1': 'BBBB', 'contact 1': '0791XXXXXX', 'amount 1': '50,000/=', 'date 1': '[date as filed]', 'id 1': '[id withheld]', 'sender 2': 'AAAA', 'recipient 2': 'CCCC', 'contact 2': '0783XXXXXX', 'amount 2': '70,000/=', 'date 2': '[date as filed]', 'id 2': '[id withheld]', 'sender 3': 'AAAA', 'recipient 3': 'DDDD', 'contact 3': '0794XXXXXX', 'amount 3': '60,000/=', 'date 3': '[date as filed]', 'id 3': '[id withheld]', 'sender 4': 'AAAA', 'recipient 4': 'EEEE', 'contact 4': '0794XXXXXX', 'amount 4': '55,000/=', 'date 4': '[date as filed]', 'id 4': '[id withheld]', 'sender 5': 'AAAA', 'recipient 5': 'FFFF', 'contact 5': '0770XXXXXX', 'amount 5': '60,000/=', 'date 5': '[date as filed]', 'id 5': '[id withheld]', 'filing details': 'THE APPLICANT (self-represented)'},
            'opposition-stay-execution-power-of-attorney': {'court': 'THE HIGH COURT OF UGANDA AT KAMPALA', 'station': 'KAMPALA', 'application number': 'XXX', 'appeal number': 'XXX', 'appeal year': '20XX', 'suit number': 'XXX', 'suit year': '20XX', 'applicant': 'AAAA', 'respondent': 'BBBB', 'noc date': '[date as filed]', 'poa date': '[date as filed]', 'jurisdiction one': 'LONDON', 'jurisdiction two': 'KAMPALA', 'place': 'KAMPALA'},
            'affidavit-in-rejoinder-ex-parte-land-estate': {'station': 'KAMPALA', 'application number': 'XXX', 'suit number': 'XXX', 'suit year': '20XX', 'applicant-1': 'AAAA', 'applicant-2': 'BBBB', 'applicant-3': 'CCCC', 'applicant-4': 'DDDD', 'attorney': '[ATTORNEY withheld]', 'respondent-1': 'EEEE', 'respondent-2': 'FFFF', 'lawyer': '[LAWYER withheld]', 'deceased': '[the deceased, withheld]', 'land suit number': 'XXX', 'land suit year': '20XX'},
            'affidavit-in-rejoinder-election-petition-late-affidavits': {'application number': 'XXX', 'year': '20XX', 'petition number': 'XXX', 'petition year': '20XX', 'applicant-1': 'AAAA', 'applicant-2': 'BBBB', 'respondent': 'CCCC', 'filing dates': '[dates as filed]', 'petition date': '[date as filed]'},
            'written-submissions-election-petition-no-cause': {'station': 'KAMPALA', 'application number': 'XXX', 'petition number': 'XXX', 'petition year': '20XX', 'applicant-1': 'AAAA', 'respondent': 'BBBB', 'deponent': 'CCCC'},
            'affidavit-in-reply-workmens-compensation-third-party': {'cause number': 'XXX', 'cause year': '20XX', 'claim number': '[CLAIM NUMBER withheld]', 'applicant': 'AAAA', 'respondent': 'BBBB', 'third party': 'CCCC INSURANCE', 'claim reference': '[REFERENCE withheld]', 'declared salary': '550,000/=', 'declared salary words': 'Five Hundred Fifty Thousand Shillings Only Per Month', 'sixty months': '33,000,000/=', 'quarter': '8,250,000/=', 'subtotal': '41,250,000/=', 'further': '5,000,000/=', 'further words': 'Five Million Shillings Only'},
            'index-of-authorities-judicial-review-public-acquisition': {'station': 'KAMPALA', 'cause number': 'XXX', 'cause year': '20XX', 'clearance date': '[date as filed]', 'clearance reference': '[REFERENCE as filed]', 'location one': '[LOCATION ONE withheld]', 'location two': '[LOCATION TWO withheld]', 'block references': '[BLOCK REFERENCES withheld]', 'applicant-1': 'AAAA', 'applicant-2': 'BBBB', 'applicant-3': 'CCCC', 'applicant-4': 'DDDD', 'deceased': 'EEEE', 'secretariat': '[SECRETARIAT withheld]', 'interested party': 'FFFF LIMITED', 'authority one': 'Millennium Tiles (U) Limited v Kampala Tiles Market Limited, Misc. Application No. 472 of 2024', 'pages one': '1-6', 'authority two': 'Associated Provincial Picture Houses Limited v Wednesbury Corporation, [1947] 2 All ER 680; [1948] 1 KB 223', 'pages two': '7-18', 'authority three': 'Dr Lam-Lagoro James v Muni University (Misc. Civil Cause No. 0007 of 2016), [2017] UGHCCD 85', 'pages three': '19-68', 'authority four': 'Balondemu David v Law Development Centre (Misc. Cause No. 61 of 2016), [2016] UGHCCD 109', 'pages four': '69-82', 'authority five': 'Kabagambe Asol & 2 Ors v Electoral Commission and Dr Kizza Besigye, Constitutional Petition No. 1 of 2006', 'pages five': '83-102', 'authority six': 'Attorney General of Hong Kong v Ng Yuen Shiu, [1983] 2 AC 629', 'pages six': '103-114', 'authority seven': 'Council of Civil Service Unions v Minister for the Civil Service, [1985] AC 374', 'pages seven': '115-141', 'authority eight': 'Geraldine Busuulwa Ssali v NSSF and 2 Ors, HCMA No. 00-CV-MA-0116-2016', 'pages eight': '142-154', 'authority nine': 'R v Gray, [1900] 2 QB 36', 'pages nine': '155-158', 'authority ten': '[AUTHORITY TEN as filed]', 'pages ten': '159-162'},
            'submissions-judicial-review-public-acquisition': {'station': 'KAMPALA', 'cause number': 'XXX', 'cause year': '20XX', 'clearance date': '[date as filed]', 'clearance reference': '[REFERENCE as filed]', 'location one': '[LOCATION ONE withheld]', 'location two': '[LOCATION TWO withheld]', 'block references': '[BLOCK REFERENCES withheld]', 'applicant-1': 'AAAA', 'applicant-2': 'BBBB', 'applicant-3': 'CCCC', 'applicant-4': 'DDDD', 'deceased': 'EEEE', 'secretariat': '[SECRETARIAT withheld]', 'interested party': 'FFFF LIMITED', 'curable defect authority': 'Millennium Tiles (U) Limited v Kampala Tiles Market Limited, Misc. Application No. 472 of 2024', 'consideration': '189,000,000,000/=', 'wednesbury application authority': 'Dr Lam-Lagoro James v Muni University (Misc. Civil Cause No. 0007 of 2016), [2017] UGHCCD 85', 'disjunctive grounds authority': 'Balondemu David v Law Development Centre (Misc. Cause No. 61 of 2016), [2016] UGHCCD 109'},
            'notice-of-motion-adolescent-srh-consent': {'cause number': 'XXX', 'applicant-1': 'AAAA', 'applicant-2': 'BBBB', 'time': '9:00 in the forenoon', 'deponent-1': 'CCCC', 'deponent-2': 'DDDD', 'filing details': '[FIRM] & [ADVOCATES] for the 1st Applicant and [FIRM] & [ADVOCATES] for the 2nd Applicant'},
            'witness-statement-estate-land-fraud': {'suit number': 'XXX', 'year': '20XX', 'plaintiff': 'AAAA (Administrator of the Estate of the late BBBB)', 'deceased': 'BBBB', 'defendant-1': 'CCCC', 'defendant-2': 'DDDD', 'defendant-3': 'EEEE', 'defendant-4': 'FFFF', 'admin cause': 'XXX', 'admin year': '20XX', 'description': 'Block [X], Plot [X] situate at [locality]', 'hectares': '1.1650', 'death date': '[date as filed]', 'death month': '[month]', 'death year': '20XX', 'hospital-1': '[HOSPITAL withheld]', 'hospital-2': '[HOSPITAL withheld]', 'icu start': '[year as filed]', 'sale month': '[month]', 'sale year': '20XX', 'resale year': '20XX', 'icu start year': '20XX', 'transfer date': '[date as filed]', 'first agreement date': '[date as filed]', 'second agreement date': '[date as filed]', 'minor': '[MINOR withheld]', 'first amount one': '30,000,000/=', 'first amount two': '5,000,000/=', 'balance date': '[date as filed]', 'station': 'KAMPALA'},
            'witness-statement-land-trespass-mediation': {'station': 'KAWEMPE', 'suit number': 'XXX', 'plaintiff': 'AAAA', 'defendant-1': 'BBBB', 'defendant-2': 'CCCC', 'defendant-3': 'DDDD', 'defendant-4': 'EEEE', 'defendant-5': 'FFFF', 'defendant-6': 'GGGG', 'defendant-7': 'HHHH', 'defendant-8': 'IIII', 'age': '[age]', 'locality': '[LOCALITY withheld]', 'division': '[DIVISION withheld]', 'district': 'KAMPALA', 'purchase month': 'FEBRUARY', 'purchase year': '20XX', 'vendor': '[VENDOR withheld]', 'decimals': '11', 'years': '18', 'possession end year': '20XX', 'rival year': '20XX', 'police station': '[POLICE STATION withheld]', 'first suit year': '20XX', 'third party': '[THIRD PARTY withheld]', 'first court': '[COURT withheld]', 'first suit number': 'XXX', 'father': '[FATHER withheld]', 'offices': '[OFFICES withheld]', 'authority': '[AUTHORITY withheld]', 'threat year': '20XX', 'criminal case': 'XXX', 'criminal year': '20XX', 'complaint year': '20XX', 'resident commissioner office': 'Office of the Resident City Commissioner, [DIVISION]', 'resident commissioner': '[RESIDENT CITY COMMISSIONER withheld]', 'sd reference': '[SD REFERENCE withheld]'},
        }
        values.update(batch_eleven)
        values.update(specific[slug])
        return {field: values[field] for field in fields}
    if slug in {'arrest-warrant-execution','arrest-warrant-renewal-application','bailiff-recommendation-letter','garnishee-reply-affidavit-insolvency','insolvency-liquidation-petition','show-cause-government-objection-submissions','show-cause-reply-submissions-applicant','representative-action-chamber-summons','representative-action-supporting-affidavit','motor-vehicle-declaration-transfer','trial-bundle-document-list','eviction-order-application','eviction-notice','bailiff-return-of-warrant-letter','warrant-of-attachment-sale','stay-execution-opposition-submissions','judicial-review-notice-motion','human-rights-enforcement-motion','caveat-removal-motion','vehicle-seizure-release-motion','mental-health-adjudication-motion','nira-disclosure-motion','distress-for-rent-certificate-motion','tenant-lockout-re-entry-motion'}:
        values = {field: '[insert ' + field + ']' for field in get_template(slug)['fields']}
        values.update({'court': 'THE CHIEF MAGISTRATE’S COURT OF [STATION] AT [PLACE]', 'station': '[STATION]', 'court station': '[STATION]', 'division': 'CIVIL DIVISION', 'year': '20[YEAR]', 'application number': '[NUMBER]', 'cause number': '[NUMBER]', 'suit number': '[NUMBER]', 'small claims number': '[NUMBER]', 'applicant': 'AAAA', 'respondent': 'BBBB', 'plaintiff': 'AAAA', 'defendant': 'BBBB', 'intending plaintiffs': '1. AAAA\n2. BBBB', 'respondents': '1. CCCC\n2. DDDD', 'petitioner': 'AAAA LIMITED', 'case number': '[NUMBER]', 'filing details': '[FIRM] Advocates, [address withheld]', 'date': '[day] [month] 20[year]', 'signature': '[unsigned illustration]', 'place': '[PLACE]', 'day': '[day]', 'month': '[month]', 'deponent': 'AAAA'})
    return {field: values[field] for section in get_template(slug)['sections'] for field in section['fields']}
