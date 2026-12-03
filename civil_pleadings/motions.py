"""Paired applications and supporting affidavits for civil proceedings."""
import re

PAIRS = {
    'substituted-service-motion': 'failed-service-affidavit',
    'leave-defend-motion': 'leave-defend-affidavit',
    'set-aside-motion': 'set-aside-affidavit',
    'reinstatement-motion': 'reinstatement-affidavit',
}
PAIRS.update({affidavit: motion for motion, affidavit in list(PAIRS.items())})

CAPTION = ('Caption', 'THE REPUBLIC OF UGANDA\nIN {{court}}\nMISCELLANEOUS APPLICATION NO. {{case number}}\n(ARISING FROM {{related suit}})\n\n{{applicant}} ................ APPLICANT\nVERSUS\n{{respondent}} ................ RESPONDENT\n\n', 'Match the court file, application and suit numbers and party roles.')


def motion(title, orders, grounds, *, chamber=False):
    opening = ('LET ALL PARTIES CONCERNED attend the court in chambers on {{hearing details}}, or as soon thereafter as counsel for the Applicant may be heard, for orders that:\n\n' if chamber else 'TAKE NOTICE that this Honourable Court shall be moved on {{hearing details}}, or as soon thereafter as counsel for the Applicant may be heard, for orders that:\n\n')
    return [
        (CAPTION[0], CAPTION[1] + title + '\n(Brought under {{procedural basis}})', CAPTION[2] + ' Verify the proper form, legal basis and whether ex parte procedure is available.'),
        ('Orders sought', opening + orders, 'Frame each order separately on its supported factual and legal basis, including costs where appropriate.'),
        ('Grounds and supporting affidavit', 'TAKE FURTHER NOTICE that the grounds of this application are contained in the affidavit of {{supporting affidavit}}, attached hereto, which shall be read and relied upon at the hearing, but briefly are:\n\n' + grounds, 'State concise grounds supported by the accompanying affidavit. Identify the actual deponent and attach only the affidavit actually filed.'),
        ('Execution and filing', ('This summons was taken out by {{signature}}.\n\n' if chamber else 'DATED at {{place}} this {{date}}.\n\n____________________________\n{{signature}}\n\n') + 'GIVEN under the hand and seal of this Honourable Court this {{court issue date}}.\n\n____________________________\nDEPUTY REGISTRAR\n\nDRAWN AND FILED BY:\n{{filing address}}', 'Counsel or applicant signs as appropriate; court signature, issue date and seal are reserved for the authorised court officer.')]


def affidavit(paragraphs):
    return [
        (CAPTION[0], CAPTION[1] + 'AFFIDAVIT IN SUPPORT OF APPLICATION', CAPTION[2]),
        ('Introduction', 'I, {{deponent}} of {{deponent address}}, do solemnly swear and state as follows:\n\n1. That I am {{capacity}} and swear this affidavit in that capacity.', 'Identify the deponent, capacity and basis of knowledge. Distinguish personal knowledge from information and state its source.'),
        ('Facts', paragraphs, 'Set out material facts in numbered paragraphs and chronological order. Attach only genuine, properly marked annexures.'),
        ('Verification and jurat', 'That what is stated above is true to the best of my knowledge and belief, except where the source of information is stated.\n\nSWORN / AFFIRMED by the said {{deponent}}\nat {{jurat}}\n\n____________________________\nDEPONENT\n\nBEFORE ME:\n{{commissioner}}\nCOMMISSIONER FOR OATHS\n\nDRAWN AND FILED BY:\n{{filing address}}', 'Complete the jurat at the actual swearing or affirmation before an authorised commissioner; do not create an executed oath or signature.')]

