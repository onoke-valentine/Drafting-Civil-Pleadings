"""Summary plaint, evidence summary and verifying affidavit for a land-sale balance."""

SECTIONS = [
 ('Caption', 'THE REPUBLIC OF UGANDA\nIN {{court}}\nCIVIL SUIT NO. {{case number}}\n\n{{plaintiff}} .................... PLAINTIFF\nVERSUS\n{{defendant}} .................... DEFENDANT\n\nPLAINT UNDER SUMMARY PROCEDURE\n{{procedural basis}}', 'Identify the parties, court and applicable procedure.'),
 ('Parties and claim', '1. {{plaintiff details and address}}.\n\n2. {{defendant details and service}}.\n\n3. {{claim}}.', 'Identify the parties, service and the claimed liquidated sum.'),
 ('Facts', '4. The facts constituting the cause of action are:\n\n(a) {{sellers and agreement}}. {{agreement annexure}}.\n\n(b) {{price payments and balance}}.\n\n(c) {{repayment deadline and demands}}.\n\n5. {{defence allegation}}.\n\n6. {{notice}}.\n\n7. {{jurisdiction}}.', 'Plead the parties to the contract, entitlement to the balance, price, credits, due date and demands.'),
 ('Prayer', 'WHEREFORE the Plaintiff prays for:\n\n(a) {{principal}}.\n(b) {{costs and other relief}}.\n\nDATED at {{place and date}}.\n\n____________________________\n{{signature and filing details}}', 'Check the account, standing, appropriate forum and summary procedure.'),
 ('Summary of evidence', 'SUMMARY OF EVIDENCE\n\n{{summary of evidence}}\n\nLIST OF WITNESSES\n{{witnesses}}\n\nLIST OF DOCUMENTS\n{{documents}}\n\nLIST OF AUTHORITIES\n{{authorities}}\n\nDATED at {{place and date}}.\n\n____________________________\n{{signature and filing details}}', 'List documents, witnesses and authorities.'),
 ('Affidavit', 'AFFIDAVIT VERIFYING PLAINT\n\nI, {{deponent details}}, swear and state:\n\n1. {{capacity and knowledge}}.\n\n2. {{debt and particulars}}.\n\n3. {{belief as to defence}}.\n\n4. {{verification and truth}}.\n\nSWORN at {{jurat place and date}}.\n\n____________________________\nDEPONENT\n\nBEFORE ME:\n\n____________________________\nCOMMISSIONER FOR OATHS', 'Use the deponent’s own knowledge and beliefs and the applicable form; do not pre-sign a jurat.')]

EXAMPLE = [
 ('Caption', '''THE REPUBLIC OF UGANDA
IN THE HIGH COURT OF UGANDA AT [COURT STATION]
(CIVIL DIVISION)
CIVIL SUIT NO. [NUMBER] OF 2022

XXXX .................................... PLAINTIFF
VERSUS
YYYY .................................... DEFENDANT

PLAINT UNDER SUMMARY PROCEDURE
(Under Order 36 of the Civil Procedure Rules)'''),
 ('Parties and claim', '''1. The Plaintiff is an adult Ugandan of sound mind. His address for service is [address withheld].

2. The Defendant is an adult Ugandan of sound mind. The Plaintiff undertakes to effect service of court process upon him.

3. The Plaintiff claims UGX 65,000,000 and costs arising from breach of an agreement.'''),
 ('Facts', '''4. The facts constituting the cause of action are as follows:

(a) On 5 February 2022 the Plaintiff and another seller sold the Defendant a plot of land with a house in Wakiso District for UGX 400,000,000. A copy of the sale agreement and its translation is Attached Hereto and Marked Annexure A.

(b) The agreement provided for the remaining UGX 65,000,000 to be paid to the Plaintiff within one month from 5 February 2022. The amount previously paid is [to be verified against the agreement and payment records].

(c) After the month expired the Plaintiff demanded the balance, but the Defendant did not pay. Despite repeated demands the Defendant has failed to pay it to date.

5. The Plaintiff believes that the Defendant has no defence to this suit.

6. Notice of intention to sue was communicated to the Defendant and ignored.

7. The cause of action arose within the jurisdiction of this Honourable Court.'''),
 ('Prayer', '''WHEREFORE the Plaintiff prays for judgment against the Defendant for:

(a) Payment of UGX 65,000,000.
(b) Costs of the suit.

DATED at [place] this [day] of [month], 2022.

____________________________
PLAINTIFF

DRAWN AND FILED BY:
THE PLAINTIFF'''),
 ('Summary of evidence', '''THE REPUBLIC OF UGANDA
IN THE HIGH COURT OF UGANDA AT [COURT STATION]
(CIVIL DIVISION)
CIVIL SUIT NO. [NUMBER] OF 2022

XXXX .................................... PLAINTIFF
VERSUS
YYYY .................................... DEFENDANT

SUMMARY OF EVIDENCE

The Plaintiff shall adduce evidence that the Defendant is truly and justly indebted to him in the sum of UGX 65,000,000.

LIST OF WITNESSES
1. The Plaintiff.
2. Any other witness with leave of Court.

LIST OF DOCUMENTS
1. Sale agreement.
2. Any other document with leave of Court.

LIST OF AUTHORITIES
1. The Civil Procedure Act and Civil Procedure Rules.
2. The Evidence Act.
3. Case law and common law.
4. Any other authority with leave of Court.

DATED at [place] this [day] of [month], 2022.

____________________________
PLAINTIFF'''),
 ('Affidavit', '''THE REPUBLIC OF UGANDA
IN THE HIGH COURT OF UGANDA AT [COURT STATION]
(CIVIL DIVISION)
CIVIL SUIT NO. [NUMBER] OF 2022

XXXX .................................... PLAINTIFF
VERSUS
YYYY .................................... DEFENDANT

AFFIDAVIT VERIFYING PLAINT

I, XXXX of [address withheld], solemnly swear and state as follows:

1. That I am an adult Ugandan of sound mind and the Plaintiff herein, and swear this affidavit in that capacity.

2. That at the commencement of this action the Defendant was truly and justly indebted to me in the sum of UGX 65,000,000, the particulars of which appear in the plaint and its annexure.

3. That I verily believe that the Defendant has no defence to the claim.

4. That I swear this affidavit to verify the contents of the plaint and that what I state herein is true and correct to the best of my knowledge.

SWORN by the said XXXX at [place] this [day] of [month], 2022.

____________________________
DEPONENT

BEFORE ME:

____________________________
COMMISSIONER FOR OATHS''')]
