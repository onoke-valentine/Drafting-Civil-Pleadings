"""Summary suit for unpaid vehicle tracking subscriptions."""

SECTIONS = [
 ('Caption', 'THE REPUBLIC OF UGANDA\nIN {{court}}\nCIVIL SUIT NO. {{case number}}\n\n{{plaintiff}} .................... PLAINTIFF\nVERSUS\n{{defendant}} .................... DEFENDANT\n\nPLAINT UNDER SUMMARY PROCEDURE\n{{procedural basis}}', 'Identify the parties, court and applicable procedure.'),
 ('Parties and claim', '1. {{plaintiff details and address}}.\n\n2. {{defendant details and service}}.\n\n3. {{claim}}.', 'State the parties and the liquidated claim and its basis.'),
 ('Facts', '4. The facts constituting the cause of action are:\n\n(a) {{agreement}}.\n\n(b) {{equipment and platform}}. {{supply annexures}}.\n\n(c) {{previous subscription payments}}. {{payment annexures}}.\n\n(d) {{renewal and fees}}. {{renewal annexures}}.\n\n(e) {{breach and account}}.\n\n(f) {{demands and promise}}. {{demand annexures}}.\n\n(g) {{loss and equipment}}.', 'State the contractual basis, supply, charges, credits and calculation, with supporting documents.'),
 ('Relief', '5. {{defence allegation}}.\n\n6. {{notice}}.\n\n7. {{jurisdiction}}.\n\nWHEREFORE the Plaintiff prays for:\n\n(a) {{principal and other relief}}.\n(b) {{interest and costs}}.\n\nDATED at {{place and date}}.\n\n____________________________\nCOUNSEL FOR THE PLAINTIFF\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Check summary procedure eligibility, account, notice, remedies and current law.'),
 ('Summary of evidence', 'SUMMARY OF EVIDENCE\n\n{{summary of evidence}}\n\nLIST OF DOCUMENTS\n{{documents}}\n\nLIST OF WITNESSES\n{{witnesses}}\n\nLIST OF AUTHORITIES\n{{authorities}}\n\nDATED at {{place and date}}.\n\n____________________________\nCOUNSEL FOR THE PLAINTIFF', 'Identify evidence, witnesses and applicable authorities.')]

EXAMPLE = [
 ('Caption', '''THE REPUBLIC OF UGANDA
IN THE HIGH COURT OF UGANDA AT [COURT STATION]
(CIVIL DIVISION)
CIVIL SUIT NO. [NUMBER] OF 2022

XXXX .................................... PLAINTIFF
VERSUS
YYYY LIMITED ............................ DEFENDANT

PLAINT UNDER SUMMARY PROCEDURE
(Under Order 36 of the Civil Procedure Rules)'''),
 ('Parties and claim', '''1. The Plaintiff is an adult Ugandan of sound mind. His address for service is c/o MMMM Advocates, [address withheld].

2. The Defendant is a private limited company incorporated under the laws of Uganda. The Plaintiff's advocates undertake to effect service upon it.

3. The Plaintiff claims recovery of UGX 71,974,000 arising from breach of an agreement and interest thereon.'''),
 ('Facts', '''4. The facts constituting the cause of action are as follows:

(a) In 2018 the Plaintiff entered into an oral contract with the Defendant for supply of 56 GPS car tracking devices.

(b) In 2018 the Plaintiff supplied the Defendant with 56 GPS tracking hardware devices and a fleet management platform. An account with login details was given to the Defendant's information technology team to monitor the fleet in real time. Copies of the invoice and receipt are Attached Hereto and Marked Annexures A1 and A2 respectively.

(c) On 10 April 2019 the Defendant paid for the monthly subscription from June to December 2018. Copies of the invoice and receipt are Attached Hereto and Marked Annexures B1 and B2 respectively.

(d) In 2019 the Defendant extended the contract for the same 56 devices from January 2019 to January 2021 at a subscription fee of UGX 53,000 per tracked vehicle per month. The supporting documents are Attached Hereto and Marked Annexures C1, C2, C3 and C4 respectively.

(e) The Defendant breached the agreement by failing or refusing to pay the contractual sum for 2019, 2020 and January 2021. The Plaintiff claims UGX 71,974,000; the monthly account, number of vehicles billed and any credits are [to be reconciled].

(f) The Plaintiff demanded payment, but the Defendant has refused to pay. The supporting communications are Attached Hereto and Marked Annexures D1, D2 and D3 respectively. The Defendant's representatives promised payment in February 2022 but did not fulfil the promise. Proof of the promise is Attached Hereto and Marked Annexure E.

(g) The devices were supplied to enable the Plaintiff to provide tracking services to the Defendant. The Plaintiff also claims the 56 devices. The Defendant's conduct has caused continuing loss of income, inconvenience, mental anguish and embarrassment and the Plaintiff's business is at a standstill.'''),
 ('Relief', '''5. The Defendant has no defence to the suit.

6. Notice of intention to sue was not served on the Defendant.

7. The cause of action arose within the jurisdiction of this Honourable Court.

WHEREFORE the Plaintiff prays for judgment against the Defendant for:

(a) Recovery of UGX 71,974,000.
(b) Interest at court rate on the decretal sum from the date of filing until payment in full.

DATED at [place] this [day] of [month], 2022.

____________________________
COUNSEL FOR THE PLAINTIFF

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]'''),
 ('Summons', '''THE REPUBLIC OF UGANDA
IN THE HIGH COURT OF UGANDA AT [COURT STATION]
(CIVIL DIVISION)
CIVIL SUIT NO. [NUMBER] OF 2022

XXXX .................................... PLAINTIFF
VERSUS
YYYY LIMITED ............................ DEFENDANT

SUMMONS IN SUMMARY SUIT ON PLAINT

TO: YYYY LIMITED

WHEREAS the Plaintiff has instituted a suit against you under summary procedure for recovery of UGX 71,974,000 upon the claim set out in the plaint and annexures accompanying this summons.

YOU ARE HEREBY REQUIRED within [period prescribed by the applicable rules] after service of this summons to apply to Court for leave to appear and defend the suit.

If you fail to apply within the prescribed period, the Plaintiff may seek judgment in accordance with the applicable rules. An application for leave shall be made in the manner and supported by the affidavit required by those rules. The hearing date shall be fixed by the Court.

GIVEN under my hand and the seal of this Court this [day] of [month], 2022.

____________________________
REGISTRAR'''),
 ('Summary of evidence', '''THE REPUBLIC OF UGANDA
IN THE HIGH COURT OF UGANDA AT [COURT STATION]
(CIVIL DIVISION)
CIVIL SUIT NO. [NUMBER] OF 2022

XXXX .................................... PLAINTIFF
VERSUS
YYYY LIMITED ............................ DEFENDANT

SUMMARY OF EVIDENCE

The Plaintiff shall adduce evidence that the Defendant is indebted to him in the sum of UGX 71,974,000.

LIST OF DOCUMENTS
1. Invoices.
2. Email communications.
3. Copies of telephone messages.
4. Any other document with leave of Court.

LIST OF WITNESSES
1. The Plaintiff.
2. Any other witness with leave of Court.

LIST OF AUTHORITIES
1. The Constitution of the Republic of Uganda.
2. The Contracts Act.
3. The Evidence Act.
4. The Civil Procedure Act and Civil Procedure Rules.
5. Any other authority with leave of Court.

DATED at [place] this [day] of [month], 2022.

____________________________
COUNSEL FOR THE PLAINTIFF''')]
