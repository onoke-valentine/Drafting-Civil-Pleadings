"""Evidence summary and lists for a vehicle sale dispute."""

SECTIONS = [
 ('Caption', 'THE REPUBLIC OF UGANDA\nIN {{court}}\n(CIVIL DIVISION)\nCIVIL SUIT NO. {{case number}}\n\n{{plaintiff}} ................ PLAINTIFF\nVERSUS\n{{defendant}} ................ DEFENDANT\n\nSUMMARY OF EVIDENCE', 'Match the caption, parties and case number to the plaint.'),
 ('Summary', 'The Plaintiff shall at trial lead evidence to show {{evidence summary}}.', 'Identify the material facts that witnesses and documents can support; distinguish allegations from findings.'),
 ('Documents', 'LIST OF DOCUMENTS\n\n{{documents}}', 'List the actual documents and provide accurate descriptions. Verify disclosure and filing requirements.'),
 ('Witnesses', 'LIST OF WITNESSES\n\n{{witnesses}}', 'Identify each available witness and the evidence they can give.'),
 ('Authorities', 'LIST OF AUTHORITIES\n\n{{authorities}}', 'Check the current law, complete citations and directions concerning authorities.'),
 ('Close', 'DATED at {{place and date}}.\n\n____________________________\nCOUNSEL FOR THE PLAINTIFF\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Complete the date and filing particulars; do not create a signature.')]

EXAMPLE = [
 ('Caption', '''THE REPUBLIC OF UGANDA
IN THE HIGH COURT OF UGANDA AT [COURT STATION]
(CIVIL DIVISION)
CIVIL SUIT NO. [NUMBER] OF [YEAR]

XXXX ................................ PLAINTIFF
VERSUS
YYYY ................................ DEFENDANT

SUMMARY OF EVIDENCE'''),
 ('Summary', '''The Plaintiff shall at trial lead evidence to show that the Defendant's acts and omissions constitute fraud in respect of the sale of the truck and trailer and that the Defendant is in breach of the sale agreement. The Plaintiff is entitled to the remedies sought.'''),
 ('Documents', '''LIST OF DOCUMENTS

1. Sale agreement.
2. Revenue authority search reports.
3. Disputed vehicle logbooks.
4. Other documents with leave of court.'''),
 ('Witnesses', '''LIST OF WITNESSES

1. The Plaintiff.
2. Other witnesses with leave of court.'''),
 ('Authorities', '''LIST OF AUTHORITIES

1. The Contracts Act, 2010.
2. The Civil Procedure Act.
3. The Evidence Act.
4. [Applicable sale of goods and supply of services legislation].
5. The Civil Procedure Rules, as amended.
6. Case law.
7. Other authorities with leave of court.'''),
 ('Close', '''DATED at [place] this [day] of [month], [year].

____________________________
COUNSEL FOR THE PLAINTIFF

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]''')]
