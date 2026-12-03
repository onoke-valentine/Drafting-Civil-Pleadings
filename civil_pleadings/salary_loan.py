"""Summary plaint and verifying affidavit for a salary loan claim."""

PLAINT = [
 ('Caption', 'THE REPUBLIC OF UGANDA\nIN {{court}}\nCIVIL SUIT NO. {{case number}}\n\n{{plaintiff}} ................ PLAINTIFF\nVERSUS\n{{defendant}} ................ DEFENDANT\n\nSUMMARY PLAINT\n(Under {{procedural basis}})', 'Match both captions and verify the current procedure and court jurisdiction.'),
 ('Parties and claim', '1. The Plaintiff is {{plaintiff details}}. The address for service is {{service address}}.\n\n2. The Defendant is {{defendant details}}. {{defendant service}}.\n\n3. The Plaintiff claims {{claim}}.', 'Identify the parties, capacity, service particulars and specific liquidated claim.'),
 ('Facility and disbursement', '4. The facts constituting the cause of action are:\n\n(a) {{facility agreement and terms}}. {{agreement annexure}}.\n(b) {{disbursement}}.\n(c) {{repayment schedule}}. {{schedule annexure}}.', 'Verify the agreement, disbursement, term, interest, instalments and authentic annexures.'),
 ('Default and recall', '(d) {{default}}.\n(e) {{demands and recall}}. {{recall annexure}}.\n(f) {{account and balance}}.', 'Identify the dates, payments, charges, notices and the calculation of the claimed balance. Reconcile the account with supporting records.'),
 ('Procedure and jurisdiction', '5. {{defence and procedure}}.\n\n6. {{interest basis}}.\n\n7. {{notice}}.\n\n8. {{jurisdiction}}.', 'Verify eligibility for summary procedure, the evidence, interest basis, notice and jurisdiction under current law.'),
 ('Prayer and close', 'WHEREFORE the Plaintiff prays for judgment against the Defendant for:\n\n(a) {{principal and balance}}.\n(b) {{interest}}.\n(c) {{costs}}.\n\nDATED at {{place and date}}.\n\n____________________________\nCOUNSEL FOR THE PLAINTIFF\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Verify the amounts, interest, dates and entitlement to each remedy.')]

AFFIDAVIT = [
 ('Caption', 'THE REPUBLIC OF UGANDA\nIN {{court}}\nCIVIL SUIT NO. {{case number}}\n\n{{plaintiff}} ................ PLAINTIFF\nVERSUS\n{{defendant}} ................ DEFENDANT\n\nAFFIDAVIT\n(Under {{procedural basis}})', 'Use the same court, case and parties as the plaint; verify the applicable current procedural provisions.'),
 ('Introduction', 'I, {{deponent}} of {{deponent address}}, do hereby make oath and state as follows:', 'Identify the actual deponent and address; do not create an executed oath.'),
 ('Capacity and knowledge', '1. THAT I am {{deponent capacity}}.\n\n2. THAT {{knowledge and authority}}.\n\n3. THAT {{plaintiff capacity}}.', 'Identify the deponent’s role and factual basis for knowledge; disclose any information sources.'),
 ('Debt and defence', '4. THAT {{indebtedness and agreement}}.\n\n5. THAT {{defence statement}}.\n\n6. THAT I depone this affidavit in support of {{summary suit}}.', 'State the debt and basis of knowledge accurately; verify the agreement and account and do not assert unsupported conclusions.'),
 ('Verification and jurat', '7. THAT {{truth statement}}.\n\nSWORN / AFFIRMED by {{deponent}}\nat {{jurat}}\n\n____________________________\nDEPONENT\n\nBEFORE ME:\n{{commissioner}}\nCOMMISSIONER FOR OATHS\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Complete the jurat only at an actual oath or affirmation before an authorised officer.')]

