"""Summary plaint and verifying affidavit for two short-term loans."""

PLAINT = [
 ('Caption', 'THE REPUBLIC OF UGANDA\nIN {{court}}\nCIVIL SUIT NO. {{case number}}\n\n{{plaintiff}} ................ PLAINTIFF\nVERSUS\n{{defendants}} ................ DEFENDANTS\n\nPLAINT\n(Under {{procedural basis}})', 'Match the court, case and parties to the affidavit and verify the current procedural basis.'),
 ('Parties and claim', '1. The Plaintiff is {{plaintiff details}}. The address for service is {{service address}}.\n\n2. The first Defendant is {{first defendant details}}. {{first defendant service}}.\n\n3. The second Defendant is {{second defendant details}}. {{second defendant service}}.\n\n4. The Plaintiff claims {{claim}}.', 'Identify each party, service particulars and the basis of liability against each defendant.'),
 ('Loans and cheque', '5. The cause of action arose as follows:\n\n(a) {{first loan}}. {{first receipt annexure}}.\n(b) {{second loan}}. {{second receipt annexure}}.\n(c) {{cheque and purpose}}. {{cheque annexure}}.\n(d) {{demands and response}}.', 'Verify the loan dates, sums, terms, receipt records, cheque and each defendant’s role. Do not assume a cheque was presented or paid.'),
 ('Debt and notice', '6. {{indebtedness}}.\n\n7. {{prejudice}}.\n\n8. {{defence and procedure}}.\n\n9. {{notice}}. {{notice annexure}}.\n\n10. {{jurisdiction}}.', 'Reconcile amounts paid and outstanding, and verify the date due, notice, jurisdiction and eligibility for summary procedure.'),
 ('Prayer and close', 'WHEREFORE the Plaintiff prays for judgment against the Defendants for:\n\n(a) {{principal}}.\n(b) {{costs and relief}}.\n\n{{summons request}}.\n\nDATED at {{place and date}}.\n\n____________________________\nCOUNSEL FOR THE PLAINTIFF\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Claim only supported relief and check the correct procedure for issue of summons.')]

AFFIDAVIT = [
 ('Caption', 'THE REPUBLIC OF UGANDA\nIN {{court}}\nCIVIL SUIT NO. {{case number}}\n\n{{plaintiff}} ................ PLAINTIFF\nVERSUS\n{{defendants}} ................ DEFENDANTS\n\nAFFIDAVIT VERIFYING SUMMARY SUIT PLAINT', 'Match the caption, parties and claim to the plaint.'),
 ('Introduction', 'I, {{deponent}} of {{deponent address}}, do hereby make oath and state as follows:', 'Identify the actual deponent and address; never simulate an oath or signature.'),
 ('Loans and records', '1. THAT {{capacity and knowledge}}.\n\n2. THAT {{first loan}}. {{first receipt annexure}}.\n\n3. THAT {{second loan}}. {{second receipt annexure}}.\n\n4. THAT {{total advances}}.\n\n5. THAT {{cheque and purpose}}. {{cheque annexure}}.', 'Set out the deponent’s knowledge and verify the dates, sums, loan terms and genuine annexures.'),
 ('Debt and verification', '6. THAT {{demands and response}}.\n\n7. THAT {{prejudice}}.\n\n8. THAT {{indebtedness}}.\n\n9. THAT {{belief regarding defence}}.\n\n10. THAT I swear this affidavit to verify {{plaint reference}}.\n\n11. THAT {{truth statement}}.', 'State the factual basis for the indebtedness and any belief; reconcile the account and ensure assertions are supported.'),
 ('Jurat', 'SWORN / AFFIRMED by {{deponent}}\nat {{jurat}}\n\n____________________________\nDEPONENT\n\nBEFORE ME:\n{{commissioner}}\nCOMMISSIONER FOR OATHS\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Complete the jurat only at an actual oath or affirmation before an authorised officer.')]

CAPTION = '''THE REPUBLIC OF UGANDA
IN THE CHIEF MAGISTRATE'S COURT AT [COURT STATION]
CIVIL SUIT NO. [NUMBER] OF [YEAR]

XXXX ................................ PLAINTIFF
VERSUS
1. YYYY LIMITED
2. ZZZZ ................................ DEFENDANTS

'''
CLOSE = '''DATED at [place] this [day] of [month], [year].

____________________________
COUNSEL FOR THE PLAINTIFF

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]'''