DOCUMENTS = {
 'substituted-service-motion': motion('CHAMBER SUMMONS (EX PARTE)', '1. {{orders sought}}.\n2. Costs of this application be provided for.', '1. {{grounds}}.\n2. The proposed method is likely to bring the summons and plaint to the Respondent’s knowledge.\n3. It is in the interests of justice that the application be granted.', chamber=True),
 'failed-service-affidavit': affidavit('2. That I was instructed to serve {{documents served}} on {{recipient}}.\n\n3. That the attempts I made to effect personal service were as follows: {{attempts}}.\n\n4. That my enquiries were {{service enquiries}}.\n\n5. That despite those efforts I have not been able to serve the Respondent personally. {{attempt records}}.\n\n6. That I believe {{proposed method}} is likely to bring the proceedings to the Respondent’s knowledge.\n\n7. That I swear this affidavit in support of the application for substituted service.'),
 'leave-defend-motion': motion('NOTICE OF MOTION', '1. The Applicant be granted {{orders sought}}.\n2. Costs of the application be provided for.', '1. {{service grounds}}.\n2. {{defence grounds}}.\n3. It is just and equitable that the Applicant be allowed to defend the suit on its merits.'),
 'leave-defend-affidavit': affidavit('2. That the Respondent instituted {{related suit}} against the Applicant.\n\n3. That {{service facts}}.\n\n4. That {{defence facts}}.\n\n5. That {{defence evidence}}.\n\n6. That {{annexures}}.\n\n7. That I seek leave to appear and defend the suit so that it may be determined on its merits.'),
 'set-aside-motion': motion('NOTICE OF MOTION', '1. {{judgment details}} be set aside.\n2. The Applicant be granted {{orders sought}}.\n3. {{execution relief}}.\n4. Costs of the application be provided for.', '1. {{service grounds}}.\n2. {{defence grounds}}.\n3. {{execution grounds}}.\n4. It is in the interests of justice that the application be granted.'),
 'set-aside-affidavit': affidavit('2. That the Respondent instituted {{related suit}} against me and {{judgment details}}.\n\n3. That {{service facts}}.\n\n4. That I learned of the proceedings and execution as follows: {{discovery details}}.\n\n5. That {{defence facts}}.\n\n6. That {{annexures}}.\n\n7. That the subsequent steps taken and the time elapsed are as follows: {{steps and delay}}.\n\n8. That I seek to defend the suit on its merits and the prejudice I face is {{prejudice}}.'),
 'reinstatement-motion': motion('NOTICE OF MOTION', '1. {{dismissal details}} be set aside.\n2. {{related suit}} be reinstated and fixed for hearing on its merits.\n3. Costs of the application be provided for.', '1. {{reason for absence}}.\n2. The Applicant remains interested in pursuing the suit.\n3. {{steps and delay}}.\n4. It is in the interests of justice and equity that the suit be reinstated.'),
 'reinstatement-affidavit': affidavit('2. That the Applicant filed {{related suit}} against the Respondent for {{claim}}.\n\n3. That the suit was fixed for hearing on {{hearing date}}.\n\n4. That I am counsel in personal conduct of the matter and {{fixing history}}.\n\n5. That {{reason for absence}}.\n\n6. That I did not attend the hearing and {{dismissal details}}.\n\n7. That I learned of the dismissal and took the following steps: {{timeline}}.\n\n8. That {{steps and delay}}.\n\n9. That the Applicant remains interested in pursuing the suit and seeks its reinstatement. {{supporting sources}}.')
}

