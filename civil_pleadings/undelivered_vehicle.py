"""Plaint and evidence summary concerning an undelivered vehicle."""

SECTIONS = [
 ('Caption', 'THE REPUBLIC OF UGANDA\nIN {{court}}\nCIVIL SUIT NO. {{case number}}\n\n{{plaintiff}} ................ PLAINTIFF\nVERSUS\n{{defendant}} ................ DEFENDANT\n\nPLAINT', 'Match the caption to the proper court and parties.'),
 ('Parties and claim', '1. The Plaintiff is {{plaintiff details}}. The address for service is {{service address}}.\n\n2. The Defendant is {{defendant details}}. {{defendant service}}.\n\n3. The Plaintiff claims {{claim and alternatives}}.', 'Verify capacity, service, relief and the factual and legal basis of any alternative claim.'),
 ('Sale and nondelivery', '4. The facts constituting the cause of action are:\n\n(a) {{sale date, vehicle and price}}.\n(b) {{payment}}.\n(c) {{delivery and transfer terms}}. {{sale agreement annexure}}.\n(d) {{intended use}}.\n(e) {{demands and response}}.', 'Verify the sale agreement, vehicle identity, payment, delivery date, transfer obligation, demands and actual annexures.'),
 ('Loss, notice and jurisdiction', '5. {{market value and adequacy of refund}}.\n\n6. {{loss and inconvenience}}.\n\n7. {{notice and service}}. {{notice annexure}}.\n\n8. {{jurisdiction}}.', 'Plead the basis for market value, loss, notice and territorial and monetary jurisdiction; keep uncertain calculations unresolved.'),
 ('Prayer and close', 'WHEREFORE the Plaintiff prays for judgment against the Defendant for:\n\n(a) {{recovery or specific performance}}.\n(b) {{alternative relief}}.\n(c) {{general damages}}.\n(d) {{interest on alternative relief}}.\n(e) {{interest on damages}}.\n(f) {{costs and other relief}}.\n\nDATED at {{place and date}}.\n\n____________________________\nCOUNSEL FOR THE PLAINTIFF\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Check consistency between claim and prayer, the evidence for each alternative and current law on interest and remedies.'),
 ('Evidence caption', 'THE REPUBLIC OF UGANDA\nIN {{court}}\nCIVIL SUIT NO. {{case number}}\n\n{{plaintiff}} ................ PLAINTIFF\nVERSUS\n{{defendant}} ................ DEFENDANT\n\nSUMMARY OF EVIDENCE', 'Use the same caption and parties as the plaint.'),
 ('Summary', '{{evidence summary}}', 'Set out proposed evidence without presenting allegations as court findings.'),
 ('Witnesses', 'LIST OF WITNESSES\n\n{{witnesses}}', 'Identify the actual witnesses and facts they can address.'),
 ('Documents', 'LIST OF DOCUMENTS\n\n{{documents}}', 'List actual records and verify the court’s disclosure requirements.'),
 ('Authorities and close', 'LIST OF AUTHORITIES\n\n{{authorities}}\n\nDATED at {{place and date}}.\n\n____________________________\nCOUNSEL FOR THE PLAINTIFF\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Verify relevance and current citations, date and filing particulars.')]

CAPTION = '''THE REPUBLIC OF UGANDA
IN THE CHIEF MAGISTRATE'S COURT AT [COURT STATION]
CIVIL SUIT NO. [NUMBER] OF 2022

XXXX ................................ PLAINTIFF
VERSUS
YYYY ................................ DEFENDANT

'''
CLOSE = '''DATED at [place] this [day] of [month], 2022.

____________________________
COUNSEL FOR THE PLAINTIFF

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]'''

EXAMPLE = [
 ('Caption', CAPTION + 'PLAINT'),
 ('Parties and claim', '''1. The Plaintiff is an adult Ugandan of sound mind whose address for service for purposes of this suit is c/o MMMM Advocates, [address withheld].

2. The Defendant is an adult Ugandan presumed to be of sound mind. The Plaintiff's advocates undertake to effect service of court process upon him.

3. The Plaintiff's cause of action against the Defendant is for specific performance, general damages for breach of contract, interest and costs; in the alternative, refund of money had and received and interest.'''),
 ('Facts', '''4. The facts constituting the Plaintiff's cause of action against the Defendant arose as follows:

(a) On 24 December 2021 the Defendant sold to the Plaintiff a white 2010-model Toyota Mark X motor vehicle, registration [registration withheld], valued at UGX 25,000,000.

(b) The Plaintiff paid the Defendant cash upon signing the agreement.

(c) The Defendant was to deliver the vehicle to the Plaintiff on 30 March 2022 and thereafter effect its transfer to the Plaintiff. A copy of the sale agreement is attached hereto and marked Annexure A.

(d) The Plaintiff was to use the vehicle for his transport business.

(e) The Plaintiff has on several occasions demanded that the Defendant hand over the vehicle or refund UGX 25,000,000, being its purchase price, but the Defendant has failed, refused or neglected to do so.

5. The current market value of the vehicle is higher than the contract price of UGX 25,000,000. Compensation limited to the contract price would not enable the Plaintiff to obtain the same vehicle on the market.

6. As a result of the Defendant's breach of contract, the Plaintiff has suffered considerable loss of earnings, business inconvenience, anxiety and disturbance, for which he claims general damages.

7. Notice of intention to sue was communicated to, served upon and acknowledged by the Defendant. A copy of the demand notice and notice of intention to sue is attached hereto and marked Annexure B.

8. The cause of action arose within the jurisdiction of this Honourable Court.'''),
 ('Prayer and close', '''WHEREFORE the Plaintiff prays for judgment against the Defendant for:

(a) Recovery of the white 2010-model Toyota Mark X motor vehicle, registration [registration withheld].
(b) Without prejudice to (a), if the Court is not inclined to order recovery, compensation in the amount of the current market value of the vehicle.
(c) General damages for breach of contract, loss of earnings, business inconvenience, anxiety and disturbance.
(d) Interest on (b) at commercial rate from the date the cause of action accrued until payment in full.
(e) Interest on (c) at court rate from the date of judgment until payment in full.
(f) Costs of the suit.

''' + CLOSE),
 ('Evidence caption', CAPTION + 'SUMMARY OF EVIDENCE'),
 ('Evidence and lists', '''Evidence shall be adduced to show that the Defendant is liable to deliver the vehicle to the Plaintiff or, in the alternative, pay its actual market value, general damages, interest and costs.

LIST OF WITNESSES

1. The Plaintiff.
2. Others with leave of Court.

LIST OF DOCUMENTS

1. Sale agreement.
2. Others with leave of Court.

LIST OF AUTHORITIES

1. The Civil Procedure Act.
2. The Contracts Act, 2010.
3. The Civil Procedure Rules.
4. The Evidence Act.
5. Case law.
6. Others with leave of Court.

''' + CLOSE)]