PLAINT_EXAMPLE = [
 ('Caption', CAPTION + 'PLAINT\n(Under [applicable summary procedure])'),
 ('Parties and claim', '''1. The Plaintiff is an adult Ugandan whose address for service is c/o MMMM Advocates, [address withheld].

2. The first Defendant is a company registered under the laws of Uganda with capacity to sue and be sued. The Plaintiff's advocates undertake to effect service upon it.

3. The second Defendant is a director of the first Defendant.

4. The Plaintiff claims jointly against the Defendants recovery of UGX 30,000,000 being loans advanced and due, and costs of the suit.'''),
 ('Facts', '''5. The Plaintiff's cause of action arose as follows:

(a) On 12 November 2018 the Plaintiff advanced the Defendants a short-term loan of UGX 20,000,000. A copy of the receipt is attached hereto and marked Annexure A.

(b) On 19 November 2018 the Plaintiff advanced the Defendants a further short-term loan of UGX 10,000,000. A copy of the receipt is attached hereto and marked Annexure B.

(c) The second Defendant issued the Plaintiff a cheque for UGX 21,500,000 to realise part of the loans in case of default. A copy is attached hereto and marked Annexure C.

(d) The Plaintiff made various efforts to recover the money but the Defendants refused or ignored requests to pay, and the money remains unpaid.

6. The Defendants are indebted to the Plaintiff in the sum of UGX 30,000,000.

7. The Defendants' refusal to pay is prejudicial to the Plaintiff and his business, and he is entitled to immediate recovery.

8. The Defendants have no defence to this suit.

9. Notice of intention to sue was communicated to the Defendants and ignored. A copy is attached hereto and marked Annexure D.

10. The cause of action arose within the jurisdiction of this Honourable Court.'''),
 ('Prayer and close', '''WHEREFORE the Plaintiff prays for judgment against the Defendants for:

(a) Payment of the liquidated sum of UGX 30,000,000.
(b) Costs of the suit.

AND THAT SUMMONS IN SUMMARY SUIT DO ISSUE AGAINST THE DEFENDANTS.

''' + CLOSE)]

AFFIDAVIT_EXAMPLE = [
 ('Caption', CAPTION + 'AFFIDAVIT VERIFYING SUMMARY SUIT PLAINT'),
 ('Oath and averments', '''I, XXXX, of c/o MMMM Advocates, [address withheld], do hereby make oath and state as follows:

1. THAT I am an adult Ugandan and the Plaintiff in this suit, conversant with the facts, and make this affidavit in that capacity.

2. THAT on 12 November 2018 I advanced a short-term loan of UGX 20,000,000 to the Defendants. A copy of the receipt is attached hereto and marked Annexure A.

3. THAT on 19 November 2018 I advanced a further short-term loan of UGX 10,000,000 to the Defendants. A copy of the receipt is attached hereto and marked Annexure B.

4. THAT I advanced two short-term loans totalling UGX 30,000,000.

5. THAT the second Defendant issued me a cheque for UGX 21,500,000 to realise part of the loans in case of default. A copy is attached hereto and marked Annexure C.

6. THAT I made various efforts to recover the money but the Defendants refused or ignored requests to pay, and it remains unsettled.

7. THAT the Defendants' refusal to pay is prejudicial to me and my business.

8. THAT the Defendants are indebted to me in the sum of UGX 30,000,000, the particulars of which appear in the plaint and annexures.

9. THAT I verily believe the Defendants have no defence to this suit.

10. THAT I swear this affidavit to verify the contents of the plaint in summary suit against the Defendants.

11. THAT what is stated above is true and correct to the best of my knowledge and belief.'''),
 ('Jurat', '''SWORN / AFFIRMED by XXXX
at [place and date]

____________________________
DEPONENT

BEFORE ME:
____________________________
COMMISSIONER FOR OATHS

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]''')]

EVIDENCE = [
 ('Caption', 'THE REPUBLIC OF UGANDA\nIN {{court}}\nCIVIL SUIT NO. {{case number}}\n\n{{plaintiff}} ................ PLAINTIFF\nVERSUS\n{{defendants}} ................ DEFENDANTS\n\nSUMMARY OF EVIDENCE', 'Match the court, parties and case number to the plaint and verifying affidavit.'),
 ('Summary', 'The Plaintiff shall adduce evidence at the trial to prove {{evidence of loans and outstanding debt}}.', 'Identify evidence of each advance, any repayments, the balance and the grounds for liability of each defendant.'),
 ('Witnesses', 'LIST OF WITNESSES\n\n{{witnesses}}', 'List the actual witnesses and the material facts they can address; check the court’s directions.'),
 ('Documents', 'LIST OF DOCUMENTS\n\n{{documents}}', 'Identify genuine records and annexures by accurate descriptions and labels; verify disclosure requirements.'),
 ('Authorities', 'LIST OF AUTHORITIES\n\n{{authorities}}', 'List relevant authorities and verify their current citations and applicable court directions.'),
 ('Close', 'DATED at {{place and date}}.\n\n____________________________\nCOUNSEL FOR THE PLAINTIFF\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Complete date and filing details when authorised.')]

EVIDENCE_EXAMPLE = [
 ('Caption', CAPTION + 'SUMMARY OF EVIDENCE'),
 ('Summary', '''The Plaintiff shall adduce evidence at the trial to prove that the Defendants are indebted to him in the liquidated sum of UGX 30,000,000 which the Defendant company has failed to pay to date.'''),
 ('Witnesses', '''LIST OF WITNESSES

1. The Plaintiff.
2. Any other witness with leave of Court.'''),
 ('Documents', '''LIST OF DOCUMENTS

1. All annexures to the affidavit verifying the specially endorsed plaint.
2. Any other document with leave of Court.'''),
 ('Authorities', '''LIST OF AUTHORITIES

1. The Civil Procedure Act.
2. The Contracts Act, 2010.
3. The Civil Procedure Rules, as amended.
4. Case law.
5. Other authorities with leave of Court.'''),
 ('Close', CLOSE)]
