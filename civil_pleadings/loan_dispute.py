"""Anonymised, OCR-informed loan dispute plaint illustration."""
SECTIONS = [
 ('Caption', 'THE REPUBLIC OF UGANDA\nIN {{court}}\n(CIVIL DIVISION)\nCIVIL SUIT NO. {{case number}}\n\n{{plaintiff}} ........................ PLAINTIFF\nVERSUS\n{{defendant}} ........................ DEFENDANT\n\nPLAINT', 'Identify the court, case and parties. Verify their legal names and capacities before filing.'),
 ('Parties and claim', '1. The Plaintiff is {{plaintiff details}} and its address for service is {{plaintiff service address}}.\n\n2. The Defendant is {{defendant details}} and service is to be effected at {{defendant service address}}.\n\n3. The Plaintiff claims {{claim}}.', 'Identify the corporate parties and capacity to sue. State the actual claim and service details.'),
 ('Facility and security', '4. The material facts giving rise to the claim are:\n\n(a) {{loan agreement}}.\n(b) {{security and guarantor}}.\n(c) {{repayment terms}}.\n(d) {{repayments}}.\n\n{{agreement annexure}}.', 'Set out the date, principal, term, repayment obligations and the security accurately. Attach and label authentic agreements as annexures if appropriate. Protect third-party and property identifiers.'),
 ('Restructuring and demand', '5. The Plaintiff requested {{restructuring request}} because {{reason for request}}. {{request annexure}}.\n\n6. The Defendant demanded {{demand}}. {{demand annexure}}.\n\n7. The Plaintiff requested {{statement request}} and alleges {{response to request}}. {{correspondence annexure}}.', 'State the chronology and the documents on which each allegation relies. A request to restructure does not itself establish an agreed variation.'),
 ('Breach and loss', '8. The Plaintiff contests {{contested balance}} and alleges breach of contract as follows:\n\n(a) {{interest allegation}}.\n(b) {{statement allegation}}.\n(c) {{default allegation}}.\n\n9. The Plaintiff alleges {{loss}}.\n\n10. Notice or demand was {{notice details}}.\n\n11. The facts establishing jurisdiction are {{jurisdiction}}.', 'Specify the contractual terms, alleged breach, calculations, loss and supporting records. Verify legal duties and the basis of any notice or cause of action.'),
 ('Prayer and close', 'WHEREFORE the Plaintiff prays for:\n\n(a) {{declaration or finding}}.\n(b) {{balance relief}}.\n(c) {{interest relief}}.\n(d) {{statement relief}}.\n(e) {{security relief}}.\n(f) {{damages and costs}}.\n\nDATED at {{place and date}}.\n\n____________________________\n{{signature capacity}}\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Frame relief with a verified legal and factual basis. Check whether the requested restraint requires a separate application and whether a guarantor or other interested person must be joined.')]

EXAMPLE = [
 ('Caption', '''THE REPUBLIC OF UGANDA
IN THE HIGH COURT OF UGANDA AT [COURT STATION]
(CIVIL DIVISION)
CIVIL SUIT NO. [NUMBER] OF [YEAR]

XXXX LTD ................................ PLAINTIFF
VERSUS
YYYY BANK LTD ........................ DEFENDANT

PLAINT'''),
 ('Parties and claim', '''1. The Plaintiff is an incorporated company with capacity to sue and be sued. Its address for service is [address withheld].

2. The Defendant is a registered financial institution with capacity to sue and be sued. The Plaintiff undertakes to effect service.

3. The Plaintiff claims breach of contract, general damages and costs.'''),
 ('Facility and security', '''4. The Plaintiff alleges that:

(a) It entered into a loan agreement with the Defendant for UGX 300,000,000 and a mortgage deed was executed. A copy of the agreement is referred to as Annexure A.
(b) A director acting as personal guarantor pledged several properties as security. The identifying particulars are withheld.
(c) The Plaintiff agreed to repay the loan over 60 months at UGX 8,457,141.33 each month.
(d) The Plaintiff says it made repayments following the agreement.'''),
 ('Restructuring and demand', '''5. The Plaintiff says the pandemic affected its business and it requested restructuring of the repayment schedule. The request is referred to as Annexure B.

6. The Plaintiff alleges that the Defendant demanded UGX 345,923,402. The demand notice is referred to as Annexure C.

7. The Plaintiff says its director requested a financial statement showing the outstanding principal and interest, but the request was denied. The relevant correspondence is referred to as Annexure D.

8. The Plaintiff disputes the demand as excessive and alleges that the Defendant breached the loan agreement by charging excessive interest, failing to disclose the true outstanding principal through a statement, and alleging default.'''),
 ('Loss and prayer', '''9. The Plaintiff alleges that the Defendant’s conduct inconvenienced its business, for which it claims general damages.

10. The Plaintiff says notice of intention to sue was served and ignored. The cause of action is alleged to have arisen within the court’s jurisdiction.

WHEREFORE the Plaintiff prays for:
(a) A finding that the Defendant breached its contractual obligations.
(b) A determination of the outstanding balance, which the Plaintiff alleges to be UGX 200,000,000 inclusive of interest, rather than the amount demanded. The OCR wording is unclear and must be checked against the original and the accounts.
(c) An order setting aside or cancelling the alleged excessive interest.
(d) A true and final loan statement.
(e) An order restraining a sale of the security, subject to the correct procedure and the rights of any interested persons.
(f) General damages and costs.

DATED at [place] this [day] of [month], [year].

____________________________
PLAINTIFF / AUTHORISED REPRESENTATIVE

DRAWN AND FILED BY:
[filing details]''')]
