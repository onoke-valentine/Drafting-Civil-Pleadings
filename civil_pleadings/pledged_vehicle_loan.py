"""Summary plaint, supporting affidavit and evidence for a secured friendly loan."""

CAPTION_TEMPLATE = 'THE REPUBLIC OF UGANDA\nIN {{court}}\nCIVIL SUIT NO. {{case number}}\n\n{{plaintiff}} ................ PLAINTIFF\nVERSUS\n{{defendant}} ................ DEFENDANT\n\n'
SECTIONS = [
 ('Caption', CAPTION_TEMPLATE + 'SUMMARY PLAINT\n(Under {{procedural basis}})', 'Verify the court, case, parties and current summary procedure.'),
 ('Parties and claim', '1. The Plaintiff is {{plaintiff details}}. The address for service is {{service address}}.\n\n2. The Defendant is {{defendant details}}. {{service undertaking}}.\n\n3. The Plaintiff claims {{claim}}.', 'Identify the parties, service, loan balance, interest and costs.'),
 ('Loan, security and default', '4. The facts constituting the cause of action are:\n\n(a) {{loan agreement, advance and due date}}. {{agreement annexure}}.\n(b) {{security pledge}}.\n(c) {{possession and relationship}}.\n(d) {{default and reminders}}.\n(e) {{disposal of security}}.\n(f) {{demands and response}}.', 'Verify the agreement, loan advance, repayment date, pledge, possession, disposal, payments and genuine annexures.'),
 ('Breach, notice and jurisdiction', '5. {{breach}}.\n\n6. {{defence statement}}.\n\n7. {{notice and response}}.\n\n8. {{jurisdiction}}.', 'Verify notice, jurisdiction, current law and whether summary procedure applies.'),
 ('Prayer and close', 'WHEREFORE the Plaintiff prays for:\n\n(a) {{principal}}.\n(b) {{interest}}.\n(c) {{costs}}.\n(d) {{other relief}}.\n\nDATED at {{place and date}}.\n\n____________________________\nCOUNSEL FOR THE PLAINTIFF\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Reconcile the balance and check the legal and factual basis for interest and each remedy.'),
 ('Affidavit caption', CAPTION_TEMPLATE + 'AFFIDAVIT IN SUPPORT', 'Match the affidavit caption and parties to the plaint.'),
 ('Affidavit introduction', 'I, {{deponent}} of {{deponent address}}, do solemnly swear and state as follows:\n\n1. THAT {{capacity and knowledge}}.', 'Identify the actual deponent and basis of knowledge; do not simulate an oath.'),
 ('Affidavit facts', '2. THAT {{loan agreement, advance and due date}}. {{agreement annexure}}.\n\n3. THAT {{security pledge and possession}}.\n\n4. THAT {{default and reminders}}.\n\n5. THAT {{disposal and knowledge}}.\n\n6. THAT {{settlement attempts and response}}.\n\n7. THAT {{defence statement and belief}}.\n\n8. THAT {{other relevant facts}}.\n\n9. THAT {{truth statement}}.', 'Use the deponent’s personal knowledge and identify the source of information and belief; verify all records and actual annexures.'),
 ('Jurat', 'SWORN / AFFIRMED by {{deponent}}\nat {{jurat place and date}}\n\n____________________________\nDEPONENT\n\nBEFORE ME:\n____________________________\nCOMMISSIONER FOR OATHS\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Complete only upon an actual oath or affirmation before an authorised officer.'),
 ('Evidence caption', CAPTION_TEMPLATE + 'SUMMARY OF EVIDENCE', 'Use the same caption as the plaint.'),
 ('Evidence and lists', '{{summary of evidence}}\n\nLIST OF WITNESSES\n\n{{witnesses}}\n\nLIST OF DOCUMENTS\n\n{{documents}}\n\nLIST OF AUTHORITIES\n\n{{authorities}}\n\nDATED at {{place and date}}.\n\n____________________________\nCOUNSEL FOR THE PLAINTIFF\n\nDRAWN AND FILED BY:\n{{filing details}}', 'List genuine evidence, actual witnesses and documents and verified current authorities.')]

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
 ('Caption', CAPTION + 'SUMMARY PLAINT\n(Under [applicable summary procedure])'),
 ('Parties and claim', '''1. The Plaintiff is an adult Ugandan of sound mind whose address for service is c/o MMMM Advocates, [address withheld].

2. The Defendant is an adult Ugandan presumed to be of sound mind. The Plaintiff's advocates undertake to effect service of court process upon him.

3. The Plaintiff claims recovery of the liquidated sum of UGX 16,000,000 arising from an unpaid friendly loan, interest and costs.'''),
 ('Facts', '''4. The facts constituting the cause of action arose as follows:

(a) The Plaintiff and Defendant had been close friends with a good working relationship for a long time. On 26 July 2020 the Defendant approached the Plaintiff for a friendly loan of UGX 16,000,000, payable by 1 August 2020 on the terms of their written agreement. A copy of the agreement is attached hereto and marked Annexure A.

(b) The Plaintiff agreed and the Defendant pledged his Prado Land Cruiser, registration [registration withheld], as collateral security for repayment by 1 August 2020.

(c) The Defendant retained possession of the vehicle in view of the parties' good working relationship.

(d) The Defendant has failed to repay the money despite repeated reminders.

(e) The Defendant has sold the vehicle pledged as security to unknown persons before settling or refunding the loan.

(f) The Plaintiff has demanded repayment on numerous occasions, but the amount remains unpaid.

5. The Defendant's actions amount to breach of the contractual agreement.

6. The Defendant has no defence to this suit.

7. Notice of intention to sue was communicated to the Defendant, who ignored it.

8. The cause of action arose within the jurisdiction of this Honourable Court.'''),
 ('Prayer and close', '''WHEREFORE the Plaintiff prays for:

(a) Payment of the liquidated sum of UGX 16,000,000.
(b) Interest on (a) at 20% per annum from the date of default until payment in full.
(c) Costs of the suit.
(d) Any other relief this Honourable Court deems fit.

''' + CLOSE),
 ('Affidavit caption', CAPTION + 'AFFIDAVIT IN SUPPORT'),
 ('Affidavit', '''I, XXXX, of c/o MMMM Advocates, [address withheld], do solemnly make oath and state as follows:

1. THAT I am the Plaintiff in this matter and depone this affidavit in that capacity.

2. THAT on or about 26 July 2020 I entered into an agreement with the Defendant, a close friend, and advanced him a friendly loan of UGX 16,000,000. A copy of the agreement is attached hereto and marked Annexure A.

3. THAT the agreement provided for repayment by 1 August 2020. The Defendant pledged his Prado Land Cruiser, registration [registration withheld], as collateral in case of default, while retaining possession of it.

4. THAT the Defendant has defaulted in repayment despite several reminders.

5. THAT without my knowledge and consent the Defendant sold the vehicle to third parties before repaying the money owed to me.

6. THAT I have on numerous occasions sought an amicable settlement and a flexible repayment arrangement, but my efforts and repeated demands have been unsuccessful and the money remains unpaid.

7. THAT the Defendant's actions amount to breach of the agreement and I believe he has no defence to this suit.

8. THAT the Defendant has become evasive and has avoided meeting me.

9. THAT what is stated above is true to the best of my knowledge and belief.'''),
 ('Jurat', '''SWORN / AFFIRMED by XXXX
at [place] this [day] of [month], [year]

____________________________
DEPONENT

BEFORE ME:
____________________________
COMMISSIONER FOR OATHS

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]'''),
 ('Evidence caption', CAPTION + 'SUMMARY OF EVIDENCE'),
 ('Evidence and lists', '''At trial the Plaintiff shall lead evidence to prove the factual contents of the plaint.

LIST OF WITNESSES

1. The Plaintiff's officers.
2. Others with leave of Court.

LIST OF DOCUMENTS

1. All attachments to the plaint.
2. A copy of the agreement.
3. Others with leave of Court.

LIST OF AUTHORITIES

1. The Civil Procedure Rules.
2. The Civil Procedure Act.
3. The Evidence Act.
4. Case law.
5. Any other authority with leave of Court.

''' + CLOSE)]
