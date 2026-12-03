"""Plaint for an unpaid motor vehicle sale balance."""

SECTIONS = [
 ('Caption', 'THE REPUBLIC OF UGANDA\nIN {{court}}\nCIVIL SUIT NO. {{case number}}\n\n{{plaintiff}} ................ PLAINTIFF\nVERSUS\n{{defendant}} ................ DEFENDANT\n\nPLAINT', 'Identify the court, case number and parties.'),
 ('Parties and claim', '1. The Plaintiff is {{plaintiff details}} and the address for service is {{plaintiff service}}.\n\n2. The Defendant is {{defendant details}}. {{defendant service}}.\n\n3. The Plaintiff claims {{claim}}.', 'Verify identity, capacity, service and the relief claimed.'),
 ('Sale and payments', '4. The facts constituting the cause of action are:\n\n(a) {{sale agreement and vehicle}}.\n(b) {{price and initial payment}}.\n(c) {{payment deadline}}.\n(d) {{later payments and balance}}.\n(e) {{demands and notice}}. {{notice annexure}}.', 'Identify the agreement, price, payment dates and balance. Reconcile the figures with records; use and attach genuine documents where appropriate.'),
 ('Breach and jurisdiction', '5. {{breach and interest}}.\n\n6. {{loss}}.\n\n7. {{alternative remedy basis}}.\n\n8. The cause of action arose {{jurisdiction}}.', 'Plead material facts supporting breach, loss and any alternative remedy. Verify the legal and factual basis for return of property, interest and jurisdiction.'),
 ('Prayer and close', 'WHEREFORE the Plaintiff prays for:\n\n(a) {{balance and interest}} or, in the alternative, {{alternative relief}}.\n(b) {{damages}}.\n(c) {{costs}}.\n(d) {{other relief}}.\n\nDATED at {{place and date}}.\n\n____________________________\n{{signature capacity}}\n\n{{filing details}}', 'Match each prayer to the pleaded facts and applicable law, and verify whether alternative relief is available.')]

EXAMPLE = [
 ('Caption', '''THE REPUBLIC OF UGANDA
IN THE CHIEF MAGISTRATE'S COURT AT [COURT STATION]
CIVIL SUIT NO. [NUMBER] OF [YEAR]

XXXX ................................ PLAINTIFF
VERSUS
YYYY ................................ DEFENDANT

PLAINT'''),
 ('Parties and claim', '''1. The Plaintiff is an adult Ugandan of sound mind whose address for service is [address withheld].

2. The Defendant is an adult Ugandan presumed to be of sound mind, upon whom the Plaintiff undertakes to effect service of court process.

3. The Plaintiff's claim against the Defendant is for breach of contract, payment of UGX 14,000,000, damages and costs of the suit.'''),
 ('Facts and breach', '''4. The facts constituting the Plaintiff's cause of action are as follows:

(a) The Plaintiff entered into an agreement with the Defendant for the sale of a motor vehicle at a consideration of UGX 38,000,000.

(b) The Defendant paid UGX 22,000,000 upon execution of the agreement, leaving a balance of UGX 16,000,000.

(c) The Defendant was to pay that balance within one month from the date of execution of the agreement.

(d) On 10 March 2022 the Defendant paid UGX 2,000,000, reducing the outstanding balance to UGX 14,000,000.

(e) The Defendant has been reminded on several occasions to pay the balance, but has failed to do so. A copy of the notice of intention to sue is attached hereto and marked Annexure A.

5. The Defendant has failed to pay the balance of UGX 14,000,000 with the agreed interest.

6. As a result of the Defendant's acts, the Plaintiff has been greatly inconvenienced mentally and in business.

7. The Plaintiff claims recovery of UGX 14,000,000 or, in the alternative, return of the motor vehicle.

8. The cause of action arose within the jurisdiction of this Honourable Court.'''),
 ('Prayer and close', '''WHEREFORE the Plaintiff prays for judgment against the Defendant for:

(a) Payment of UGX 14,000,000 with the agreed interest or, in the alternative, an order that the motor vehicle be handed over to the Plaintiff.
(b) Damages.
(c) Costs of the suit.
(d) Any other relief this Honourable Court deems necessary.

DATED at [place] this [day] of [month], [year].

____________________________
PLAINTIFF

[Address for service]''')]
