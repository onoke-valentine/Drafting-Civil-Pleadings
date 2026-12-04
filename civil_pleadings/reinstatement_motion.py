"""Notice of motion, supporting affidavit and summary of evidence for reinstatement of a dismissed suit."""

CAPTION_TEMPLATE = '''THE REPUBLIC OF UGANDA
IN {{court}}
MISCELLANEOUS APPLICATION NO. {{application number}}
(ARISING FROM CIVIL SUIT NO. {{underlying suit number}})

{{applicant}} .................................. APPLICANT
VERSUS
{{respondent}} ................................... RESPONDENT(S)

'''
SECTIONS = [
 ('Motion caption', CAPTION_TEMPLATE + 'NOTICE OF MOTION\n(Under {{procedural basis}})', 'Verify the court, dismissed suit, parties and procedural basis.'),
 ('Orders sought', 'TAKE NOTICE that this Honourable Court shall be moved on {{hearing date and time}} or soon afterwards as counsel for the Applicant can be heard on an application for orders that:\n\n1. {{set aside dismissal}}.\n2. {{reinstatement}}.\n3. {{costs}}.', 'Identify the dismissal order and the suit to be reinstated.'),
 ('Grounds', 'TAKE FURTHER NOTICE that the grounds upon which this application is based are contained in the affidavit of {{deponent}}, which shall be read and relied upon at the hearing, but briefly are:\n\n1. {{no information from lawyers}}.\n2. {{delay and non-service}}.\n3. {{addresses established}}.\n4. {{dismissal}}.\n5. {{continuing interest}}.\n6. {{interest of justice}}.', 'State the reason for non-appearance and the steps taken to cure it; do not rely on counsel\'s conduct alone.'),
 ('Date and issue', 'DATED at {{place and date}}.\n\n____________________________\nCOUNSEL FOR THE APPLICANT\n\nLODGED in the Court Registry on {{lodging date}}.\n\n____________________________\nDEPUTY REGISTRAR\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Verify lodging, issue, notice and service requirements.'),
 ('Affidavit caption', CAPTION_TEMPLATE + 'AFFIDAVIT IN SUPPORT', 'Match the motion and related proceedings.'),
 ('Affidavit', 'I, {{deponent}} of {{address}}, do solemnly make oath and sincerely state as follows:\n\n1. That I am {{capacity}}.\n\n2. That {{suit and claim}}.\n\n3. That {{appearances and non-service}}.\n\n4. That {{addresses established}}.\n\n5. That {{dismissal}}. {{annexure}}.\n\n6. That {{former lawyers}}.\n\n7. That {{continuing interest}}.\n\n8. That {{new advocates}}.\n\n9. That {{advice}}.\n\n10. That {{interest of justice}}.\n\n11. That {{truth and sources}}.', 'Verify the dismissal order, appearances, service history and the applicant\'s continuing interest; attach the dismissal order.'),
 ('Jurat', 'SWORN at {{jurat place}} this {{jurat date}} by the said {{deponent}}.\n\n____________________________\nDEPONENT\n\nBEFORE ME:\n____________________________\nCOMMISSIONER FOR OATHS\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Complete only upon an actual oath before an authorised officer.'),
 ('Summary of evidence', CAPTION_TEMPLATE + 'SUMMARY OF EVIDENCE\n\nThe Applicant shall adduce evidence to show that {{sufficient cause}}.\n\nLIST OF WITNESSES\n1. The Applicant.\n2. Any other witness with leave of Court.\n\nLIST OF DOCUMENTS\n1. All annexures to the application.\n2. Any other document with leave of Court.\n\nLIST OF AUTHORITIES\n1. The Civil Procedure Act.\n2. The Civil Procedure Rules.\n3. Any other authority with leave of Court.\n\nDATED at {{place and date}}.\n\n____________________________\nCOUNSEL FOR THE APPLICANT', 'State the evidence and authorities relied upon; disclose only what is lawful and necessary.')]

