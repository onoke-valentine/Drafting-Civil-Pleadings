"""Ex parte chamber summons and supporting affidavit for attachment of movable property before judgment."""

CAPTION_TEMPLATE = '''THE REPUBLIC OF UGANDA
IN {{court}}
MISC. APPLICATION NO. {{application number}}
(ARISING FROM {{underlying suit}})

{{applicant}} ................................. APPLICANT
VERSUS
{{respondent}} ................................. RESPONDENT

'''
SECTIONS = [
 ('Summons caption', CAPTION_TEMPLATE + 'CHAMBER SUMMONS (EX PARTE)\n(Under {{procedural basis}})', 'Check the court and station, the underlying suit, the movable property sought to be attached and that the order is sought before judgment.'),
 ('Orders sought', 'LET THE PARTIES concerned attend the learned Magistrate\'s court on the {{hearing day}} of {{hearing month}}, {{year}} at {{hearing time}} o\'clock as counsel for the Applicant will move this Honourable Court on an application for orders that:\n\n1. {{attachment order}}.\n2. {{costs order}}.', 'Describe the specific movable property to be attached (description and registration particulars); include a costs order; keep the application within the pre-judgment attachment scope.'),
 ('Support and return', 'Take notice that this Application is supported by the Affidavit of {{deponent}}, which shall be relied on at the hearing.\nThis chamber summons is taken out by {{applicant counsel}} this {{day}} day of {{month}}, {{year}}.\n\nGiven under my hand and seal of Court this {{seal day}} day of {{month}}, {{year}}.\n\n____________________________\nMAGISTRATE\n\nDrawn and filed by:\n{{filing details}}', 'Confirm the supporting affidavit is sworn and filed with the summons; verify the seal and signature lines and the firm taking out the summons.'),
 ('Summary of evidence', CAPTION_TEMPLATE + 'SUMMARY OF EVIDENCE\n\nThe applicant shall adduce evidence to prove that the respondent is indebted to the applicant and has refused to pay the sums due, and that the movable property identified in the affidavit is liable to attachment before judgment.\n\nLIST OF WITNESSES\n1. The Applicant.\n2. Any other witnesses with leave of Court.\n\nLIST OF DOCUMENTS\n1. The documents cited.\n2. Any other documents with leave of Court.\n\nLIST OF AUTHORITIES\n1. The Civil Procedure Act.\n2. The Civil Procedure Rules.\n3. The Contracts Act.\n4. The Sale of Goods and Supply of Services Act.\n5. The Evidence Act.\n6. Relevant case law.\n7. Any other authorities with leave of Court.\n\nDATED at {{place}} this {{day}} day of {{month}}, {{year}}.\n\n____________________________\nCOUNSEL FOR THE APPLICANT\n\nDrawn and filed by:\n{{filing details}}', 'Match the summary to the affidavit; keep the witness, document and authority lists accurate.'),
 ('Affidavit caption', CAPTION_TEMPLATE + 'AFFIDAVIT IN SUPPORT', 'Match the summons caption exactly.'),
 ('Affidavit', 'I, {{deponent}} of {{deponent address}}, do swear as follows:\n\n1. That I am an adult Ugandan of sound mind and the {{deponent capacity}} of the Applicant, and I swear this affidavit in that capacity.\n\n2. That I {{transaction description}}. A copy of the {{transaction document}} is attached as Annexure \"A\".\n\n3. That the Respondent so far paid {{amount paid}}, leaving a balance of {{balance due}}, payable by {{due date}}.\n\n4. That the Respondent has refused to pay the balance as agreed.\n\n5. That I tried several times to demand for the balance but whenever the Respondent is demanded, he totally brags, changes location and has since disappeared with the money, and the identified movable property is spotted displayed for sale, thus the need to have the property urgently attached or the Respondent deposit security for litigation as it is the only known property of the Respondent.\n\n6. That what I have stated above is true to the best of my knowledge and belief.', 'Anchor every date and figure to the annexed transaction document; describe the evasive conduct with particulars; show the asset is at risk of dissipation and is the only known property.'),
 ('Jurat', 'Sworn by the said {{deponent}} at {{jurat place}} this {{jurat day}} day of {{month}}, {{year}}.\n\n____________________________\nDEPONENT\n\nBEFORE ME:\n____________________________\nCOMMISSIONER FOR OATHS\n\nDrawn and filed by:\n{{filing details}}', 'Complete only upon an actual oath or affirmation before an authorised officer.'),
 ('Annexures', 'A. The {{transaction document}} (or other instrument creating the debt), certified as a true copy.\nB. Any security for litigation deposited pursuant to liberty given by the court.\nC. Any search, registration or identification particulars of the movable property sought to be attached.\n\nEach annexure must be marked, certified as a true copy where required, and referred to in the affidavit by letter.', 'Mark annexures consecutively; certify true copies; cross-reference every material fact in the affidavit to a lettered annexure.')]

