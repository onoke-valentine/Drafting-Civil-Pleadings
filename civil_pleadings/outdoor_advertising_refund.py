"""Plaint and evidence summary for recovery of outdoor advertising charges."""

SECTIONS = [
 ('Caption', 'THE REPUBLIC OF UGANDA\nIN {{court}}\nCIVIL SUIT NO. {{case number}}\n\n{{plaintiffs}} .................... PLAINTIFFS\nVERSUS\n{{defendant}} .................... DEFENDANT\n\nPLAINT', 'Identify the court and parties.'),
 ('Parties and claim', '1. {{first plaintiff details}}.\n\n2. {{second plaintiff details}}.\n\n3. {{defendant details and service}}.\n\n4. The Plaintiffs jointly claim {{claim}}.', 'State each party’s status and address, the claim and relief.'),
 ('Facts', '5. The facts constituting the cause of action are:\n\n(a) {{charges and period}}.\n\n(b) {{advertising policy}}. {{policy annexure}}.\n\n(c) {{subsequent implementation}}.\n\n(d) {{revised rates and publication}}. {{decision annexure}}.\n\n(e) {{legal basis of challenge}}.', 'State the policy, charges, dates and the basis for challenging their legal authority.'),
 ('Particulars', '6. {{constitutional and statutory basis}}.\n\n7. PARTICULARS OF IRREGULARITY, ULTRA VIRES AND ILLEGALITY\n{{particulars of illegality}}\n\n8. {{related judgment}}. {{judgment annexure}}.\n\n9. {{refunds and limitation}}.\n\n10. PARTICULARS OF REFUND\n{{refund particulars and receipts}}.', 'Check the relevant law and prior judgment, identify and reconcile each plaintiff’s payments and address limitation.'),
 ('Notice and relief', '11. {{conduct and damages}}.\n\n12. {{notice}}.\n\n13. {{jurisdiction}}.\n\nWHEREFORE the Plaintiffs pray for:\n\n(a) {{refund}}.\n(b) {{injunction}}.\n(c) {{damages}}.\n(d) {{interest}}.\n(e) {{costs and other relief}}.\n\nDATED at {{place and date}}.\n\n____________________________\nCOUNSEL FOR THE PLAINTIFFS\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Verify entitlement, monetary calculations, limitation, interest and current procedural requirements.'),
 ('Summary of evidence', 'SUMMARY OF EVIDENCE\n\n{{summary of evidence}}\n\nLIST OF WITNESSES\n{{witnesses}}\n\nLIST OF DOCUMENTS\n{{documents}}\n\nLIST OF AUTHORITIES\n{{authorities}}\n\nDATED at {{place and date}}.\n\n____________________________\nCOUNSEL FOR THE PLAINTIFFS', 'Identify the evidence and authorities to be relied on.')]