PLAINT_EXAMPLE = [
 ('Caption', '''THE REPUBLIC OF UGANDA
IN THE CHIEF MAGISTRATE'S COURT AT [COURT STATION]
CIVIL SUIT NO. [NUMBER] OF [YEAR]

XXXX BANK LTD ................ PLAINTIFF
VERSUS
YYYY ................................ DEFENDANT

SUMMARY PLAINT
(Under [applicable procedural provisions])'''),
 ('Parties and claim', '''1. The Plaintiff is a company registered under the laws of Uganda with capacity to sue. Its address for service is c/o MMMM Advocates, [address withheld].

2. The Defendant is an adult Ugandan. The Plaintiff's advocates undertake to effect service of court process upon him.

3. The Plaintiff claims recovery of UGX 30,942,593 due upon default on a loan facility, interest and costs.'''),
 ('Facts', '''4. The facts constituting the Plaintiff's cause of action arose as follows:

(a) On 30 June 2020, the Defendant obtained a salary loan of UGX 30,000,000 from the Plaintiff under a facility agreement of the same date, at interest of 26% per annum. A copy of the agreement is attached hereto and marked Annexure A.

(b) The Plaintiff disbursed the loan to the Defendant under the agreement.

(c) Under the agreement the facility was to run for [facility term] calendar months, with the loan and interest repayable in [number of instalments] monthly instalments of UGX 2,040,135. The loan repayment schedule is attached hereto and marked Annexure B.

(d) The Defendant defaulted on the loan obligations from 3 August 2020.

(e) Despite notices and demands, the Defendant failed to rectify the default. The Plaintiff recalled the loan by notice dated 2 November 2020. A copy is attached hereto and marked Annexure C.

(f) The Defendant's total indebtedness under the loan agreement stands at UGX 30,942,593.'''),
 ('Further averments and prayer', '''5. The Defendant has no defence to the claim and should be ordered to pay the claimed sums.

6. The Defendant's refusal to pay has occasioned financial loss to the Plaintiff, which claims interest at 25%.

7. Notice of intention to sue was communicated to the Defendant.

8. The cause of action arose within the jurisdiction of this Honourable Court and the sum claimed is within its jurisdiction.

WHEREFORE the Plaintiff prays for judgment against the Defendant for:
(a) UGX 30,942,593.
(b) Interest at 25% on that sum from the date of filing.
(c) Costs of the suit.

DATED at [place] this [day] of [month], [year].

____________________________
COUNSEL FOR THE PLAINTIFF

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]''')]

AFFIDAVIT_EXAMPLE = [
 ('Caption', '''THE REPUBLIC OF UGANDA
IN THE CHIEF MAGISTRATE'S COURT AT [COURT STATION]
CIVIL SUIT NO. [NUMBER] OF [YEAR]

XXXX BANK LTD ................ PLAINTIFF
VERSUS
YYYY ................................ DEFENDANT

AFFIDAVIT
(Under [applicable procedural provisions])'''),
 ('Oath and averments', '''I, ZZZZ, of c/o MMMM Advocates, [address withheld], do hereby make oath and state as follows:

1. THAT I am an adult Ugandan and the Plaintiff's Legal Manager, Litigation.

2. THAT I have good knowledge of the facts of this suit and swear this affidavit in that behalf and capacity.

3. THAT the Plaintiff is a limited liability company registered under the laws of Uganda.

4. THAT the Defendant is indebted to the Plaintiff in the amounts claimed in the plaint under the terms of the loan facility agreement attached to the plaint.

5. THAT the Defendant has no defence to this suit.

6. THAT I depone this affidavit in support of a summary suit against the Defendant.

7. THAT what is stated herein is true and correct to the best of my knowledge.'''),
 ('Jurat', '''SWORN / AFFIRMED by ZZZZ
at [place and date]

____________________________
DEPONENT

BEFORE ME:
____________________________
COMMISSIONER FOR OATHS

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]''')]