CAPTION = '''THE REPUBLIC OF UGANDA
IN THE CHIEF MAGISTRATE'S COURT OF [COURT STATION]
MISC. APPLICATION NO. [NUMBER] OF 2026
(ARISING FROM CIVIL SUIT NO. [NUMBER] OF 2026)

AAAA LIMITED ................................... APPLICANT
VERSUS
BBBB ........................................... RESPONDENT

'''
EXAMPLE = [
 ('Summons caption', CAPTION + 'CHAMBER SUMMONS (EX PARTE)\n(Under Order 40 rules 5, 6 and 12 of the Civil Procedure Rules and Section 98 of the Civil Procedure Act)'),
 ('Orders sought', '''LET THE PARTIES concerned attend the learned Magistrate's court on the [day] of [month], 2026 at [time] O'clock as counsel for the Applicant will move this Honourable Court on an Application for orders that:-

1. A Warrant of Attachment of the Respondent's movable property (being a motor vehicle, [description and registration number]) be issued before judgment pending the determination of the main suit.
2. The Costs of this Application be provided for by the Respondent.'''),
 ('Support and return', '''Take notice that this Application is supported by the Affidavit of the Director of the Applicant, which shall be relied on at the Hearing.
This chamber summons is taken out by [FIRM] Advocates this [day] day of [month], 2026.

Given under my hand and seal of Court this [day] of [month], 2026.

____________________________
MAGISTRATE

Drawn and filed by:
[FIRM] Advocates, [address withheld]'''),
 ('Summary of evidence', CAPTION + '''SUMMARY OF EVIDENCE

The applicant shall adduce evidence to prove that the respondent is indebted and has refused to pay the said sums.

LIST OF WITNESSES
1. Applicant
2. Any other witnesses with leave of Court

LIST OF DOCUMENTS
1. The documents cited
2. Any other documents with leave of Court

LIST OF AUTHORITIES
1. Civil Procedure Act
2. Civil Procedure Rules
3. Contracts Act
4. Sale of Goods & Supply of Services Act
5. Evidence Act
6. Relevant case Law
7. Any other Authorities with leave of Court

DATED at Kampala this [day] day of [month], 2026

_________________________________
COUNSEL FOR THE APPLICANT

Drawn and filed by:
[FIRM] Advocates'''),
 ('Affidavit caption', CAPTION + 'AFFIDAVIT IN SUPPORT'),
 ('Affidavit', '''I, [DEPONENT] C/o [FIRM] Advocates, do swear as follows:

1. That I am a director of the Applicant herein and I swear this affidavit in that capacity.

2. That I sold a motor vehicle, [description and registration number], at shs [amount]/= out of which the respondent so far paid shs [amount paid]/= thereby leaving a balance of shs [balance due]/= to be paid by [due date]. A copy of the sale agreement is attached as Annexure "A".

3. That the respondent has refused to pay the balance as agreed.

4. That I tried several times to demand for the balance but whenever the respondent is demanded, he totally brags, changes location and has since disappeared with the money and the car is spotted displayed for sale, thus the need to have the car urgently attached or the respondent deposit security for litigation as it is the only known property of the respondent.

5. That what I have stated above is true to the best of my knowledge and belief.'''),
 ('Jurat', '''Sworn by the said [DEPONENT]
at Kampala this [day] day of [month], 2026

____________________________
DEPONENT

BEFORE ME:
____________________________
COMMISSIONER FOR OATHS'''),
 ('Annexures', '''A. The sale agreement (or other instrument creating the debt), certified as a true copy.
B. Any security for litigation deposited pursuant to liberty given by the court.
C. Any search, registration or identification particulars of the movable property sought to be attached.''')]
