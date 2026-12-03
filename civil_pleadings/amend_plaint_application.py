"""Chamber summons and affidavit for leave to amend an academic dispute plaint."""

CAPTION_TEMPLATE = '''THE REPUBLIC OF UGANDA
IN {{court}}
MISCELLANEOUS APPLICATION NO. {{application number}}
(Arising from {{underlying suit}})

{{applicant}} ............................ APPLICANT
VERSUS
{{respondents}} .......................... RESPONDENTS

'''
SECTIONS = [
 ('Summons caption', CAPTION_TEMPLATE + 'CHAMBER SUMMONS\n(Under {{procedural basis}})', 'Verify the court, parties and current procedural basis for leave to amend.'),
 ('Hearing and orders', 'LET ALL PARTIES to this suit attend {{judicial officer}} in chambers on {{hearing date and time}} or soon thereafter as counsel for the Applicant can be heard for orders that:\n\n(i) {{leave to amend sought}}.\n(ii) {{costs}}.\n\nThis application is supported by {{supporting affidavit}}, which shall be read and relied upon at the hearing.', 'Identify the pleading, amendments and relief. Verify notice, timing, service and court directions.'),
 ('Grounds and issue', 'The grounds briefly are:\n\n1. {{underlying claim}}.\n2. {{omitted material facts and importance}}.\n3. {{reason for omission and amendment}}.\n\nThis summons was taken out by {{filing counsel}}.\n\nGIVEN under my hand and seal of this Honourable Court this {{issue date}}.\n\n____________________________\n{{court officer}}\n\nEXTRACTED BY:\n{{filing details}}', 'State the material grounds without treating leave as already granted. Verify genuine documents and the proposed amendments.'),
 ('Affidavit caption', CAPTION_TEMPLATE + 'AFFIDAVIT IN SUPPORT OF CHAMBER SUMMONS', 'Match the caption to the summons and suit.'),
 ('Affidavit', 'I, {{deponent}} of {{deponent address}}, do solemnly make oath and state as follows:\n\n1. THAT {{underlying claim}}.\n\n2. THAT {{omitted material facts and importance}}.\n\n3. THAT {{reason for omission}}.\n\n4. THAT {{advice on amendment and sources}}.\n\n5. THAT {{prejudice and good faith}}. {{proposed amended plaint annexure}}.\n\n6. THAT {{request}}.\n\n7. THAT {{truth statement}}.', 'Identify facts within the deponent’s knowledge, the source of advice and belief, prejudice, and the actual proposed amended plaint and annexure mark.'),
 ('Jurat', 'SWORN / AFFIRMED by {{deponent}}\nat {{jurat place and date}}\n\n____________________________\nDEPONENT\n\nBEFORE ME:\n____________________________\nCOMMISSIONER FOR OATHS\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Complete only upon actual oath or affirmation before an authorised officer.'),
 ('Evidence caption', CAPTION_TEMPLATE + 'SUMMARY OF EVIDENCE', 'Match the summons caption.'),
 ('Evidence and lists', '{{summary of evidence}}\n\nLIST OF WITNESSES\n\n{{witnesses}}\n\nLIST OF DOCUMENTS\n\n{{documents}}\n\nLIST OF AUTHORITIES\n\n{{authorities}}\n\nDATED at {{place and date}}.\n\n____________________________\nCOUNSEL FOR THE APPLICANT\n\nDRAWN AND FILED BY:\n{{filing details}}', 'List the actual pleading, proposed amendments, witnesses and verified current authorities.')]