EXAMPLE = [
 ('Caption', '''THE REPUBLIC OF UGANDA
IN THE HIGH COURT OF UGANDA AT [COURT STATION]
(CIVIL DIVISION)
CIVIL SUIT NO. [NUMBER] OF 2022

1. XXXX LIMITED
2. YYYY LIMITED .......................... PLAINTIFFS
VERSUS
ZZZZ AUTHORITY ........................... DEFENDANT

PLAINT'''),
 ('Parties and claim', '''1. The 1st Plaintiff is a private limited company incorporated in Uganda with capacity to sue and be sued. Its address for service is c/o MMMM Advocates, [address withheld].

2. The 2nd Plaintiff is a private limited company incorporated in Uganda with capacity to sue and be sued. Its address for service is c/o MMMM Advocates, [address withheld].

3. The Defendant is a body corporate established by an Act of Parliament with capacity to sue and be sued. The Plaintiffs' advocates undertake to effect service of court process on it.

4. The Plaintiffs are sister companies and jointly claim recovery of UGX 1,004,020,000 as outdoor advertising rates, fees, charges and levies, a permanent injunction, general and exemplary or punitive damages, interest and costs.'''),
 ('Facts', '''5. The facts constituting the cause of action are as follows:

(a) From 2001 to 2014 the Defendant and its predecessor levied, charged and collected outdoor advertising rates from the Plaintiffs as a prerequisite for conducting outdoor advertising business in Kampala.

(b) In 2008 the Defendant's predecessor developed a city outdoor advertising policy creating rates and fees payable by outdoor advertisers as a prerequisite for carrying on business in the city. A copy of the policy is Attached Hereto and Marked Annexure A.

(c) In 2011, following the establishment of the Defendant, it inherited and continued implementing the policy by levying, charging and collecting outdoor advertising rates from the Plaintiffs.

(d) In 2018 the Defendant approved revised outdoor advertising rates and published them in the Uganda Gazette of 11 January 2019, increasing the rates and charges by more than 100%. A copy of the decision is Attached Hereto and Marked Annexure B.

(e) The Defendant levied and collected the rates without enabling legislation, relying instead on its policies and minutes. The charges were ultra vires, illegal, unlawful and unconstitutional.'''),
 ('Particulars', '''6. Under Article 152 of the Constitution of the Republic of Uganda, no tax shall be imposed except under the authority of an Act of Parliament.

7. PARTICULARS OF IRREGULARITY, ULTRA VIRES AND ILLEGALITY

(a) Levying taxes and fees not provided for in the law.
(b) Charging taxes and fees not provided for in the law.
(c) Collecting taxes and fees not provided for in the law.
(d) Deliberately acting outside the provisions of the Constitution.

8. In 2019 several outdoor advertising companies, through their association, brought proceedings challenging the collection of outdoor advertising fees. The Court held that the levying, charging and collection of the fees were illegal. A copy of the judgment is Attached Hereto and Marked Annexure C.

9. Following that ruling, several companies received refunds, but the Plaintiffs have not been refunded. The Plaintiffs contend that their claim is not barred by limitation because they awaited the ruling and because of the COVID-19 pandemic during the preceding two years.

10. PARTICULARS OF REFUND

The Plaintiffs claim a combined refund of UGX 1,004,020,000. Payment receipts for the 1st Plaintiff for 2001–2005 and 2006–2010 are Attached Hereto and Marked collectively as Annexures P1 and P2 respectively; receipts for the 2nd Plaintiff for those periods are Attached Hereto and Marked collectively as Annexures AA1 and AA2 respectively. The amount attributable to each Plaintiff and each period is [to be reconciled against the receipts and account].'''),
 ('Notice and relief', '''11. The Defendant's conduct was high-handed, wanton and actuated by bad faith, for which the Plaintiffs claim exemplary and punitive damages.

12. The Defendant was served with notice of intention to sue but ignored it.

13. The cause of action arose in Kampala within the jurisdiction of this Honourable Court.

WHEREFORE the Plaintiffs pray for:

(a) Recovery of UGX 1,004,020,000 in rates, fees, charges and levies collected as outdoor advertising fees.
(b) A permanent injunction restraining the Defendant, its officers, agents or third parties from unlawfully levying, charging, collecting or receiving outdoor advertising fees from the Plaintiffs.
(c) General damages for loss and inconvenience.
(d) Exemplary or punitive damages.
(e) Interest at 25% per annum on the refund from 2011 until payment in full, and interest at 25% on general and exemplary or punitive damages from judgment until payment in full.
(f) Costs of the suit and any other relief the Court deems fit.

DATED at [place] this [day] of [month], 2022.

____________________________
COUNSEL FOR THE PLAINTIFFS

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]'''),
 ('Summary of evidence', '''THE REPUBLIC OF UGANDA
IN THE HIGH COURT OF UGANDA AT [COURT STATION]
(CIVIL DIVISION)
CIVIL SUIT NO. [NUMBER] OF 2022

1. XXXX LIMITED
2. YYYY LIMITED .......................... PLAINTIFFS
VERSUS
ZZZZ AUTHORITY ........................... DEFENDANT

SUMMARY OF EVIDENCE

The Plaintiffs shall adduce evidence that the Defendant acted unlawfully, illegally and ultra vires when it levied, charged, collected and received outdoor advertising rates and fees from the Plaintiffs without legal authority.

LIST OF WITNESSES
1. [Plaintiffs' witness].
2. Any other witness with leave of Court.

LIST OF DOCUMENTS
1. Attachments to the plaint.
2. Any other document with leave of Court.

LIST OF AUTHORITIES
1. The Constitution of the Republic of Uganda.
2. The Civil Procedure Act.
3. The Civil Procedure Rules.
4. The legislation governing the Defendant and its amendments.
5. The judgment concerning outdoor advertising fees.
6. Any other authority with leave of Court.

DATED at [place] this [day] of [month], 2022.

____________________________
COUNSEL FOR THE PLAINTIFFS''')]
