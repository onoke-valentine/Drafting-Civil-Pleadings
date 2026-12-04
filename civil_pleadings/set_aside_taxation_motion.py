"""Notice of motion and supporting affidavit to set aside the dismissal of a taxation application for non-attendance."""

CAPTION_TEMPLATE = '''THE REPUBLIC OF UGANDA
IN {{court}}
MISCELLANEOUS APPLICATION NO. {{application number}}
(ARISING OUT OF TAXATION APPLICATION NO. {{taxation application number}} AND MISCELLANEOUS CAUSE NO. {{main cause number}})

{{applicant}} .................................. APPLICANT
VERSUS
{{respondent}} .................................. RESPONDENT

'''
SECTIONS = [
 ('Motion caption', CAPTION_TEMPLATE + 'AMENDED NOTICE OF MOTION\n(Under {{procedural basis}})', 'Verify the court, the taxation application and main cause, the parties and the procedural basis.'),
 ('Orders sought', 'TAKE NOTICE that the Registrar shall be moved on {{hearing date and time}} or as soon thereafter as counsel for the Applicant can be heard on an application for orders that:\n\n1. {{set aside dismissal}}.\n2. {{costs}}.', 'Identify the taxing officer, the date and the order sought to be set aside; state the application to be reinstated.'),
 ('Grounds', 'TAKE FURTHER NOTICE that the grounds of this application are that:\n\na. {{sufficient cause}}.\nb. {{interest of justice}}.\nand as further contained in the affidavit of {{deponent}}, annexed hereto in support of this application.', 'State the sufficient cause (illness or other inability), its date and supporting evidence; do not rely on inconvenience alone.'),
 ('Date and issue', 'DATED at {{place and date}}.\n\n____________________________\nCOUNSEL FOR THE APPLICANT\n\nGIVEN under my hand and the seal of this Court this {{issue date}}.\n\n____________________________\nREGISTRAR\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Verify issue, notice and service requirements.'),
 ('Affidavit caption', CAPTION_TEMPLATE + 'AFFIDAVIT IN SUPPORT OF AMENDED NOTICE OF MOTION', 'Match the motion and related proceedings.'),
 ('Affidavit', 'I, {{deponent}} of {{address}} do hereby swear and state as follows:\n\n1. THAT I am {{capacity}}.\n\n2. THAT {{order for taxation}}. {{annexure}}.\n\n3. THAT {{taxation application filed}}.\n\n4. THAT {{illness}}. {{annexure}}.\n\n5. THAT {{non-attendance and dismissal}}. {{annexure}}.\n\n6. THAT {{appeal filed}}. {{annexure}}.\n\n7. THAT {{taxing officer without jurisdiction}}.\n\n8. THAT {{swearing for set aside}}.\n\n9. THAT {{interest of justice}}.\n\n10. THAT {{truth and sources}}.', 'Verify the illness and its onset, the request to hold a brief, the dismissal order, the appeal ruling and the advice of counsel; attach genuine medical and court documents.'),
 ('Jurat', 'SWORN at {{jurat place}} this {{jurat date}} by the said {{deponent}}.\n\n____________________________\nDEPONENT\n\nBEFORE ME:\n____________________________\nCOMMISSIONER FOR OATHS\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Complete only upon an actual oath before an authorised officer.')]

CAPTION = '''THE REPUBLIC OF UGANDA
IN THE HIGH COURT OF UGANDA AT [COURT STATION]
(CIVIL DIVISION)
MISCELLANEOUS APPLICATION NO. [NUMBER] OF 2026
(ARISING OUT OF TAXATION APPLICATION NO. 97 OF 2025 AND MISCELLANEOUS CAUSE NO. 15 OF 2025)

MMMM-CLIENT COSTS RECOVERY PRACTICE ...... APPLICANT
VERSUS
ZZZZ, A STATUTORY AUTHORITY ................... RESPONDENT

'''
EXAMPLE = [
 ('Motion caption', CAPTION + 'AMENDED NOTICE OF MOTION\n(Under Order 9 rule 23(1) and Order 52 rules 1 & 3 of the Civil Procedure Rules, S.I. 71-1)'),
 ('Orders sought', '''TAKE NOTICE that the Registrar shall be moved on the [day] of [month], 2026 at [time] o'clock or as soon thereafter as counsel for the Applicant can be heard on an application for orders that:

1. The order of the taxing officer dismissing Taxation Application No. 97 of 2025 dated 29 August 2025 be set aside.
2. Provision be made for the costs of this application.'''),
 ('Grounds', '''TAKE FURTHER NOTICE that the grounds of this application are that:

a. There is sufficient cause for non-attendance of the applicant's advocate as he fell sick on 28 August 2025, the day before the hearing.
b. It is just and equitable and in the interests of justice that this Court sets aside the order of dismissal.

and as further contained in the affidavit of DDDD, annexed hereto in support of this application.'''),
 ('Date and issue', '''DATED at [place] this [day] of [month], 2026.

____________________________
COUNSEL FOR THE APPLICANT

GIVEN under my hand and the seal of this Court this [day] of [month], 2026.

____________________________
REGISTRAR

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]'''),
 ('Affidavit caption', CAPTION + 'AFFIDAVIT IN SUPPORT OF AMENDED NOTICE OF MOTION'),
 ('Affidavit', '''I, DDDD, of [address withheld] do hereby swear and state as follows:

1. I am an adult male Ugandan of sound mind and an advocate of the Courts of the Judicature and the Managing Partner of MMMM Advocates, and I swear this affidavit in that capacity.

2. On 28th July 2025, this Court in Miscellaneous Cause No. 15 of 2025, MMMM Advocates v ZZZZ, ordered that the applicant's advocates–client bill of costs be taxed. A copy of the order is Attached Hereto and Marked Annexure A.

3. On 30th June 2025, the Applicant filed Taxation Application No. 97 of 2025 for taxation of the advocates–client bill of costs.

4. On 28th August 2025, I fell sick and sought medical attention which revealed that I had malaria. A copy of the medical report is Attached Hereto and Marked Annexure B.

5. On 29th August 2025, I requested EEEE, a lawyer working with MMMM Advocates, to proceed to court to get an advocate to adjourn the application on my behalf. However, I am informed by the said EEEE that by the time he got an advocate to agree to hold my brief, the taxing officer had dismissed the application for my non-attendance. A copy of the order is Attached Hereto and Marked Annexure C.

6. On 16th September 2025, I filed Taxation Appeal No. 11 of 2025 seeking an order that the dismissal of Taxation Application No. 97 of 2025 be set aside. The trial judge upheld the respondent's preliminary objection on the proper procedure to be followed. A copy of the ruling dated 21st April 2026 is Attached Hereto and Marked Annexure D.

7. I am advised by the Applicant's lawyers that the taxing officer illegally reviewed and/or set aside the order of this Court in the Cause in any event.

8. I swear this affidavit in support of an application seeking orders that the dismissal of Taxation Application No. 97 of 2025 be set aside, and that the Applicant's advocates–client bill of costs be taxed.

9. It is in the interest of justice that this Court grants this application.

10. Save for what is stated to be based on information, which information I verily believe to be true, what is stated herein is true and correct to the best of my knowledge.'''),
 ('Jurat', '''SWORN at [place] this [day] of [month], 2026 by the said DDDD.

____________________________
DEPONENT

BEFORE ME:
____________________________
COMMISSIONER FOR OATHS

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]''')]
