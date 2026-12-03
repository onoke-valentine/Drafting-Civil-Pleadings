"""Chamber summons and affidavit seeking leave to amend a motion and affidavit."""

CAPTION_TEMPLATE = '''THE REPUBLIC OF UGANDA
IN {{court}}
MISCELLANEOUS APPLICATION NO. {{application number}}
(Arising from {{pending application}})
(Arising from {{prior application}})
(Arising from {{underlying suit}})

{{applicant}} ............................ APPLICANT
VERSUS
{{respondent}} ........................... RESPONDENT

'''
SECTIONS = [
 ('Summons caption', CAPTION_TEMPLATE + 'CHAMBER SUMMONS\n(Under {{procedural basis}})', 'Verify jurisdiction and whether the proposed procedure and relief for amending each document are available.'),
 ('Hearing and orders', 'LET ALL PARTIES concerned attend {{judicial officer}} in chambers on {{hearing date and time}} or soon thereafter as counsel for the Applicant can be heard for orders that:\n\n1. {{leave or other relief concerning motion and affidavit}}.\n2. {{costs}}.\n\nThe grounds are supported by {{supporting affidavit}}, which shall be read and relied upon, and briefly are:', 'Identify the actual documents, proposed changes and appropriate relief; do not assume that an already sworn affidavit may be amended.'),
 ('Grounds and issue', '1. {{prior instructions and filing}}.\n2. {{reason for proposed changes}}.\n3. {{timing and stage}}.\n4. {{prejudice and opportunity to respond}}.\n5. {{interests of justice}}.\n\nDATED at {{place and date}}.\n\n____________________________\nCOUNSEL FOR THE APPLICANT\n\nGIVEN under my hand and seal this {{issue date}}.\n\n____________________________\n{{court officer}}\n\nDRAWN AND FILED BY:\n{{filing details}}', 'State supported reasons and consider prejudice, case management and service.'),
 ('Affidavit caption', CAPTION_TEMPLATE + 'AFFIDAVIT IN SUPPORT OF APPLICATION', 'Match the summons and related proceedings.'),
 ('Affidavit', 'I, {{deponent}} of {{address}}, do solemnly make oath and state:\n\n1. THAT {{capacity and knowledge}}.\n\n2. THAT {{underlying claim}}.\n\n3. THAT {{instructions and previous application}}.\n\n4. THAT {{reasons for changes and representation}}.\n\n5. THAT {{timing and proposed documents}}. {{proposed documents annexures}}.\n\n6. THAT {{prejudice and opportunity to respond}}.\n\n7. THAT {{purpose and truth statement}}.', 'Identify personal knowledge and sources, actual proposed documents and genuine annexure marks. Do not include unsupported allegations.'),
 ('Jurat', 'SWORN / AFFIRMED by {{deponent}} at {{jurat place and date}}.\n\n____________________________\nDEPONENT\n\nBEFORE ME:\n____________________________\nCOMMISSIONER FOR OATHS\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Complete only upon actual oath or affirmation before an authorised officer.'),
 ('Evidence caption', CAPTION_TEMPLATE + 'SUMMARY OF EVIDENCE FOR THE DEFENDANT / APPLICANT', 'Match the summons caption.'),
 ('Evidence and lists', '{{summary of evidence}}\n\nLIST OF WITNESSES\n\n{{witnesses}}\n\nLIST OF DOCUMENTS\n\n{{documents}}\n\nLIST OF AUTHORITIES\n\n{{authorities}}\n\nDATED at {{place and date}}.\n\n____________________________\nCOUNSEL FOR THE APPLICANT\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Identify the actual witnesses, proposed documents, annexures and applicable current authorities.')]

