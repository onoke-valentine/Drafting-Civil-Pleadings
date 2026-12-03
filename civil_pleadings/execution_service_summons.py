"""Chamber summons and affidavit for substituted service of execution notices."""

CAPTION_TEMPLATE = '''THE REPUBLIC OF UGANDA
IN {{court}}
MISCELLANEOUS APPLICATION NO. {{application number}}
(Arising from {{execution application}})
(Arising from {{underlying suit}})

{{applicant}} ............................ APPLICANT
VERSUS
{{respondents}} .......................... RESPONDENTS

'''
SECTIONS = [
 ('Summons caption', CAPTION_TEMPLATE + 'CHAMBER SUMMONS (EX PARTE)\n(Under {{procedural basis}})', 'Verify jurisdiction, procedural basis and whether an ex parte application is permitted.'),
 ('Hearing and orders', 'LET ALL PARTIES concerned appear before {{judicial officer}} in chambers on {{hearing date and time}} or soon thereafter as counsel for the Applicant can be heard on an application for orders that:\n\n(a) {{fresh execution notice}}.\n(b) {{extension of time}}.\n(c) {{proposed substituted service}}.\n(d) {{costs}}.', 'Identify the exact process, each respondent, proposed mode and time for service. Verify the applicable execution procedure.'),
 ('Grounds and issue', 'TAKE FURTHER NOTICE that the grounds are contained in {{supporting affidavit}}, which shall be read and relied upon at the hearing, but briefly are:\n\n1. {{service attempts and addresses}}.\n2. {{steps to locate respondents}}.\n3. {{prior representation}}.\n4. {{proposed service and justification}}.\n5. {{interest of justice}}.\n\nThis summons was taken out by {{filing counsel}}.\n\nDATED at {{place and date}}.\n\n____________________________\nCOUNSEL FOR THE APPLICANT\n\nGIVEN under my hand and seal this {{issue date}}.\n\n____________________________\n{{court officer}}\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Explain reasonable efforts for each person, disclose information sources and justify each proposed service method.'),
 ('Affidavit caption', CAPTION_TEMPLATE + 'AFFIDAVIT IN SUPPORT OF THE APPLICATION', 'Match the summons and execution proceedings.'),
 ('Affidavit', 'I, {{deponent}} of {{address}}, do solemnly swear and state:\n\n1. THAT {{capacity and authority}}.\n\n2. THAT {{notice issued}}.\n\n3. THAT {{prior representation and disclosed source}}.\n\n4. THAT {{service attempt chronology}}.\n\n5. THAT {{inquiries and disclosed sources}}.\n\n6. THAT {{telephone and further efforts}}.\n\n7. THAT {{unserved documents}}. {{notice annexure}}.\n\n8. THAT {{reasons for substituted service}}.\n\n9. THAT {{purpose and truth statement}}.', 'Distinguish personal observations from statements by others and disclose their sources; attach only genuine and correctly marked documents.'),
 ('Jurat', 'SWORN / AFFIRMED by {{deponent}} at {{jurat place and date}}.\n\n____________________________\nDEPONENT\n\nBEFORE ME:\n____________________________\nCOMMISSIONER FOR OATHS\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Complete only upon actual execution before an authorised officer.'),
 ('Evidence caption', CAPTION_TEMPLATE + 'SUMMARY OF EVIDENCE', 'Match the summons caption and execution case.'),
 ('Evidence and lists', '{{summary of evidence}}\n\nLIST OF WITNESSES\n\n{{witnesses}}\n\nLIST OF DOCUMENTS\n\n{{documents}}\n\nLIST OF AUTHORITIES\n\n{{authorities}}\n\nDATED at {{place and date}}.\n\n____________________________\nCOUNSEL FOR THE APPLICANT\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Identify actual witnesses, notices, evidence of inquiries and verified current authorities.')]

