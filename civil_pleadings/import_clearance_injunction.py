"""Chamber summons and affidavit concerning import clearance in judicial review."""

CAPTION_TEMPLATE = '''THE REPUBLIC OF UGANDA
IN {{court}}
IN THE MATTER OF {{judicial review matter}}
MISCELLANEOUS APPLICATION NO. {{application number}}
(Arising from {{main cause}})

{{applicant}} ............................ APPLICANT
VERSUS
{{respondents}} .......................... RESPONDENTS

'''
SECTIONS = [
 ('Summons caption', CAPTION_TEMPLATE + 'CHAMBER SUMMONS\n(Under {{procedural basis}})', 'Verify current procedure and the availability of relief against each respondent, including government.'),
 ('Hearing and relief', 'LET ALL parties concerned attend {{judicial officer}} in chambers on {{hearing date and time}} or soon thereafter as counsel for the Applicant shall be heard for orders that:\n\n(a) {{temporary injunction sought}}.\n(b) {{costs}}.\n\nAND TAKE FURTHER NOTICE that this application is supported by {{supporting affidavit}}.', 'Identify the challenged directive, conduct, persons bound and duration; verify the appropriate remedy and service requirements.'),
 ('Issue and filing', 'GIVEN under my hand and seal of this Honourable Court this {{issue date}}.\n\n____________________________\n{{court officer}}\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Use the court’s actual issue and filing procedure.'),
 ('Affidavit caption', CAPTION_TEMPLATE + 'AFFIDAVIT IN SUPPORT OF CHAMBER SUMMONS', 'Match parties, underlying cause and court to the summons.'),
 ('Affidavit', 'I, {{deponent}} of {{deponent address}}, do solemnly swear and state as follows:\n\n1. THAT {{capacity and knowledge}}.\n\n2. THAT {{company and permit}}. {{permit annexure}}.\n\n3. THAT {{respondents and roles}}.\n\n4. THAT {{pending cause and challenged exclusion}}.\n\n5. THAT {{permit expiry and effect}}.\n\n6. THAT {{irreparable harm}}.\n\n7. THAT {{purpose of affidavit}}.\n\n8. THAT {{truth statement}}.', 'State personal knowledge and sources of information and belief; verify permit, scope, expiry, directive, exclusion and actual annexures.'),
 ('Jurat', 'SWORN / AFFIRMED by {{deponent}}\nat {{jurat place and date}}\n\n____________________________\nDEPONENT\n\nBEFORE ME:\n____________________________\nCOMMISSIONER FOR OATHS\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Complete only upon an actual oath or affirmation before an authorised officer.'),
 ('Evidence caption', CAPTION_TEMPLATE + 'SUMMARY OF EVIDENCE', 'Match the summons and affidavit captions.'),
 ('Evidence and lists', '{{summary of evidence}}\n\nLIST OF WITNESSES\n\n{{witnesses}}\n\nLIST OF DOCUMENTS\n\n{{documents}}\n\nLIST OF AUTHORITIES\n\n{{authorities}}\n\nDATED at {{place and date}}.\n\n____________________________\nCOUNSEL FOR THE APPLICANT\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Identify the actual evidence and witnesses, verify document attribution and current authorities.')]

