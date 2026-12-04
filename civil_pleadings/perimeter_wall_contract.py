"""Construction debt plaint and accompanying evidence summary."""

SECTIONS = [
 ('Caption', 'THE REPUBLIC OF UGANDA\nIN {{court}}\nCIVIL SUIT NO. {{case number}}\n\n{{plaintiff}} .................... PLAINTIFF\nVERSUS\n{{defendants}} .................... DEFENDANTS\n\nPLAINT', 'Identify the court and parties.'),
 ('Parties and claim', '1. {{plaintiff details and address}}.\n\n2. {{first defendant and service}}.\n\n3. {{second defendant and service}}.\n\n4. {{claim}}.', 'Identify each party, service and relief.'),
 ('Facts', '5. The facts constituting the cause of action are:\n\n(a) {{agreement and original design}}. {{original bill annexure}}.\n\n(b) {{deposit}}.\n\n(c) {{design change}}.\n\n(d) {{revised costs}}. {{revised bill annexure}}.\n\n(e) {{completion}}. {{photograph annexures}}.\n\n(f) {{invoice and balance}}. {{invoice annexure}}.\n\n(g) {{discounts and demand}}. {{demand annexure}}.', 'Plead original agreement, changes, authority, work, payments, invoices and supporting records.'),
 ('Notice and relief', '6. {{loss}}.\n\n7. {{notice}}.\n\n8. {{jurisdiction}}.\n\nWHEREFORE the Plaintiff prays for:\n\n(a) {{declaration}}.\n(b) {{balance}}.\n(c) {{damages and interest}}.\n(d) {{costs and other relief}}.\n\nDATED at {{place and date}}.\n\n____________________________\nCOUNSEL FOR THE PLAINTIFF\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Reconcile costs, VAT, credits, variations and invoice; verify contract, remedies and current law.'),
 ('Summary of evidence', 'SUMMARY OF EVIDENCE\n\n{{summary of evidence}}\n\nLIST OF WITNESSES\n{{witnesses}}\n\nLIST OF DOCUMENTS\n{{documents}}\n\nLIST OF AUTHORITIES\n{{authorities}}\n\nDATED at {{place and date}}.\n\n____________________________\nCOUNSEL FOR THE PLAINTIFF', 'Identify evidence, witnesses and relevant authorities.')]

EXAMPLE = [
 ('Caption', '''THE REPUBLIC OF UGANDA
IN THE HIGH COURT OF UGANDA AT [COURT STATION]
(CIVIL DIVISION)
CIVIL SUIT NO. [NUMBER] OF 2022

XXXX CONSTRUCTION LIMITED ................ PLAINTIFF
VERSUS
1. YYYY
2. ZZZZ .................................. DEFENDANTS

PLAINT'''),
 ('Parties and claim', '''1. The Plaintiff is a limited liability company incorporated under the laws of Uganda. Its address for service is c/o MMMM Advocates, [address withheld].

2. The 1st Defendant is an adult of sound mind. The Plaintiff's advocates undertake to effect service on him.

3. The 2nd Defendant is an adult of sound mind. The Plaintiff's advocates undertake to effect service on her.

4. The Plaintiff claims a declaration of breach of contract, UGX 128,600,620 inclusive of VAT for preliminary works, excavation and construction of a perimeter wall, general and punitive damages, interest and costs.'''),
 ('Facts', '''5. The facts constituting the cause of action are as follows:

(a) In February 2020 the Defendants contracted the Plaintiff to undertake preliminary works, excavation and construction of a straight perimeter wall at their residence. The straight wall was to have an ordinary brick foundation. The Plaintiff presented bills of quantities amounting to UGX 72,238,710. A copy of the original bills of quantities is Attached Hereto and Marked Annexure A.

(b) On 18 February 2020 the Defendants paid the Plaintiff a deposit of UGX 35,000,000.

(c) While the Plaintiff's contact and board chairperson was out of the country from about 15 February to 13 March 2020, the Defendants changed the design without her knowledge or consultation from a straight wall to a zigzag wall with a broader stone-pitching base. The changed design required more materials and labour.

(d) The overall cost of excavation and construction increased from UGX 72,238,710 to UGX 163,129,886 inclusive of VAT. The Plaintiff presented revised bills of quantities based on the changed design and foundation. A copy is Attached Hereto and Marked Annexure B.

(e) The Plaintiff completed the required works in May 2020. Photographs of the completed wall are Attached Hereto and Marked Annexures C, D, E, F and G respectively.

(f) The Plaintiff claims an outstanding balance of UGX 128,600,620 inclusive of VAT after crediting the deposit. On 30 September 2020 the Plaintiff presented an invoice for UGX 112,940,919.33. The invoice included VAT, proposed donations for site clearance and earthworks, and a proposed 50% donation of preliminaries. The Defendants rejected the invoice and proposed donations. A copy of the invoice is Attached Hereto and Marked Annexure H. The invoices, revised costs, deposit and balance are [to be reconciled].

(g) The Plaintiff made several discount offers to encourage payment, but the Defendants rejected them. Repeated demands have been unsuccessful. A copy of the delivery note dated 17 February 2021 is Attached Hereto and Marked Annexure I.'''),
 ('Notice and relief', '''6. As a result of the Defendants' default the Plaintiff has suffered substantial loss of income and damage.

7. Notice of intention to sue was communicated to the Defendants but ignored.

8. The cause of action arose within the jurisdiction of this Honourable Court.

WHEREFORE the Plaintiff prays for:

(a) A declaration that the Defendants are in breach of contract.
(b) Payment of UGX 128,600,620 inclusive of VAT for the construction works, subject to reconciliation.
(c) General damages and interest from judgment until payment in full.
(d) Costs of the suit and any further or alternative relief this Honourable Court deems fit.

DATED at [place] this [day] of [month], 2022.

____________________________
COUNSEL FOR THE PLAINTIFF

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]'''),
 ('Summary of evidence', '''THE REPUBLIC OF UGANDA
IN THE HIGH COURT OF UGANDA AT [COURT STATION]
(CIVIL DIVISION)
CIVIL SUIT NO. [NUMBER] OF 2022

XXXX CONSTRUCTION LIMITED ................ PLAINTIFF
VERSUS
1. YYYY
2. ZZZZ .................................. DEFENDANTS

SUMMARY OF EVIDENCE

The Plaintiff shall adduce evidence that the Defendants breached the contract and owe UGX 128,600,620 inclusive of VAT for construction of the wall, and have failed to pay despite demands.

LIST OF WITNESSES
1. The Plaintiff's director.
2. The Plaintiff's staff.
3. Others with leave of Court.

LIST OF DOCUMENTS
1. Bills of quantities.
2. Invoices.
3. Photographs of the completed works.
4. Demand note.
5. Others with leave of Court.

LIST OF AUTHORITIES
1. The Civil Procedure Act and Civil Procedure Rules.
2. The Evidence Act.
3. The Contracts Act.
4. Case law.

DATED at [place] this [day] of [month], 2022.

____________________________
COUNSEL FOR THE PLAINTIFF''')]