COMMON = {
 'court': 'THE HIGH COURT OF UGANDA AT [COURT STATION]', 'case number': '[NUMBER] OF [YEAR]',
 'related suit': 'CIVIL SUIT NO. [NUMBER] OF [YEAR]', 'applicant': 'XXXX', 'respondent': 'YYYY',
 'hearing details': '[day] of [month], [year] at [time]', 'procedural basis': '[applicable provisions]',
 'place': '[place]', 'date': '[day] of [month], [year]', 'signature': 'COUNSEL FOR THE APPLICANT',
 'court issue date': '[day] of [month], [year]', 'filing address': 'MMMM Advocates, [address withheld]',
 'deponent': 'XXXX', 'deponent address': '[address withheld]', 'capacity': 'the Applicant and am conversant with the facts of this application',
 'jurat': '[place] this [day] of [month], [year]', 'commissioner': '____________________________',
}
EXAMPLES = {
 'substituted-service-motion': {'orders sought': 'leave be granted to serve the summons and plaint on the Respondent by advertisement in a newspaper approved by the Court and such service be deemed sufficient', 'grounds': 'The Applicant and the process server have made diligent but unsuccessful attempts to locate and personally serve the Respondent', 'supporting affidavit': 'ZZZZ, the process server'},
 'failed-service-affidavit': {'deponent': 'ZZZZ', 'capacity': 'an authorised process server conversant with the service attempts', 'documents served': 'the summons and plaint', 'recipient': 'YYYY, the Respondent', 'attempts': 'on 20 March and 22 March [year] I attended the Respondent’s last known address but found no one there', 'service enquiries': 'a neighbour informed me that the Respondent had moved and did not know the present address', 'attempt records': 'A copy of my attendance note is attached hereto and marked Annexure A', 'proposed method': 'advertisement in a newspaper likely to be read in the area'},
 'leave-defend-motion': {'orders sought': 'unconditional leave to appear and defend the suit', 'service grounds': 'The Applicant was not served with the summons in the summary suit', 'defence grounds': 'The Applicant disputes the debt and relies on a payment receipt and a proposed defence', 'supporting affidavit': 'XXXX, the Applicant'},
 'leave-defend-affidavit': {'service facts': 'I was not served with the summons and learned of the suit through my lawyer', 'defence facts': 'I repaid the loan of UGX 3,000,000 by bank transfer on 1 February [year] and do not owe the sum claimed', 'defence evidence': 'A copy of the bank transfer receipt is attached hereto and marked Annexure B', 'annexures': 'A copy of my draft written statement of defence is attached hereto and marked Annexure A'},
 'set-aside-motion': {'judgment details': 'The ex parte judgment and decree entered against the Applicant in the suit', 'orders sought': 'unconditional leave to appear and defend the suit', 'execution relief': 'The execution of the ex parte decree be set aside', 'service grounds': 'Service of summons on the Applicant was not effective', 'defence grounds': 'The Applicant disputes the debt and has a defence to the suit', 'execution grounds': 'The Applicant faces the sale of property unless the Court intervenes', 'supporting affidavit': 'XXXX, the Applicant'},
 'set-aside-affidavit': {'judgment details': 'an ex parte judgment and decree were entered against me', 'service facts': 'I was not served with summons and was unaware of the suit', 'discovery details': 'I saw an advertisement for the sale of my property; a copy is attached hereto and marked Annexure A', 'defence facts': 'I did not obtain the loan claimed by the Respondent and dispute the debt', 'annexures': 'My draft written statement of defence is attached hereto and marked Annexure B', 'steps and delay': 'after learning of the sale I contacted counsel and sought the court record', 'prejudice': 'the threatened sale of my property before I have had an opportunity to defend'},
 'reinstatement-motion': {'dismissal details': 'The order dismissing the suit for non-appearance', 'reason for absence': 'Counsel did not attend because the hearing date was not recorded in counsel’s diary', 'steps and delay': 'The application has been brought after counsel learned of the dismissal and obtained the court record', 'supporting affidavit': 'ZZZZ, counsel in personal conduct of the suit'},
 'reinstatement-affidavit': {'deponent': 'ZZZZ', 'capacity': 'an advocate of this Court and counsel in personal conduct of the suit', 'claim': 'a declaration of ownership of land, an injunction and damages', 'hearing date': '15 June [year]', 'fixing history': 'I instructed my clerk to fix the suit for hearing; the clerk attended the registry and the matter was eventually fixed', 'reason for absence': 'My clerk informed me of the date, but through an honest mistake I did not record it in my diary and did not know the suit was coming up', 'dismissal details': 'the suit was dismissed for non-appearance', 'timeline': 'my clerk informed me of the dismissal, and I took steps to obtain the court record and prepare this application', 'steps and delay': 'the application is brought in good faith without inordinate delay', 'supporting sources': 'A copy of the relevant diary entry is attached hereto and marked Annexure A'},
}


def fields(slug):
    return list(dict.fromkeys(re.findall(r'\{\{([^{}]+)\}\}', '\n'.join(section[1] for section in DOCUMENTS[slug]))))


def example_values(slug):
    values = {**COMMON, **EXAMPLES[slug]}
    return {field: values[field] for field in fields(slug)}
