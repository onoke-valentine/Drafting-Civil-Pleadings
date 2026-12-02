"""Anonymised illustration adapted from a private plaint."""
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

EXAMPLE = [
 ('Caption', '''THE REPUBLIC OF UGANDA
IN THE HIGH COURT OF UGANDA AT [COURT STATION]
(CIVIL DIVISION)
CIVIL SUIT NO. [NUMBER] OF 2022

XXXX ................................ PLAINTIFF
VERSUS
YYYY BANK LTD ...................... DEFENDANT

PLAINT'''),
 ('Parties and claim', '''1. The Plaintiff is a female adult Ugandan of sound mind whose address for service for purposes of this suit shall be c/o MMMM Advocates, [address withheld].

2. The Defendant is a duly registered company operating as a commercial bank. The Plaintiff's advocates undertake to effect service of court process upon it.

3. The Plaintiff claims trespass to the person by wrongful arrest and false imprisonment, and seeks punitive or aggravated damages, general damages, interest at court rate from judgment until payment in full, and costs.'''),
 ('Employment and payments', '''4. The facts constituting the Plaintiff's cause of action arose as follows:

(a) The Defendant employed the Plaintiff as an Assistant Banking Officer on 14 December 2010. A copy of the appointment letter is attached as Annexure A.
(b) The Plaintiff was appointed Customer Service Supervisor on 19 April 2017 at a service centre. The appointment letter is attached as Annexure B.
(c) During her employment the Defendant bank discovered some suppressed customer deposits arising from that service centre.
(d) The Plaintiff tendered a resignation dated 22 January 2021, followed by a letter dated 1 February 2021 rescinding it. Copies are attached as Annexures C and D respectively.
(e) By a letter dated 4 February 2021 the Plaintiff resigned from the Defendant's service with immediate effect. A copy of the letter is attached.
(f) The Defendant directed the Plaintiff to refund UGX 41,472,200 and she agreed to do so.
(g) The Plaintiff made payments totalling over UGX 32,188,000 on 10 and 17 February 2021 at the bank's office. Copies of receipts are attached collectively as Annexure F.
(h) The Plaintiff also deposited UGX 7,572,000 on 19 February 2021 at the bank's office.
(i) By letter dated 23 February 2021 the Defendant informed the Plaintiff that future deposits should be made to an account in the name of Other Debtors. The letter is attached as Annexure G. The account identifier is withheld.
(j) The Plaintiff says she complied and deposited UGX 2,000,000 on 17 March 2021. A deposit slip is attached as Annexure H.
(k) The Plaintiff says she cleared all outstanding debts of UGX 41,472,000 arising from the suppressed funds and handed over the Defendant's property to ZZZZ on 29 March 2021, while remaining in touch with its officials. The handover report is attached as Annexure I.'''),
 ('Arrest, detention and claim', '''(l) The Plaintiff was invited to meet the Managing Director at the Defendant's head office on 7 April 2021.
(m) The Plaintiff attended, but alleges that the Defendant's security personnel, acting in the course of their employment, wrongfully arrested and detained her at the head office.
(n) The Plaintiff was later transferred to a police station, where she was detained and released on police bond on 8 April 2021 after her husband's intervention. A copy of the bond is attached as Annexure J.
(o) The Plaintiff contends that her arrest and detention by the security officials constituted trespass to the person by wrongful arrest and false imprisonment because there was no justifiable cause.
(p) The Plaintiff contends that the Defendant is vicariously liable for its employees' actions.

5. The Plaintiff alleges that the arrest and detention without justifiable cause were malicious and high-handed, and claims punitive or exemplary damages.

6. The Plaintiff alleges that the Defendant's acts caused her great inconvenience and claims general damages.

7. The Plaintiff contends that the Defendant is liable for wrongful arrest and false imprisonment.

8. Notice of intention to sue was served upon the Defendant but deliberately ignored.

9. The estimated value of the subject matter is over UGX 50,000,000.

10. The cause of action arose within the jurisdiction of this Honourable Court.

WHEREFORE the Plaintiff prays for:
(a) Punitive or aggravated damages arising from wrongful arrest and false imprisonment.
(b) General damages.
(c) Interest on (a) and (b) at court rate from judgment until payment in full.
(d) Costs of the suit.

DATED at [place] this [day] of [month], 2022.

____________________________
COUNSEL FOR THE PLAINTIFF

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]''')]
