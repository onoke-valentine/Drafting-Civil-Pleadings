"""Condensed, anonymised illustration adapted from a private plaint."""
SECTIONS = [
 ('Caption', 'THE REPUBLIC OF UGANDA\nIN {{court}}\n(CIVIL DIVISION)\nCIVIL SUIT NO. {{case number}}\n\n{{plaintiff}} ........................ PLAINTIFF\nVERSUS\n{{defendant}} ........................ DEFENDANT\n\nPLAINT', 'Identify the proper court, case and parties. Verify their capacities before filing.'),
 ('Parties and claim', '1. The Plaintiff is {{plaintiff description}} and the address for service is {{plaintiff service address}}.\n\n2. The Defendant is {{defendant description}} and service will be effected at {{defendant service address}}.\n\n3. The Plaintiff claims {{claim}}.', 'Describe the parties and state the nature of the claim. Verify the proper defendants and service particulars.'),
 ('Employment and payments', '4. The facts constituting the cause of action are:\n\n(a) {{employment history}}.\n(b) {{employment dispute background}}.\n(c) {{resignation correspondence}}.\n(d) {{requested repayment and payments}}.\n(e) {{handover}}.\n\nThe supporting records are {{employment and payment records}}.', 'Explain the material background and the evidence relied upon. Confirm chronology, figures and any annexure labels against actual records.'),
 ('Arrest and detention', '5. The Plaintiff alleges that {{invitation and attendance}}.\n\n6. The Plaintiff alleges that {{arrest and detention}}.\n\n7. The Plaintiff says {{release circumstances}}. The supporting records are {{detention records}}.\n\n8. The Plaintiff contends {{liability and responsibility}}.', 'Identify who did what, when, where, how long detention lasted and the factual basis for alleged liability. Distinguish allegations from findings and verify the proper parties.'),
 ('Loss, notice and jurisdiction', '9. The Plaintiff alleges {{loss and damages}}.\n\n10. The relevant notice or demand is {{notice details}}.\n\n11. The facts establishing this court’s jurisdiction are {{jurisdiction}}.', 'Plead material loss, notice and jurisdiction. Check limitation, procedural requirements and available causes of action under current law.'),
 ('Prayer and close', 'WHEREFORE the Plaintiff prays for:\n\n(a) {{aggravated or punitive damages}}.\n(b) {{general damages}}.\n(c) {{interest}}.\n(d) {{costs and other relief}}.\n\nDATED at {{place and date}}.\n\n____________________________\nCOUNSEL FOR THE PLAINTIFF\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Specify relief with a verified factual and legal basis. Verify the distinction and availability of aggravated, exemplary and other damages.')]
EXAMPLE = [
 ('Caption', '''THE REPUBLIC OF UGANDA
IN THE HIGH COURT OF UGANDA AT [COURT STATION]
(CIVIL DIVISION)
CIVIL SUIT NO. [NUMBER] OF [YEAR]

XXXX ........................................ PLAINTIFF
VERSUS
YYYY BANK LTD ........................ DEFENDANT

PLAINT'''),
 ('Parties and claim', '''1. The Plaintiff is an adult whose address for service is c/o MMMM Advocates, [address withheld].

2. The Defendant is a company operating as a commercial bank. The Plaintiff’s advocates undertake to effect service.

3. The Plaintiff claims damages for alleged wrongful arrest and false imprisonment.'''),
 ('Background', '''4. The Plaintiff alleges the following material facts:

(a) The Defendant employed the Plaintiff as a banking officer and later appointed the Plaintiff to a supervisory position. The appointment letters are referred to as Annexures A and B.
(b) During the employment the bank identified concerns relating to customer deposits. The Plaintiff submitted a resignation, later withdrew it, and subsequently resigned with immediate effect. The correspondence is referred to as Annexures C and D; the later resignation label in the extracted text is unclear and must be checked against the original.
(c) The Plaintiff says the bank requested repayment of a stated amount, that the Plaintiff agreed, and that payments were made in several instalments. Receipts and correspondence are referred to as Annexures F, G and H. Amounts, account and location details are withheld.
(d) The Plaintiff says the outstanding amount was cleared and the Defendant’s property was handed over. The handover record is referred to as Annexure I.'''),
 ('Detention', '''5. The Plaintiff alleges that the Defendant invited the Plaintiff to a meeting at its head office. On attending, the Plaintiff says security personnel acting in the course of their employment arrested and detained the Plaintiff without justification.

6. The Plaintiff alleges that the Plaintiff was then taken to a police station, detained and later released on police bond. A copy of the bond is referred to as Annexure J. Dates and station details are withheld.

7. The Plaintiff contends that the arrest and detention were wrongful and that the Defendant is responsible for the actions of its employees. These are allegations, not findings.'''),
 ('Loss and prayer', '''8. The Plaintiff alleges that the conduct was malicious and high-handed and caused inconvenience. The Plaintiff claims aggravated or punitive damages and general damages.

9. The Plaintiff says notice of intention to sue was served and ignored, and that the cause of action arose within the jurisdiction of the court.

WHEREFORE the Plaintiff prays for:
(a) Aggravated or punitive damages as supported by the facts and applicable law.
(b) General damages.
(c) Interest at the applicable court rate from judgment until payment.
(d) Costs.

DATED at [place] this [day] of [month], [year].

____________________________
COUNSEL FOR THE PLAINTIFF

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]''')]
