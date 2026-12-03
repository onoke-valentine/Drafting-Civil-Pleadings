"""Chamber summons and affidavit seeking restraint of threatened interdiction."""

CAPTION_TEMPLATE = '''THE REPUBLIC OF UGANDA
IN {{court}}
MISCELLANEOUS APPLICATION NO. {{application number}}
(Arising from {{main cause}})

{{applicant}} ............................ APPLICANT
VERSUS
{{respondents}} .......................... RESPONDENTS

'''
SECTIONS = [
 ('Summons caption', CAPTION_TEMPLATE + 'CHAMBER SUMMONS\n(Under {{procedural basis}})', 'Verify the appropriate court, procedural form, parties and legal basis, including any restrictions on relief against government.'),
 ('Hearing and relief', 'LET ALL PARTIES attend {{judicial officer}} in chambers on {{hearing date and time}} or soon thereafter as counsel for the Applicant or the Applicant can be heard for orders that:\n\n1. {{interim relief sought}}.\n2. {{costs}}.', 'Specify the conduct to be restrained, persons bound and duration. Verify availability against each respondent and proper service.'),
 ('Date and filing', 'DATED at {{place and date}}.\n\n____________________________\nCOUNSEL FOR THE APPLICANT\n\nDATED at {{issue place and date}}.\n\n____________________________\nREGISTRAR\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Complete the counsel and court-officer blocks as appropriate to the court’s procedure.'),
 ('Affidavit caption', CAPTION_TEMPLATE + 'AFFIDAVIT IN SUPPORT OF CHAMBER SUMMONS', 'Match the caption, parties and pending cause to the summons.'),
 ('Affidavit: background', 'I, {{deponent}} of {{deponent address}}, do solemnly make oath and state as follows:\n\n1. THAT {{capacity}}.\n\n2. THAT {{employment and appointment}}. {{appointment annexure}}.\n\n3. THAT {{respondents and roles}}.\n\n4. THAT {{pending main cause}}.', 'State the deponent’s capacity, job, relevant respondents and pending proceeding; identify actual annexures.'),
 ('Affidavit: grounds', '5. THAT {{threatened action and fair hearing}}. {{interdiction letter annexure}}.\n\n6. THAT {{advice and irreparable harm}}.\n\n7. THAT {{prima facie case}}.\n\n8. THAT {{balance of convenience}}.\n\n9. THAT {{effect on main cause}}.\n\n10. THAT {{justice of order}}.\n\n11. THAT {{truth statement}}.', 'State the facts supporting the asserted threat, harm and balance; identify any information and advice by source and belief. Verify evidence and actual annexures.'),
 ('Jurat', 'SWORN / AFFIRMED by {{deponent}}\nat {{jurat place and date}}\n\n____________________________\nDEPONENT\n\nBEFORE ME:\n____________________________\nCOMMISSIONER FOR OATHS\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Complete only upon actual oath or affirmation before an authorised officer.')]

CAPTION = '''THE REPUBLIC OF UGANDA
IN THE HIGH COURT OF UGANDA AT [COURT STATION]
(CIVIL DIVISION)
MISCELLANEOUS APPLICATION NO. [NUMBER] OF 2022
(Arising from Miscellaneous Cause No. [NUMBER] of 2022)

XXXX ..................................... APPLICANT
VERSUS
1. THE ATTORNEY GENERAL
2. YYYY, PERMANENT SECRETARY, MINISTRY OF HEALTH
3. ZZZZ, ACTING EXECUTIVE DIRECTOR, NATIONAL REFERRAL HOSPITAL
.......................................... RESPONDENTS

'''
EXAMPLE = [
 ('Summons caption', CAPTION + 'CHAMBER SUMMONS\n(Under Order 41 rule 2 of the Civil Procedure Rules, section 33 of the Judicature Act and section 98 of the Civil Procedure Act)'),
 ('Hearing and relief', '''LET ALL PARTIES attend the learned Judge in chambers on the [day] of [month], 2022 at [time] or soon thereafter as counsel for the Applicant or the Applicant can be heard for orders that:

1. A temporary injunction issue restraining the Respondents, their agents, employees or any person acting on their behalf and instructions from interdicting the Applicant pending disposal of the main cause.

2. Costs of this application be provided for.'''),
 ('Date and filing', '''DATED at [place] this [day] of [month], 2022.

____________________________
COUNSEL FOR THE APPLICANT

DATED at [place] this [day] of [month], 2022.

____________________________
REGISTRAR

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]'''),
 ('Affidavit caption', CAPTION + 'AFFIDAVIT IN SUPPORT OF CHAMBER SUMMONS'),
 ('Affidavit', '''I, XXXX, of c/o MMMM Advocates, [address withheld], do solemnly take oath and state as follows:

1. THAT I am an adult Ugandan of sound mind and the Applicant in this matter and swear this affidavit on that behalf.

2. THAT I am a public servant and a common cadre of the Ministry of Finance, Planning and Economic Development. A copy of my appointment letter is attached hereto and marked Annexure A.

3. THAT I know that the 2nd Respondent is the Permanent Secretary of the Ministry of Health, whose mandate includes organising and supervising the operations and activities of that ministry.

4. THAT I know that the 3rd Respondent is the Acting Executive Director of the national referral hospital, whose mandate includes management of service delivery activities in the hospital.

5. THAT I have filed a main application in Miscellaneous Cause No. [number] of 2022, pending hearing by this Honourable Court.

6. THAT there is a serious threat to interdict me without affording me a fair hearing. A copy of the letter requesting my interdiction from employment is attached hereto and marked Annexure B.

7. THAT in light of those developments, my lawyers have advised me that, if this Honourable Court does not issue an injunction stopping the interdiction, I am likely to suffer irreparable damage that cannot be compensated by an award of damages.

8. THAT my application in the main cause discloses a prima facie case against the Respondents, given the threatened violation of my right to a fair hearing.

9. THAT I will be more inconvenienced than the Respondents if the Court does not stop the actions complained of pending disposal of the main cause.

10. THAT if the temporary injunction is not granted the main cause shall be rendered nugatory.

11. THAT it is just and equitable that this application be granted.

12. THAT what I have stated is true and correct to the best of my knowledge and belief, save for information whose sources are disclosed herein.'''),
 ('Jurat', '''SWORN by XXXX at [place]
this [day] of [month], 2022.

____________________________
DEPONENT

BEFORE ME:
____________________________
COMMISSIONER FOR OATHS

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]''')]
