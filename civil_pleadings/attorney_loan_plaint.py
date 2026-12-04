"""Loan recovery plaint brought through an appointed attorney."""

SECTIONS = [
 ('Caption', 'THE REPUBLIC OF UGANDA\nIN {{court}}\nCIVIL SUIT NO. {{case number}}\n\n{{plaintiff}}\nSuing through {{attorney}} ............... PLAINTIFF\nVERSUS\n{{defendant}} ........................... DEFENDANT\n\nPLAINT', 'Identify the parties, court and representative capacity.'),
 ('Parties and claim', '1. {{plaintiff and attorney details}}. {{authority annexure}}. The address for service is {{service address}}.\n\n2. {{defendant details and service}}.\n\n3. {{claim}}.', 'State the parties and establish the attorney’s authority to bring the suit.'),
 ('Facts', '4. The facts constituting the cause of action are:\n\n(a) {{agreement and advance}}. {{agreement annexure}}.\n\n(b) {{repayment schedule}}.\n\n(c) {{payments and outstanding balance}}.\n\n5. {{breach}}.\n\n6. {{loss}}.', 'Plead the agreement, dates, instalments, advances, payments, breach and resulting loss with evidence.'),
 ('Notice and relief', '7. {{notice}}.\n\n8. {{jurisdiction}}.\n\nWHEREFORE the Plaintiff prays for:\n\n(a) {{principal}}.\n(b) {{damages}}.\n(c) {{interest}}.\n(d) {{costs and other relief}}.\n\nDATED at {{place and date}}.\n\n____________________________\nCOUNSEL FOR THE PLAINTIFF\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Verify the authority, agreement, account, limitation, interest and appropriate court procedure.')]

EXAMPLE = [
 ('Caption', '''THE REPUBLIC OF UGANDA
IN THE HIGH COURT OF UGANDA AT [COURT STATION]
(CIVIL DIVISION)
CIVIL SUIT NO. [NUMBER] OF 2022

XXXX
Suing through his lawful attorney YYYY .... PLAINTIFF
VERSUS
ZZZZ ..................................... DEFENDANT

PLAINT'''),
 ('Parties and claim', '''1. The Plaintiff is an adult Ugandan of sound mind suing through his appointed attorney YYYY. A copy of the authority is Attached Hereto and Marked Annexure A. The Plaintiff's address for service is c/o MMMM Advocates, [address withheld].

2. The Defendant is an adult Ugandan of sound mind. The Plaintiff's advocates undertake to effect service of court process on him.

3. The Plaintiff brings this suit for recovery of UGX 60,000,000, general damages, interest and costs.'''),
 ('Facts', '''4. The facts constituting the Plaintiff's cause of action are as follows:

(a) In October 2021 the Defendant executed an agreement under which the Plaintiff advanced him UGX 60,000,000. A copy of the agreement is Attached Hereto and Marked Annexure B.

(b) The money was to be repaid in two instalments: UGX 50,000,000 on or before [December due date to be verified] and UGX 10,000,000 on or before [February 2022 due date to be verified].

(c) The entire sum of UGX 60,000,000 remains unpaid and efforts to recover it have been in vain.

5. By failing to repay UGX 60,000,000 within the agreed period, the Defendant breached the terms of the contract.

6. The Plaintiff has suffered mental anguish and psychological suffering and holds the Defendant liable in general damages.'''),
 ('Notice and relief', '''7. Notice of intention to sue and demand was served on the Defendant but deliberately ignored.

8. The cause of action arose in Kampala within the jurisdiction of this Honourable Court.

WHEREFORE the Plaintiff prays for judgment against the Defendant for:

(a) Payment of UGX 60,000,000 arising out of the agreement of October 2021.
(b) General damages.
(c) Interest at commercial rate on the principal and general damages.
(d) Costs of the suit.
(e) Any further relief this Honourable Court deems just and reasonable.

DATED at [place] this [day] of [month], 2022.

____________________________
COUNSEL FOR THE PLAINTIFF

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]''')]
