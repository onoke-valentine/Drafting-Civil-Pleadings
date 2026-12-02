"""Masked property-rates plaint illustration adapted from a private OCR source."""
SECTIONS = [
 ('Caption', 'THE REPUBLIC OF UGANDA\nIN {{court}}\n(CIVIL DIVISION)\nCIVIL SUIT NO. {{case number}}\n\n{{plaintiff}} ................................ PLAINTIFF\nVERSUS\n{{defendant}} ................................ DEFENDANT\n\nPLAINT', 'Identify the competent court, case number, local authority and proper defendant. Verify jurisdiction and standing.'),
 ('Parties and claim', '1. The Plaintiff is {{authority description}}. Its address for service is {{service address}}.\n\n2. The Defendant is {{defendant description}}. Service shall be effected at {{defendant service details}}.\n\n3. The Plaintiff claims {{claimed debt and relief}}.', 'Identify legal capacities and the specific relief sought. Confirm the correct ratepayer and capacity to sue.'),
 ('Valuation and assessment', '4. The material facts are:\n\n(a) {{authority to levy rates}}.\n(b) {{property and ratepayer}}.\n(c) {{valuation list entry}}. {{valuation annexure}}.\n(d) {{annual assessments}}.', 'Identify the property, applicable valuation list, dates, value and rate. Check exemptions, objections and the authority to levy under current law.'),
 ('Arrears and demand', '5. The Plaintiff alleges {{arrears calculation}}.\n\n6. Interest or other charges are claimed on the basis of {{interest calculation and authority}}.\n\n7. The Plaintiff alleges {{demand and response}}. {{demand annexure}}.', 'Set out each period, principal, payments, adjustments, interest, dates and legal basis. Reconcile the statement with the claim and support it with genuine records.'),
 ('Loss, notice and jurisdiction', '8. The Plaintiff alleges {{additional harm}}.\n\n9. Notice or demand was {{notice details}}.\n\n10. The facts establishing jurisdiction are {{jurisdiction}}.', 'Plead any additional loss with particulars and its legal basis. Verify statutory notice, limitation, jurisdiction and available recovery procedures.'),
 ('Prayer and close', 'WHEREFORE the Plaintiff prays for:\n\n(a) {{rates and interest relief}}.\n(b) {{general or punitive damages}}.\n(c) {{costs and other relief}}.\n\nDATED at {{place and date}}.\n\n____________________________\nCOUNSEL FOR THE PLAINTIFF\n\nDRAWN AND FILED BY:\n{{filing details}}', 'State a supported sum and the basis of interest. General or punitive damages are not automatic: verify their factual and legal basis.')]
EXAMPLE = [
 ('Caption', '''THE REPUBLIC OF UGANDA
IN THE HIGH COURT OF UGANDA AT [COURT STATION]
(CIVIL DIVISION)
CIVIL SUIT NO. [NUMBER] OF [YEAR]

XXXX TOWN COUNCIL ................ PLAINTIFF
VERSUS
YYYY LIMITED ............................. DEFENDANT

PLAINT'''),
 ('Parties and claim', '''1. The Plaintiff is a local authority with capacity to sue and be sued. Its address for service is c/o MMMM Advocates, [address withheld].

2. The Defendant is a company registered under the laws of Uganda. The Plaintiff’s advocates undertake to effect service of court process.

3. The Plaintiff claims recovery of alleged unpaid property rates and interest, general and punitive damages, and costs.'''),
 ('Assessment', '''4. The Plaintiff alleges that:

(a) It is empowered to value, assess, levy and collect property rates within its jurisdiction.
(b) The Defendant owns rateable premises identified in the Plaintiff’s valuation register. Property and location identifiers are withheld. A certified valuation extract is referred to as Annexure A.
(c) The premises were valued and assessed for rates over successive financial years. The Plaintiff claims arrears and interest for those periods.'''),
 ('Demand and alleged loss', '''5. The Plaintiff says it served a demand notice requiring payment, referred to as Annexure AA, and made further demands without payment.

6. The Plaintiff alleges that the unpaid rates affected its ability to provide and maintain local services and that it suffered loss. These allegations and the basis of any damages require proof.

7. The Plaintiff says notice of intention to sue was issued but ignored, and that the cause of action arose within the jurisdiction of this court.'''),
 ('Prayer', '''WHEREFORE the Plaintiff prays for:
(a) Recovery of the unpaid property rates and interest, in an amount to be verified against the valuation, demand and account records.
(b) General and punitive damages, subject to their factual and legal basis.
(c) Costs.

DATED at [place] this [day] of [month], [year].

____________________________
COUNSEL FOR THE PLAINTIFF

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]''')]
