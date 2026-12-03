"""Interim stay motion and supporting affidavit in a consent judgment execution."""

CAPTION_TEMPLATE = '''THE REPUBLIC OF UGANDA
IN {{court}}
MISCELLANEOUS APPLICATION NO. {{application number}}
(Arising from {{pending applications}})
(Arising from {{execution proceedings}})
(Also arising from {{underlying suit}})

{{applicant}} ............................ APPLICANT
VERSUS
{{respondents}} .......................... RESPONDENTS

'''
SECTIONS = [
 ('Motion caption', CAPTION_TEMPLATE + 'NOTICE OF MOTION\n(Under {{procedural basis}})', 'Verify the court, parties, proceeding numbers and applicable procedure.'),
 ('Hearing and relief', 'TAKE NOTICE that this Honourable Court shall be moved on {{hearing date and time}} or soon thereafter as counsel for the Applicant can be heard for orders that:\n\n(a) {{interim stay and duration}}.\n(b) {{costs}}.', 'Identify the decree, execution steps and duration of the interim stay, including the pending substantive application.'),
 ('Grounds', 'TAKE FURTHER NOTICE that the grounds of this application are contained in {{supporting affidavit}}, which shall be read and relied upon at the hearing, but briefly they are:\n\n1. {{underlying suit}}.\n2. {{pending stay application}}.\n3. {{threatened execution}}.\n4. {{grounds and urgency}}.\n5. {{interests of justice}}.', 'State the supporting facts and the relationship between the interim and substantive applications.'),
 ('Date and issue', 'DATED at {{place and date}}.\n\n____________________________\nCOUNSEL FOR THE APPLICANT\n\nGIVEN under my hand and seal of this Honourable Court this {{issue date}}.\n\n____________________________\n{{court officer}}\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Verify notice, issue and service.'),
 ('Affidavit caption', CAPTION_TEMPLATE + 'AFFIDAVIT IN SUPPORT OF THE NOTICE OF MOTION', 'Match the motion and underlying proceedings.'),
 ('Affidavit', 'I, {{deponent}} of {{address}}, do solemnly swear and state:\n\n1. THAT {{capacity and knowledge}}.\n\n2. THAT {{underlying suit}}. {{plaint annexure}}.\n\n3. THAT {{consent judgment chronology}}. {{consent judgment annexures}}.\n\n4. THAT {{execution application and notice}}. {{execution annexures}}.\n\n5. THAT {{bailiff return and change of mode}}. {{bailiff annexures}}.\n\n6. THAT {{warrant and properties}}. {{warrant annexure}}.\n\n7. THAT {{pending substantive stay application and threatened sale}}. {{advertisement annexure}}.\n\n8. THAT {{urgency and prejudice}}.\n\n9. THAT {{purpose and truth statement}}.', 'Verify dates and case numbers against the court record, distinguish personal knowledge and disclosed information, and use actual annexures and correct marks.'),
 ('Jurat', 'SWORN / AFFIRMED by {{deponent}} at {{jurat place and date}}.\n\n____________________________\nDEPONENT\n\nBEFORE ME:\n____________________________\nCOMMISSIONER FOR OATHS\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Complete only upon actual execution before an authorised officer.')]

CAPTION = '''THE REPUBLIC OF UGANDA
IN THE HIGH COURT OF UGANDA AT [COURT STATION]
(CIVIL DIVISION)
MISCELLANEOUS APPLICATION NO. [NUMBER] OF 2022
(Arising from Miscellaneous Application No. [NUMBER] of 2022)
(Arising from Execution No. [NUMBER] of 2021)
(Also arising from Civil Suit No. [NUMBER] of 2017)

XXXX ..................................... APPLICANT
VERSUS
1. YYYY ENTERPRISES LIMITED
2. ZZZZ
3. WWWW .................................. RESPONDENTS

'''
EXAMPLE = [
 ('Motion caption', CAPTION + 'NOTICE OF MOTION\n(Under section 98 of the Civil Procedure Act and Order 52 rules 2 and 3 of the Civil Procedure Rules)'),
 ('Hearing and relief', '''TAKE NOTICE that this Honourable Court shall be moved on the [day] of [month], 2022 at [time] in the fore/afternoon or soon thereafter as counsel for the Applicant can be heard on an application for orders that:

(a) An interim stay of execution issue staying execution of the consent judgment in Civil Suit No. [number] of 2017, pending [duration to be specified].
(b) The costs of this application be provided for.'''),
 ('Grounds', '''TAKE FURTHER NOTICE that the grounds of this application are contained in the affidavit of XXXX, the Applicant, which shall be read and relied upon at the hearing, but briefly they are:

1. The Applicant together with the 2nd and 3rd Respondents was sued by the 1st Respondent in the summary suit.
2. The Applicant has made an application for stay of execution in this Court.
3. There is an imminent threat of execution by the agents of the 1st Respondent who are in possession of a warrant of attachment and an advertisement for sale of the Applicant's properties.
4. The Applicant's application before this Honourable Court has a high chance of success.
5. It is in the interest of justice that this application be granted.'''),
 ('Date and issue', '''DATED at [place] this [day] of [month], 2022.

____________________________
COUNSEL FOR THE APPLICANT

GIVEN under my hand and the seal of this Honourable Court this [day] of [month], 2022.

____________________________
DEPUTY REGISTRAR

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]'''),
 ('Affidavit caption', CAPTION + 'AFFIDAVIT IN SUPPORT OF THE NOTICE OF MOTION'),
 ('Affidavit', '''I, XXXX, of c/o MMMM Advocates, [address withheld], do solemnly swear and state as follows:

1. THAT I am an adult Ugandan of sound mind, the Applicant, in which capacity I swear this affidavit.

2. THAT on 16 October 2017 I, together with the 2nd and 3rd Respondents, was sued by the 1st Respondent. A copy of the plaint is Attached Hereto and Marked Annexure A.

3. THAT on 29 April 2021 this Honourable Court directed that the consent judgment or decree be entered accordingly. A copy of the Court's direction is Attached Hereto and Marked Annexure B.

4. THAT on 6 May 2021 this Honourable Court endorsed the consent judgment or decree. A copy is Attached Hereto and Marked Annexure C.

5. THAT on 3 March [year to be verified] the 1st Respondent filed an application for execution against me seeking recovery of UGX 480,000,000, and a notice to show cause was issued to me. Copies are Attached Hereto and Marked Annexures D and E.

6. THAT on 11 March 2022 the 1st Respondent, through its auctioneers and court bailiffs, filed a return and requested a change of the mode of execution and a fresh application for execution against me. Copies are Attached Hereto and Marked Annexures G and H.

7. THAT on 28 March 2022 this Honourable Court issued a warrant of attachment and valuation of immovable properties, listing my properties for attachment and sale. A copy of the warrant is Attached Hereto and Marked Annexure I.

8. THAT I have made an application for stay of execution in this Court with high chances of success, and unless the interim application is granted the application for stay will be rendered nugatory.

9. THAT there is an imminent threat of execution by the agents of the 1st Respondent, who have a warrant of attachment and an advertisement for the sale of my properties. A copy of the advertisement is Attached Hereto and Marked Annexure J.

10. THAT it is fair, just and equitable that the application be allowed in the terms prayed for.

11. THAT I swear this affidavit in support of the notice of motion and what I have stated herein is true and correct to the best of my knowledge and belief.'''),
 ('Jurat', '''SWORN by XXXX at [place]
this [day] of [month], 2022.

____________________________
DEPONENT

BEFORE ME:
____________________________
COMMISSIONER FOR OATHS

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]''')]