CAPTION = '''THE REPUBLIC OF UGANDA
IN THE HIGH COURT OF UGANDA AT [COURT STATION]
(CIVIL DIVISION)
MISCELLANEOUS APPLICATION NO. [NUMBER] OF 2022
(Arising from Civil Suit No. [NUMBER] of 2021)

XXXX ..................................... APPLICANT
VERSUS
1. YYYY BUSINESS SCHOOL
2. ZZZZ UNIVERSITY ....................... RESPONDENTS

'''
EXAMPLE = [
 ('Summons caption', CAPTION + 'CHAMBER SUMMONS\n(Under Article 126(2)(e) of the Constitution and Order 6 rules 19 and 30 of the Civil Procedure Rules)'),
 ('Hearing and orders', '''LET ALL PARTIES TO THIS SUIT attend the Honourable Judge in chambers on the [day] of [month], 2022 at [time] or soon thereafter as counsel for the Applicant can be heard on an application for orders that:

(i) Leave of Court be granted to the Applicant / Plaintiff to amend her plaint in Civil Suit No. [number] of 2021.
(ii) Provision be made for costs.

This application is supported by the affidavit of XXXX, the Applicant, which shall be read and relied upon at the hearing; briefly the grounds are:'''),
 ('Grounds and issue', '''1. The Applicant filed the civil suit against the Respondents jointly and severally for negligence, praying for compensation and damages.

2. The Applicant prayed for general damages against the Respondents jointly and severally, but some facts clearly specifying particulars relevant to the assessment of general damages were not included in the plaint.

3. The omission was a mistake on the Applicant's part while she was gathering documentary evidence, attending school with the 1st Respondent and following up her suspended salary arrears. In the interest of justice she seeks leave to amend the plaint.

This summons was taken out by MMMM Advocates, [address withheld].

GIVEN under my hand and the seal of this Honourable Court this [day] of [month], 2022.

____________________________
JUDGE / REGISTRAR

EXTRACTED BY:
MMMM Advocates, [address withheld]'''),
 ('Affidavit caption', CAPTION + 'AFFIDAVIT IN SUPPORT OF CHAMBER SUMMONS'),
 ('Affidavit', '''I, XXXX, of c/o MMMM Advocates, [address withheld], do solemnly make oath and state as follows:

1. THAT through my lawyers, MMMM Advocates, I filed Civil Suit No. [number] of 2021 against the Respondent institutions jointly and severally for negligence, breach of statutory duty, damages for breach of the right to a fair hearing, lost income, misrepresentation, an order for provision of my academic transcript, punitive damages and costs.

2. THAT I prayed for general damages against the Respondents jointly and severally, but some facts specifying particulars relevant to the assessment of general damages were not included in the plaint.

3. THAT the omission was a mistake on my part. At the time I was engaged in gathering documentary evidence, attending school with the 1st Respondent and following up my suspended salary arrears, and I forgot some important facts.

4. THAT I am advised by my lawyers, MMMM Advocates, and believe their advice to be true, that it is important to explain in detail the facts relating to general damages to enable the Respondents and this Honourable Court to understand my cause of action.

5. THAT I am further advised by my lawyers, which advice I believe to be true, that this Honourable Court has power to grant leave to amend, that omitted material facts and prayers should be included to enable the Court to reach a rightful decision, and that the application is proper before this Court.

6. THAT I am advised by my lawyers, which advice I believe to be true, that the application will not prejudice the Respondents because justice demands transparency and proper justification of the claims in the main suit.

7. THAT the proposed amended plaint is brought in good faith and for sufficient reason to enable the ends of justice to be met. A copy of the proposed amended plaint is attached hereto and marked Annexure A.

8. THAT in the interest of justice I pray that this Honourable Court grants me leave to amend my plaint.

9. THAT what I have stated is true and correct to the best of my knowledge and belief, save for the advice whose source is disclosed above.'''),
 ('Jurat', '''SWORN by XXXX at [place]
this [day] of [month], 2022.

____________________________
DEPONENT

BEFORE ME:
____________________________
COMMISSIONER FOR OATHS

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]'''),
 ('Evidence caption', CAPTION + 'SUMMARY OF EVIDENCE'),
 ('Evidence and lists', '''The Applicant / Plaintiff shall adduce evidence to show that she has sound reasons to be granted leave to amend the plaint.

LIST OF WITNESSES

1. The Applicant / Plaintiff.

LIST OF DOCUMENTS

1. Proposed amended plaint.
2. Plaint.
3. Others with leave of Court.

LIST OF AUTHORITIES

1. The Constitution of the Republic of Uganda, 1995.
2. The Civil Procedure Act.
3. The Civil Procedure Rules.
4. Others with leave of Court.

DATED at [place] this [day] of [month], 2022.

____________________________
COUNSEL FOR THE APPLICANT

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]''')]
