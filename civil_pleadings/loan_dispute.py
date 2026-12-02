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

# Detailed source-informed example. The original prayer's wording is preserved;
# its inconsistency is flagged outside the pleading.
EXAMPLE = [
 ('Caption', '''THE REPUBLIC OF UGANDA
IN THE HIGH COURT OF UGANDA AT [COURT STATION]
(CIVIL DIVISION)
CIVIL SUIT NO. [NUMBER] OF 2022

XXXX LTD ................................ PLAINTIFF
VERSUS
YYYY BANK LTD ........................ DEFENDANT

PLAINT'''),
 ('Parties and claim', '''1. The Plaintiff is a duly incorporated body corporate with capacity to sue and be sued, whose address for service of court process is [address withheld].

2. The Defendant is a registered financial institution with capacity to sue and be sued. The Plaintiff undertakes to effect service of court process against the Defendant.

3. The Plaintiff's claim against the Defendant is for breach of contract, general damages and costs of this suit.'''),
 ('Facts and particulars', '''4. The facts constituting the cause of action are as follows:

(a) On 25 October 2018, the Plaintiff approached the Defendant's branch and entered into a loan agreement for advancement of UGX 300,000,000. A mortgage deed was executed between the Plaintiff and Defendant. A copy of the agreement is attached as Annexure A.
(b) One of the Plaintiff's directors, ZZZZ, as personal guarantor pledged several parcels of land as security for the loan facility. Property identifiers are withheld.
(c) Pursuant to the contract the Plaintiff covenanted to repay the loan within 60 months, paying UGX 8,457,141.33 each month.
(d) The Plaintiff avers that it has been repaying the loan reasonably since 2018.
(e) During 2020, the Plaintiff's business was affected by the COVID-19 pandemic, prompting a request to restructure the repayment schedule. A copy of the letter is attached as Annexure B.
(f) The Defendant issued a demand notice for UGX 345,923,402. A copy is attached as Annexure C.
(g) Upon receipt of the notice, the Plaintiff's director approached the Defendant requesting a financial statement showing the outstanding principal and interest, but the request was denied. The relevant document is attached as Annexure D.
(h) The Plaintiff contests the demand as excessive and contrary to what it believes is owed.
(i) The Plaintiff alleges breach of contractual obligations through excessive, harsh or unconscionable interest on the principal, without justifiable reason or conditions.

PARTICULARS OF BREACH

(i) Charging excessive, harsh and unconscionable interest by demanding UGX 345,923,402 contrary to the terms of the loan facility.
(ii) Failure to disclose the true and final outstanding principal through a financial statement.
(iii) Alleging that the Plaintiff defaulted in repaying the loan.

5. The Plaintiff avers that the Defendant's alleged breach of fiduciary relationship inconvenienced its business, warranting general damages.

6. Notice of intention to sue was served on the Defendant but was ignored.

7. The cause of action arose in Kampala within the jurisdiction of this Honourable Court.'''),
 ('Prayer and close', '''WHEREFORE the Plaintiff prays for judgment against the Defendant for:

(a) An order that the Defendant breached its contractual obligations in the loan facility.
(b) An order that the Defendant owes the Plaintiff UGX 200,000,000 with interest inclusive and not UGX 345,923,402.
(c) An order setting aside or cancelling the excessive interest on the principal amount.
(d) An order that the Defendant furnish the Plaintiff with a true and final financial statement in respect of its loan.
(e) An order restraining the Defendant from authorising any sale of the Plaintiff's security by auction or private treaty.
(f) General damages.
(g) Costs of the suit.

DATED at [place] this [day] of [month], 2022.

____________________________
THE PLAINTIFF

DRAWN AND FILED BY:
THE PLAINTIFF''')]