CAPTION = '''THE REPUBLIC OF UGANDA
IN THE CHIEF MAGISTRATE'S COURT OF [COURT STATION]
MISCELLANEOUS APPLICATION NO. [NUMBER] OF 2022
(Arising from Execution Miscellaneous Application No. [NUMBER] of 2022)
(Arising from Civil Suit No. [NUMBER] of 2018)

XXXX ..................................... APPLICANT
VERSUS
1. YYYY
2. ZZZZ .................................. RESPONDENTS

'''
EXAMPLE = [
 ('Summons caption', CAPTION + 'CHAMBER SUMMONS (EX PARTE)\n(Under Order 5 rules 18 and 32, Order 51 rule 6 of the Civil Procedure Rules and section 98 of the Civil Procedure Act)'),
 ('Hearing and orders', '''LET ALL PARTIES concerned appear before the Court in chambers on the [day] of [month], 2022 at [time] in the fore/afternoon or soon thereafter as counsel for the Applicant / Plaintiff can be heard on an application for orders that:

(a) Fresh notices to show cause why execution should not issue in Civil Suit No. [number] of 2018 be issued for service on the Respondents by substituted means.
(b) Time for service of the notices to show cause be extended.
(c) The notices be served upon the Respondents by affixing copies in a conspicuous place in the courthouse and/or by publication in a daily newspaper, or in any other manner the Court deems fit.
(d) Costs of the application be provided for.'''),
 ('Grounds and issue', '''TAKE FURTHER NOTICE that the grounds are contained in the affidavit of WWWW, which shall be read and relied upon at the hearing, but briefly are:

1. The notices to show cause have not been served because the Respondents cannot be traced, their current address is unknown and neighbours say they shifted to an unknown place.
2. The Respondents cannot be served in the ordinary manner because their address is unknown.
3. Despite due diligence by the Applicant and the advocate's clerk, efforts to find the Respondents have been futile.
4. The Respondents' former lawyers withdrew from handling the suit on their behalf.
5. The Respondents can only be served by substituted service.
6. It is in the interest of justice that the orders sought be granted.

This summons was taken out by MMMM Advocates, [address withheld].

DATED at [place] this [day] of [month], 2022.

____________________________
COUNSEL FOR THE APPLICANT

GIVEN under my hand and the seal of this Court this [day] of [month], 2022.

____________________________
CHIEF MAGISTRATE / MAGISTRATE GRADE ONE

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]'''),
 ('Affidavit caption', CAPTION + 'AFFIDAVIT IN SUPPORT OF THE APPLICATION'),
 ('Affidavit', '''I, WWWW, of c/o MMMM Advocates, [address withheld], do solemnly swear and state as follows:

1. THAT I am a law clerk with the firm and an authorised process server of the High Court of Uganda and subordinate courts.

2. THAT on 18 March 2022 this Honourable Court issued notices to show cause why execution should not issue for service on the Respondents.

3. THAT counsel in personal conduct of the matter informed me that the lawyers who represented the Respondents withdrew from the case, that he informed Court of the withdrawal and that hearing notices were served by substituted means.

4. THAT on 19 March 2022 I contacted the Applicant, who took me to the Respondents' place of residence for service and informed me that the Respondents are husband and wife.

5. THAT at the residence I knocked at the gate and a gentleman came out. He told me that he was renting the premises and did not know the Respondents. On inquiry the neighbours informed us that the Respondents had shifted to an unknown address around September 2018.

6. THAT since then I have tried to contact the Respondents on their known telephone numbers; the numbers have been off and, when on, no one answers.

7. THAT I left copies of the court documents with the Applicant to continue trying to effect service on the Respondents, but service was not possible and the hearing notices remained unserved. A copy of the unserved notice is Attached Hereto and Marked Annexure A.

8. THAT all efforts to effect ordinary service have been futile as the Respondents cannot be traced.

9. THAT the Respondents can only be served with court process by substituted service and it is in the interest of justice that the orders sought be granted.

10. THAT I swear this affidavit in support of the application for substituted service of court process.

11. THAT what I have stated herein is true to the best of my knowledge and belief.'''),
 ('Jurat', '''SWORN by WWWW at [place]
this [day] of [month], 2022.

____________________________
DEPONENT

BEFORE ME:
____________________________
COMMISSIONER FOR OATHS

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]'''),
 ('Evidence caption', CAPTION + 'SUMMARY OF EVIDENCE'),
 ('Evidence and lists', '''The Applicant shall adduce evidence that efforts to personally serve court process on the Respondents have been futile because their current address is unknown and their former neighbours say they shifted to an unknown address, and that the Respondents can only be served by substituted service.

LIST OF WITNESSES

1. WWWW.
2. The Applicant.
3. Others with leave of Court.

LIST OF DOCUMENTS

1. Copies of the notices to show cause.
2. Others with leave of Court.

LIST OF AUTHORITIES

1. The Civil Procedure Act.
2. The Civil Procedure Rules.
3. Relevant case law.
4. Others with leave of Court.

DATED at [place] this [day] of [month], 2022.

____________________________
COUNSEL FOR THE APPLICANT

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]''')]
