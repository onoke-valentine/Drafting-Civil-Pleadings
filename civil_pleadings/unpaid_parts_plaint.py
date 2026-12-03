"""Summary plaint for the unpaid price of a supplied vehicle part."""

SECTIONS = [
 ('Caption', 'THE REPUBLIC OF UGANDA\nIN {{court}}\nCIVIL SUIT NO. {{case number}}\n\n{{plaintiff}} ................ PLAINTIFF\nVERSUS\n{{defendant}} ................ DEFENDANT\n\nSPECIALLY ENDORSED PLAINT\n{{procedural basis}}', 'Identify the court and parties. Verify the availability of summary procedure and the current rule before using it.'),
 ('Parties and claim', '1. The Plaintiff is {{plaintiff details}}. Its address for service is {{service address}}.\n\n2. The Defendant is {{defendant details}}. {{defendant service}}.\n\n3. The Plaintiff claims {{liquidated claim}}.', 'Check the parties, capacity, service and the basis and amount of the liquidated claim.'),
 ('Sale and account', '4. The facts constituting the cause of action are:\n\n(a) {{sale and goods}}.\n(b) {{agreed price and payment terms}}.\n(c) {{delivery and invoice}}. {{invoice annexure}}.\n(d) {{payments balance and reminders}}.\n\n5. The outstanding principal is {{principal calculation}}.', 'Verify the agreement, goods, delivery, invoice and payments. Reconcile the claimed principal and do not assume a disputed delivery or default is established.'),
 ('Notice and jurisdiction', '6. {{defence and procedure statement}}.\n\n7. {{jurisdiction}}.\n\n8. {{notice and response}}. {{notice annexure}}.', 'Check the court record, the notice and service. Verify territorial and monetary jurisdiction and eligibility for the procedure.'),
 ('Prayer and close', 'WHEREFORE the Plaintiff prays for:\n\n(a) {{principal}}.\n(b) {{interest}}.\n(c) {{costs}}.\n(d) {{other relief}}.\n\nDATED at {{place and date}}.\n\n____________________________\nCOUNSEL FOR THE PLAINTIFF\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Verify each prayer against the agreement, claim and current law, including the rate and period of any interest.')]

EXAMPLE = [
 ('Caption', '''THE REPUBLIC OF UGANDA
IN THE CHIEF MAGISTRATE'S COURT AT [COURT STATION]
CIVIL SUIT NO. [NUMBER] OF [YEAR]

XXXX LTD ................................ PLAINTIFF
VERSUS
YYYY .................................... DEFENDANT

SPECIALLY ENDORSED PLAINT
(Under summary procedure)'''),
 ('Parties and claim', '''1. The Plaintiff is a limited liability company incorporated in Uganda with capacity to sue and be sued. Its address for service is c/o MMMM Advocates, [address withheld].

2. The Defendant is an adult Ugandan presumed to be of sound mind. The Plaintiff's advocates undertake to effect service of court process upon him.

3. The Plaintiff claims UGX 4,200,000 as the price of a vehicle base module sold to the Defendant.'''),
 ('Facts and notice', '''4. The facts constituting the cause of action are as follows:

(a) On 15 June 2021 the Plaintiff sold a vehicle base module to the Defendant.

(b) The parties agreed that the module would be sold for UGX 4,200,000. The Defendant accepted it on terms that he would pay the following day after installation.

(c) The Plaintiff issued an invoice to the Defendant. A copy is attached hereto and marked Annexure A.

(d) The Defendant has failed to pay the outstanding balance of UGX 4,200,000 despite numerous reminders.

5. The Defendant's indebtedness to the Plaintiff is UGX 4,200,000, excluding interest.

6. The Defendant has no plausible defence to the claim.

7. The cause of action arose in Kampala within the jurisdiction of this Honourable Court.

8. The Defendant was served with notice of intention to sue but ignored it. A copy is attached hereto and marked Annexure B.'''),
 ('Prayer and close', '''WHEREFORE the Plaintiff prays for judgment against the Defendant for:

(a) Payment of the principal sum of UGX 4,200,000.
(b) Interest of 24% on the principal from the date of default.
(c) Costs of the suit.
(d) Any other relief this Honourable Court deems fit.

DATED at [place] this [day] of [month], [year].

____________________________
COUNSEL FOR THE PLAINTIFF

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]''')]
