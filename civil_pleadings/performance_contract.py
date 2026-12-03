"""Plaint and evidence summary concerning a missed performance."""

CAPTION_TEMPLATE = 'THE REPUBLIC OF UGANDA\nIN {{court}}\nCIVIL SUIT NO. {{case number}}\n\n{{plaintiff}} ................ PLAINTIFF\nVERSUS\n{{defendant}} ................ DEFENDANT\n\n'
SECTIONS = [
 ('Caption', CAPTION_TEMPLATE + 'PLAINT', 'Use the filed court caption, parties and suit number.'),
 ('Parties and claim', '1. The Plaintiff is {{plaintiff details}}. Its address for service is {{service address}}.\n\n2. The Defendant is {{defendant details}}. {{service undertaking}}.\n\n3. The Plaintiff claims {{claim}}.', 'Identify capacity, service and the legal and factual basis of each claim.'),
 ('Engagement and payment', '4. The facts constituting the cause of action are:\n\n(a) {{performer and contact}}.\n(b) {{performance agreement and date}}.\n(c) {{payment and date}}. {{payment receipt annexure}}.\n(d) {{publicity and advertising}}. {{advertising annexure}}.\n(e) {{alleged failure to perform}}.', 'Verify the contract, performance, payment and publicity records; identify actual annexures.'),
 ('Breach and damages', '5. {{performance of plaintiff obligations}}.\n\n6. {{breach allegation}}.\n\nPARTICULARS OF BREACH\n\n{{breach particulars}}\n\n7. {{other material allegations}}.\n\n8. {{loss and special damages}}.\n\nPARTICULARS OF SPECIAL DAMAGES\n\n{{special damages particulars}}\n\n9. {{general loss}}.', 'Plead each material act and itemise supported special damages. Reconcile the figures, avoid duplicates and verify causation and evidence.'),
 ('Notice and jurisdiction', '10. {{notice and response}}.\n\n11. {{jurisdiction}}.', 'Verify notice, territorial and monetary jurisdiction and limitation.'),
 ('Prayer and close', 'WHEREFORE the Plaintiff prays for:\n\n(a) {{declaration}}.\n(b) {{special damages}}.\n(c) {{general damages}}.\n(d) {{interest}}.\n(e) {{punitive damages}}.\n(f) {{costs and other relief}}.\n\nDATED at {{place and date}}.\n\n____________________________\nCOUNSEL FOR THE PLAINTIFF\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Verify entitlement to each remedy, the calculation and interest basis and rate.'),
 ('Evidence caption', CAPTION_TEMPLATE + 'SUMMARY OF EVIDENCE', 'Match the court caption and parties to the plaint.'),
 ('Evidence and lists', '{{summary of evidence}}\n\nLIST OF WITNESSES\n\n{{witnesses}}\n\nLIST OF DOCUMENTS\n\n{{documents}}\n\nLIST OF AUTHORITIES\n\n{{authorities}}\n\nDATED at {{place and date}}.\n\n____________________________\nCOUNSEL FOR THE PLAINTIFF\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Identify available evidence, witnesses and records; verify current citations and court requirements.')]
CAPTION = '''THE REPUBLIC OF UGANDA
IN THE CHIEF MAGISTRATE'S COURT AT [COURT STATION]
CIVIL SUIT NO. [NUMBER] OF 2022

XXXX LIMITED ........................ PLAINTIFF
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
 ('Parties and claim', '''1. The Plaintiff is a limited liability company incorporated under the laws of Uganda whose address for service is c/o MMMM Advocates, [address withheld].

2. The Defendant is an adult Ugandan presumed to be of sound mind. The Plaintiff's advocates undertake to effect service of court process upon him.

3. The Plaintiff's claim arises from breach of contract and seeks a declaration, special and general damages, interest, punitive damages and costs.'''),
 ('Engagement and performance', '''4. The facts constituting the Plaintiff's cause of action are as follows:

(a) The Defendant is an established musician and entertainer. The Plaintiff contacted him through his manager concerning a performance at the Plaintiff's club.

(b) The parties discussed the engagement and agreed on a performance on the night of 11 March 2022.

(c) On 17 February 2022 the Plaintiff paid the Defendant UGX 1,000,000 towards his performance. A copy of the payment receipt is attached hereto and marked Annexure A.

(d) The Plaintiff advertised the performance on radio stations and prepared publicity. Copies of banners and stickers are attached hereto and marked Annexure B.

(e) On 11 March 2022 the Defendant did not appear at the club to perform as agreed, despite receiving full payment.

5. The Plaintiff fulfilled its obligation to pay the Defendant UGX 1,000,000 for the performance.

6. The Defendant breached the contract with the Plaintiff.

PARTICULARS OF BREACH OF CONTRACT

(i) The Defendant agreed to perform at the Plaintiff's club on the night of 11 March 2022.
(ii) The Defendant received UGX 1,000,000 from the Plaintiff on 17 February 2022.
(iii) The Defendant failed or refused to perform at the club.

7. The Defendant acted dishonestly in relation to the agreement.'''),
 ('Loss and jurisdiction', '''8. By reason of the foregoing, the Plaintiff has suffered financial loss and special damages for which it holds the Defendant liable.

PARTICULARS OF SPECIAL DAMAGES

(a) UGX 1,000,000 paid to the Defendant on 17 February 2022.
(b) UGX 3,000,000 for replacement of broken glasses at the club.
(c) UGX 1,000,000 for posters, fliers and banners.
(d) [Amount for graphic design and social media advertising to be verified].
(e) UGX 1,000,000 for moving truck drive advertising.
(f) UGX 500,000 for audio and video advertisements.
(g) UGX 1,000,000 for local radio advertisements.
(h) UGX 1,000,000 for local television advertisements.

9. The Plaintiff has suffered financial loss and damage through the Defendant's breach and claims general damages.

10. Notice of intention to sue was communicated to the Defendant but ignored.

11. The cause of action arose within the jurisdiction of this Honourable Court.'''),
 ('Prayer and close', '''WHEREFORE the Plaintiff prays for judgment against the Defendant for:

(a) A declaration that the Defendant breached the contract with the Plaintiff.
(b) Special damages of UGX 9,500,000.
(c) General damages for breach of contract and inconvenience.
(d) Interest on (b) and (c) at a commercial rate [rate and period to be specified].
(e) Punitive damages.
(f) Costs of the suit.

''' + CLOSE),
 ('Evidence caption', CAPTION + 'SUMMARY OF EVIDENCE'),
 ('Evidence and lists', '''At the hearing the Plaintiff shall adduce oral and documentary evidence to prove that it fulfilled its obligation under the contract, but the Defendant breached it by refusing or failing to perform at the club as agreed.

LIST OF WITNESSES

1. The Plaintiff's manager.
2. Others with leave of Court.

LIST OF DOCUMENTS

1. Payment receipt dated 17 February 2022.
2. Others with leave of Court.

LIST OF AUTHORITIES

1. The Civil Procedure Act.
2. The Civil Procedure Rules.
3. The Contracts Act, 2010.
4. Case law.
5. Others with leave of Court.

''' + CLOSE)]