CAPTION = '''THE REPUBLIC OF UGANDA
IN THE HIGH COURT OF UGANDA AT [COURT STATION]
(CIVIL DIVISION)
MISCELLANEOUS APPLICATION NO. [NUMBER] OF 2026
(ARISING FROM CIVIL SUIT NO. 136 OF 2020)

AAAA (U) LIMITED ............................... APPLICANT
VERSUS
1. CCCC
2. DDDD
3. EEEE
4. FFFF
5. GGGG
6. HHHH ........................................ RESPONDENTS

'''
EXAMPLE = [
 ('Motion caption', CAPTION + 'NOTICE OF MOTION\n(Under section 98 of the Civil Procedure Act and Order 9 rule 18 of the Civil Procedure Rules)'),
 ('Orders sought', '''TAKE NOTICE that this Honourable Court shall be moved on the [day] of [month], 2026 at [time] o'clock in the fore/afternoon or soon afterwards as counsel for the Applicant can be heard on an application for orders that:

1. The order of dismissal of Civil Suit No. 136 of 2020 be set aside.
2. Civil Suit No. 136 of 2020 be reinstated.
3. Costs of this application be in the cause.'''),
 ('Grounds', '''TAKE FURTHER NOTICE that the grounds upon which this application is based are contained in the affidavit of BBBB, which shall be read and relied upon at the hearing of this application, but briefly are:

1. The Applicant was never informed by its lawyers about the dates when the matter was coming up for hearing.
2. The hearing of the matter was delayed as it was pending service on the 2nd, 5th and 6th Respondents.
3. The Applicant has since established the location of the 2nd, 5th and 6th Respondents.
4. Civil Suit No. 136 of 2020 was dismissed on 26 February 2026.
5. The Applicant is still interested in prosecuting the matter as the monies remain unpaid.
6. It is in the interest of justice that this application is granted.'''),
 ('Date and issue', '''DATED at [place] this [day] of [month], 2026.

____________________________
COUNSEL FOR THE APPLICANT

LODGED in the Court Registry on [day] of [month], 2026.

____________________________
DEPUTY REGISTRAR

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]'''),
 ('Affidavit caption', CAPTION + 'AFFIDAVIT IN SUPPORT'),
 ('Affidavit', '''I, BBBB, of c/o MMMM Advocates, [address withheld], do solemnly make oath and sincerely state as follows:

1. That I am a male adult Ugandan of sound mind, recovery officer of the Applicant herein, and swear this affidavit in that capacity.

2. That sometime in 2020 the Applicant filed Civil Suit No. 136 of 2020 against the Respondents for recovery of UGX 62,616,500 and costs arising out of a fraudulent sale of land.

3. That we appeared on several occasions but the hearing of the matter did not take place due to non-service of the 2nd, 5th and 6th Respondents.

4. That I have since established the location of the 2nd, 5th and 6th Respondents for proper service.

5. That however, Civil Suit No. 136 of 2020 was on 26 February 2026 dismissed for non-appearance of both parties. A copy of the order of dismissal is Attached Hereto and Marked Annexure A.

6. That my former lawyers did not inform me about the hearing date and neither did they appear in court on the day the matter was coming up.

7. That I still have an interest in prosecuting the case to recover the company's money.

8. That the Applicant has since instructed another firm of advocates, MMMM Advocates, to handle the matter.

9. That I have been advised by my new lawyers that it is through this application that court can reinstate the case, which advice I believe to be true.

10. That it is in the interest of justice that the suit be reinstated.

11. That whatever is stated herein is true and correct to the best of my knowledge and belief, save for the information whose source is disclosed.'''),
 ('Jurat', '''SWORN at [place] this [day] of [month], 2026 by the said BBBB.

____________________________
DEPONENT

BEFORE ME:
____________________________
COMMISSIONER FOR OATHS

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]'''),
 ('Summary of evidence', '''THE REPUBLIC OF UGANDA
IN THE HIGH COURT OF UGANDA AT [COURT STATION]
(CIVIL DIVISION)
MISCELLANEOUS APPLICATION NO. [NUMBER] OF 2026
(ARISING FROM CIVIL SUIT NO. 136 OF 2020)

AAAA (U) LIMITED ............................... APPLICANT
VERSUS
1. CCCC
2. DDDD
3. EEEE
4. FFFF
5. GGGG
6. HHHH ........................................ RESPONDENTS

SUMMARY OF EVIDENCE

The Applicant shall adduce evidence to show that there is sufficient cause to warrant reinstatement of the suit.

LIST OF WITNESSES
1. The Applicant.
2. Any other witness with leave of Court.

LIST OF DOCUMENTS
1. All annexures to the application.
2. Any other document with leave of Court.

LIST OF AUTHORITIES
1. The Civil Procedure Act.
2. The Civil Procedure Rules.
3. Any other authority with leave of Court.

DATED at [place] this [day] of [month], 2026.

____________________________
COUNSEL FOR THE APPLICANT''')]