CAPTION = '''THE REPUBLIC OF UGANDA
IN THE HIGH COURT OF UGANDA AT [COURT STATION]
IN THE MATTER OF AN APPLICATION FOR JUDICIAL REVIEW
MISCELLANEOUS APPLICATION NO. [NUMBER] OF 2022
(Arising from Miscellaneous Cause No. [NUMBER] of 2022)

XXXX LIMITED ............................. APPLICANT
VERSUS
1. THE ATTORNEY GENERAL
2. UGANDA REVENUE AUTHORITY .............. RESPONDENTS

'''
EXAMPLE = [
 ('Summons caption', CAPTION + 'CHAMBER SUMMONS\n(Under section 38 of the Judicature Act and Order 41 rules 1 and 9 of the Civil Procedure Rules)'),
 ('Hearing and relief', '''LET ALL the parties concerned attend Court in chambers on the [day] of [month], 2022 at [time] or soon thereafter as counsel for the Applicant shall be heard on an application for orders that:

(a) A temporary injunction issue restraining the Respondents, their agents, servants or officials from implementing the Minister of Trade, Industry and Co-operatives' directive that deliberately, erroneously or wrongfully excludes the Applicant from the list of companies cleared pursuant to the Minister's letter to the 2nd Respondent dated 11 March 2022.

(b) Costs of this application be provided for.

AND TAKE FURTHER NOTICE that this application is supported by the affidavit of ZZZZ, the Applicant company's Managing Director, attached hereto, which shall be read and relied on.'''),
 ('Issue and filing', '''GIVEN under my hand and seal of this Honourable Court this [day] of [month], 2022.

____________________________
DEPUTY REGISTRAR

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]'''),
 ('Affidavit caption', CAPTION + 'AFFIDAVIT IN SUPPORT OF CHAMBER SUMMONS'),
 ('Affidavit', '''I, ZZZZ, of c/o MMMM Advocates, [address withheld], do hereby swear and state as follows:

1. THAT I am an adult Ugandan of sound mind, the Managing Director of the Applicant company, well versed with the facts pertaining to this matter, and I swear this affidavit in that capacity.

2. THAT the Applicant is a limited liability company established under the Companies Act, 2012, licensed to import milled rice from the United Republic of Tanzania without paying VAT of 18% up to 30 June 2022.

3. THAT the 1st Respondent is the legal representative of the Government of Uganda and legal adviser of the Ministry of Trade, Industry and Co-operatives, which is charged with issuing import permits.

4. THAT the 2nd Respondent is the government revenue collection agency responsible for enforcing, assessing, collecting and accounting for taxes imposed in Uganda.

5. THAT the Applicant filed the pending Miscellaneous Cause No. [number] of 2022 before this Honourable Court, but before its determination the Respondents have already excluded the Applicant from the list of companies cleared by the Minister.

6. THAT the pending cause is likely to take long to dispose of and, if this application is not allowed, the permit granted to the Applicant will have lapsed by the time the cause is disposed of, since its expiry date is 30 June 2022; that act will render this application nugatory.

7. THAT the damage to be suffered by the Applicant cannot be atoned for in monetary terms.

8. THAT I depone this affidavit in support of an application for a temporary injunction pending the hearing and disposal of the main suit.

9. THAT all that is contained herein is true and correct to the best of my knowledge.'''),
 ('Jurat', '''SWORN by ZZZZ at [place]
this [day] of [month], 2022.

____________________________
DEPONENT

BEFORE ME:
____________________________
COMMISSIONER FOR OATHS

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]'''),
 ('Evidence caption', CAPTION + 'SUMMARY OF EVIDENCE'),
 ('Evidence and lists', '''The Applicant shall adduce evidence that it is entitled to the remedies sought and that if this application is not granted, it shall suffer irreparable loss or damage and the main cause shall be rendered nugatory.

LIST OF WITNESSES

1. ZZZZ.
2. Others with leave of Court.

LIST OF DOCUMENTS

1. [Documents to be identified].
2. Others with leave of Court.

LIST OF AUTHORITIES

1. The Constitution of the Republic of Uganda, 1995.
2. The Judicature Act.
3. The Civil Procedure Act.
4. The Trade Licensing Act and applicable instruments.
5. The External Trade Act.
6. The Contracts Act, 2010.
7. Applicable East African Community customs instruments.
8. The Judicature (Judicial Review) Rules.
9. Case law and others with leave of Court.

DATED at [place] this [day] of [month], 2022.

____________________________
COUNSEL FOR THE APPLICANT

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]''')]