CAPTION = '''THE REPUBLIC OF UGANDA
IN THE CHIEF MAGISTRATE'S COURT OF [COURT STATION]
MISCELLANEOUS APPLICATION NO. [NUMBER] OF 2024
(Arising from Miscellaneous Application No. [NUMBER] of 2023)
(Arising from Miscellaneous Application No. [NUMBER] of 2023)
(Arising from Civil Suit No. [NUMBER] of 2023)

XXXX ..................................... APPLICANT
VERSUS
YYYY CAPITAL LIMITED ..................... RESPONDENT

'''
EXAMPLE = [
 ('Summons caption', CAPTION + 'CHAMBER SUMMONS\n(Under section 98 of the Civil Procedure Act, Order 6 rule 19 and [other applicable provision to be verified] of the Civil Procedure Rules)'),
 ('Hearing and orders', '''LET ALL PARTIES concerned attend the Grade I Magistrate's chambers on the [day] of [month], 2024 at [time] in the forenoon or soon thereafter as counsel for the Defendant / Applicant can be heard on an application for orders that:

1. The Applicant be allowed to amend the notice of motion and the affidavit in support of the notice of motion.
2. Costs of the application be provided for.

The grounds of the application are supported by the affidavit of XXXX and briefly are:'''),
 ('Grounds and issue', '''1. The Applicant instructed his previous advocate to file a notice of motion and supporting affidavit, but the advocate did not follow those instructions.
2. Instead the advocate filed a chamber summons under the wrong provisions and procedure.
3. The Applicant has withdrawn instructions from the previous advocate and finds it necessary to amend the notice of motion and supporting affidavit for Court to resolve the real questions in controversy.
4. The amendment has been sought at the earliest stage of the application, since the ruling has not been delivered.
5. The proposed amendment will not prejudice the Respondent, which will have ample opportunity to respond to the amended notice of motion.
6. In the interest of justice the Applicant prays that the amendment be allowed.

DATED at [place] this [day] of [month], 2024.

____________________________
COUNSEL FOR THE APPLICANT

GIVEN under my hand and the seal of this Court this [day] of [month], 2024.

____________________________
MAGISTRATE

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]'''),
 ('Affidavit caption', CAPTION + 'AFFIDAVIT IN SUPPORT OF APPLICATION'),
 ('Affidavit', '''I, XXXX, of c/o MMMM Advocates, [address withheld], do hereby make oath and state as follows:

1. THAT I am an adult Ugandan of sound mind and the Defendant / Applicant herein, and I swear this affidavit in that capacity.

2. THAT I was sued by the Respondent for recovery of a liquidated sum of UGX 18,650,000 in Civil Suit No. [number] of 2023.

3. THAT I instructed my previous advocate to file an application for stay of execution and to set aside the default judgment arising from the civil suit.

4. THAT the advocate instead filed the application before Court under wrong laws and procedure.

5. THAT for those reasons I lost confidence in my previous advocate regarding my application and changed to new advocates.

6. THAT because my application was not filed under the right laws and procedure, it is necessary that I be accorded an opportunity to amend my notice of motion for the purpose of determining the real questions in controversy.

7. THAT the amendment has been sought at the earliest stage of the application because the ruling has not been delivered. Copies of the amended notice of motion and affidavit in support are Attached Hereto and Marked Annexures A and B respectively.

8. THAT the Respondent will not be prejudiced, as it will be afforded ample opportunity to respond to the amended notice of motion and affidavit in support.

9. THAT I swear this affidavit in support of my application to amend the notice of motion and what appears herein is true to the best of my knowledge.'''),
 ('Jurat', '''SWORN by XXXX at [place]
this [day] of [month], 2024.

____________________________
DEPONENT

BEFORE ME:
____________________________
COMMISSIONER FOR OATHS

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]'''),
 ('Evidence caption', CAPTION + 'SUMMARY OF EVIDENCE FOR THE DEFENDANT / APPLICANT'),
 ('Evidence and lists', '''The Applicant shall adduce evidence of the grounds necessitating the proposed amendment of the notice of motion and accompanying affidavit, including the procedural provisions relied upon, and that the proposed amendment will not prejudice the Respondent or occasion injustice.

LIST OF WITNESSES

1. The Applicant.
2. Others with leave of Court.

LIST OF DOCUMENTS

1. Annexures attached to the affidavit.
2. Others with leave of Court.

LIST OF AUTHORITIES

1. The Evidence Act.
2. The Civil Procedure Act and Rules.
3. Others with leave of Court.

DATED at [place] this [day] of [month], 2024.

____________________________
COUNSEL FOR THE APPLICANT

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]''')]
