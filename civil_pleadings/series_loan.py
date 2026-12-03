"""Summary endorsed plaint, affidavit and evidence for loans in a series."""
from .pledged_vehicle_loan import CAPTION_TEMPLATE, CLOSE

SECTIONS = [
 ('Caption', CAPTION_TEMPLATE + 'SUMMARY ENDORSED PLAINT\n(Under {{procedural basis}})', 'Verify current law and entitlement to summary procedure.'),
 ('Parties and claim', '1. The Plaintiff is {{plaintiff details}}. Its address for service is {{service address}}.\n\n2. The Defendant is {{defendant details}}. {{service undertaking}}.\n\n3. The Plaintiff claims {{liquidated claim}}.', 'Identify parties, service and the liquidated debt.'),
 ('Transactions and default', '4. The facts constituting the cause of action are:\n\n(a) {{transactions and repayment terms}}. {{contracts annexure}}.\n(b) {{demands and response}}.\n(c) {{unpaid balance}}.\n\n5. {{defence statement}}.\n\n6. {{notice of intention to sue}}.\n\n7. {{jurisdiction}}.', 'Verify each transaction, repayment, due date, allocation, notice and balance against records. Identify actual annexures.'),
 ('Prayer and close', 'WHEREFORE the Plaintiff prays for:\n\n(a) {{principal}}.\n(b) {{interest}}.\n(c) {{costs}}.\n(d) {{other relief}}.\n\nDATED at {{place and date}}.\n\n____________________________\nCOUNSEL FOR THE PLAINTIFF\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Reconcile the balance and verify the period and basis for interest and remedies.'),
 ('Affidavit caption', CAPTION_TEMPLATE + 'AFFIDAVIT IN SUPPORT OF SUMMARY ENDORSED PLAINT', 'Match the court, parties and suit to the plaint.'),
 ('Affidavit', 'I, {{deponent}} of {{deponent address}}, do solemnly swear and state as follows:\n\n1. THAT {{capacity and knowledge}}.\n\n2. THAT {{transactions and repayment terms}}. {{contracts annexure}}.\n\n3. THAT {{demands and response}}.\n\n4. THAT {{unpaid balance}}.\n\n5. THAT {{defence statement and belief}}.\n\n6. THAT I swear this affidavit in support of the summary endorsed plaint.\n\n7. THAT {{truth statement}}.', 'Use the deponent’s knowledge and identify sources of information and belief; verify actual annexures and current procedural requirements.'),
 ('Jurat', 'SWORN / AFFIRMED by {{deponent}}\nat {{jurat place and date}}\n\n____________________________\nDEPONENT\n\nBEFORE ME:\n____________________________\nCOMMISSIONER FOR OATHS\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Complete only upon an actual oath or affirmation before an authorised officer.'),
 ('Evidence caption', CAPTION_TEMPLATE + 'SUMMARY OF EVIDENCE', 'Match the caption to the plaint.'),
 ('Evidence and lists', '{{summary of evidence}}\n\nLIST OF WITNESSES\n\n{{witnesses}}\n\nLIST OF DOCUMENTS\n\n{{documents}}\n\nLIST OF AUTHORITIES\n\n{{authorities}}\n\nDATED at {{place and date}}.\n\n____________________________\nCOUNSEL FOR THE PLAINTIFF\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Identify actual witnesses and documents; verify the authorities and current citations.')]

CAPTION = '''THE REPUBLIC OF UGANDA
IN THE CHIEF MAGISTRATE'S COURT AT [COURT STATION]
CIVIL SUIT NO. [NUMBER] OF 2022

XXXX COMPANY LIMITED ............... PLAINTIFF
VERSUS
YYYY ................................ DEFENDANT

'''
EXAMPLE = [
 ('Caption', CAPTION + 'SUMMARY ENDORSED PLAINT\n(Under Order 36 rules 1 and 2(a) of the Civil Procedure Rules)'),
 ('Parties and claim', '''1. The Plaintiff is a company incorporated in the Republic of Uganda whose address for service is c/o MMMM Advocates, [address withheld].

2. The Defendant is an adult Ugandan of sound mind upon whom the Plaintiff's advocates undertake to cause service of court process.

3. The Plaintiff claims recovery of a liquidated sum of UGX 42,200,000 arising from breach of contract.'''),
 ('Facts', '''4. The facts constituting the cause of action are as follows:

(a) The Defendant borrowed UGX 42,200,000 from the Plaintiff in a series of transactions. The money was to be repaid within thirty days from the date of the contract. Copies of the contracts are attached hereto and marked [annexure mark].

(b) The Plaintiff made several unsuccessful demands for payment, but the Defendant ignored, refused or neglected to comply with the notices or pay the outstanding sums.

(c) At the date of filing the Defendant has, without justifiable reason, failed, omitted or refused to pay UGX 42,200,000, being the sum owing under the contracts.

5. The Defendant has no legally justifiable defence to the Plaintiff's claim.

6. Several notices of intention to sue were communicated to the Defendant, who ignored them.

7. The cause of action arose within the jurisdiction of this Honourable Court.'''),
 ('Prayer and close', '''WHEREFORE the Plaintiff prays for judgment against the Defendant for:

(a) Payment of UGX 42,200,000.
(b) Interest on (a) at 28% from the date of breach until payment in full [interest period to be specified].
(c) Costs of the suit.
(d) Any other relief this Honourable Court deems fit.

''' + CLOSE),
 ('Affidavit caption', CAPTION + 'AFFIDAVIT IN SUPPORT OF SUMMARY ENDORSED PLAINT'),
 ('Affidavit', '''I, ZZZZ, of c/o MMMM Advocates, [address withheld], do solemnly swear and state as follows:

1. THAT I am an adult Ugandan of sound mind and a director of the Plaintiff company in whose capacity I depone this affidavit.

2. THAT the Defendant borrowed UGX 42,200,000 from the Plaintiff in a series of transactions, repayable within thirty days from the date of the contract. Copies of the contracts are attached hereto and marked [annexure mark].

3. THAT the Plaintiff made several unsuccessful demands for payment, but the Defendant ignored, refused or neglected to comply with the notices or pay the outstanding sums.

4. THAT at the date of filing the Defendant has, without justifiable reason, failed, omitted or refused to pay UGX 42,200,000, being the sum owing under the contracts.

5. THAT the Defendant has no defence as to why he has not paid the sum under the contracts.

6. THAT I swear this affidavit in support of the summary endorsed plaint.

7. THAT what is stated above is true and correct to the best of my knowledge and belief.'''),
 ('Jurat', '''SWORN / AFFIRMED by ZZZZ
at [place] this [day] of [month], [year]

____________________________
DEPONENT

BEFORE ME:
____________________________
COMMISSIONER FOR OATHS

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]'''),
 ('Evidence caption', CAPTION + 'SUMMARY OF EVIDENCE'),
 ('Evidence and lists', '''The Plaintiff shall adduce evidence at the trial to prove that the Defendant is indebted to it in the pleaded liquidated sum.

LIST OF WITNESSES

1. ZZZZ.
2. Others with leave of Court.

LIST OF DOCUMENTS

1. Contracts.
2. Others with leave of Court.

LIST OF AUTHORITIES

1. The Constitution of the Republic of Uganda, 1995.
2. The Civil Procedure Act.
3. The Judicature Act.
4. The Evidence Act.
5. The Civil Procedure Rules.
6. Common law principles and doctrines of equity.
7. Any other with leave of Court.

''' + CLOSE)]
