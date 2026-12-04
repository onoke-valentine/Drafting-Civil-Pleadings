"""Plaint and evidence summary concerning an unimplemented staff tribunal ruling."""

SECTIONS = [
 ('Caption', 'THE REPUBLIC OF UGANDA\nIN {{court}}\nCIVIL SUIT NO. {{case number}}\n\n{{plaintiff}} .................... PLAINTIFF\nVERSUS\n{{defendant}} .................... DEFENDANT\n\nPLAINT', 'Identify the court, parties and proceeding.'),
 ('Parties and claim', '1. The Plaintiff is {{plaintiff details}}. The address for service is {{service address}}.\n\n2. The Defendant is {{defendant details}}. {{service on defendant}}.\n\n3. The Plaintiff claims {{claim}}.', 'Identify the parties, capacities, address and relief.'),
 ('Facts', '4. The facts constituting the cause of action are:\n\n(a) {{employment and appointment}}. {{appointment annexure}}.\n\n(b) {{applications and interviews}}.\n\n(c) {{staff appeal}}. {{ruling annexure}}.\n\n(d) {{implementation and salaries}}. {{salary annexure}}.\n\n(e) {{financial loss and social security}}.', 'Plead the employment history, ruling, implementation, salary comparison and supporting records accurately.'),
 ('Notice and jurisdiction', '5. {{other loss}}.\n\n6. {{notice}}. {{notice annexure}}.\n\n7. {{jurisdiction}}.', 'Plead loss, notice and the facts supporting jurisdiction.'),
 ('Prayer', 'WHEREFORE the Plaintiff prays for:\n\n(a) {{declaration and appointment relief}}.\n(b) {{salary and arrears}}.\n(c) {{damages}}.\n(d) {{interest}}.\n(e) {{costs and other relief}}.\n\nDATED at {{place and date}}.\n\n____________________________\nCOUNSEL FOR THE PLAINTIFF\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Reconcile arrears and contributions, avoid double counting and verify the proper forum, remedies and current law.'),
 ('Summary of evidence', 'SUMMARY OF EVIDENCE\n\n{{summary of evidence}}\n\nLIST OF WITNESSES\n{{witnesses}}\n\nLIST OF DOCUMENTS\n{{documents}}\n\nLIST OF AUTHORITIES\n{{authorities}}\n\nDATED at {{place and date}}.\n\n____________________________\nCOUNSEL FOR THE PLAINTIFF', 'List evidence and authorities to be relied on, subject to applicable disclosure rules.')]

EXAMPLE = [
 ('Caption', '''THE REPUBLIC OF UGANDA
IN THE HIGH COURT OF UGANDA AT [COURT STATION]
(CIVIL DIVISION)
CIVIL SUIT NO. [NUMBER] OF 2022

XXXX .................................... PLAINTIFF
VERSUS
YYYY UNIVERSITY ......................... DEFENDANT

PLAINT'''),
 ('Parties and claim', '''1. The Plaintiff is an adult Ugandan of sound mind. His address for service is c/o MMMM Advocates, [address withheld].

2. The Defendant is a body corporate capable of being sued. The Plaintiff's advocates undertake to effect service of court process on the Defendant.

3. The Plaintiff claims a declaration that he is a Principal Registrar effective 5 June 2018, payment of that salary from that date, salary differences and social security arrears, general damages, interest and costs.'''),
 ('Facts', '''4. The facts constituting the cause of action are as follows:

(a) Since 2011 the Plaintiff has served as an administrative assistant and acting registrar at a college of the Defendant. A copy of the appointment letter is Attached Hereto and Marked Annexure A.

(b) In 2018, following an internal advertisement, the Plaintiff applied for and was shortlisted for the positions of Principal Registrar and Senior Assistant Registrar. He attended both interviews but was not appointed to either position.

(c) Being dissatisfied with the manner in which he was treated, the Plaintiff appealed to the Defendant's Staff Appeals Tribunal. On 17 August 2021 the Tribunal ordered the Defendant's Appointments Board to appoint the Plaintiff as Principal Registrar effective 5 June 2018. A copy of the ruling is Attached Hereto and Marked Annexure B.

(d) The Defendant did not appeal the ruling and it has not been set aside. The Defendant has not complied with it. The Plaintiff still earns UGX 5,581,170 as a Senior Administrative Assistant instead of UGX 7,750,371 for a Principal Registrar. A copy of the salary scale is Attached Hereto and Marked Annexure C.

(e) The Plaintiff claims salary differences and social security fund arrears of UGX 4,678,421. The calculation records UGX 103,729,876 as a total; the salary difference and the treatment of the contribution component are to be reconciled.'''),
 ('Notice and jurisdiction', '''5. The Plaintiff has suffered financial loss and academic stress as a result of the Defendant's non-compliance and seeks general damages.

6. Notice of intention to sue was served on the Defendant but was ignored. A copy is Attached Hereto and Marked Annexure D.

7. The cause of action arose within the jurisdiction of this Honourable Court.'''),
 ('Prayer', '''WHEREFORE the Plaintiff prays for judgment against the Defendant for:

(a) A declaration that he is a Principal Registrar of the Defendant effective 5 June 2018.
(b) An order for payment of a Principal Registrar's salary effective 5 June 2018.
(c) Payment of the salary difference of [amount to be reconciled] and social security fund arrears of UGX 4,678,421, subject to reconciliation.
(d) General damages.
(e) Interest on the salary difference and social security arrears at 20% per annum from 5 June 2018 to date, and interest on general damages at court rate from judgment.
(f) Costs of the suit.

DATED at [place] this [day] of [month], 2022.

____________________________
COUNSEL FOR THE PLAINTIFF

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]'''),
 ('Summary of evidence', '''THE REPUBLIC OF UGANDA
IN THE HIGH COURT OF UGANDA AT [COURT STATION]
(CIVIL DIVISION)
CIVIL SUIT NO. [NUMBER] OF 2022

XXXX .................................... PLAINTIFF
VERSUS
YYYY UNIVERSITY ......................... DEFENDANT

SUMMARY OF EVIDENCE

On 17 August 2021 the Defendant's Staff Appeals Tribunal ordered that the Plaintiff be appointed with effect from 5 June 2018. The order has not been complied with. The Plaintiff continues to earn UGX 5,581,170 instead of UGX 7,750,371 as a Principal Registrar. The Plaintiff has suffered financial loss and academic stress.

LIST OF WITNESSES
1. The Plaintiff.

LIST OF DOCUMENTS
1. Appointment letter.
2. Salary scale.
3. Staff Appeals Tribunal ruling.
4. Notice of intention to sue.

LIST OF AUTHORITIES
1. The Universities and Other Tertiary Institutions Act.
2. The Evidence Act.
3. The Civil Procedure Rules.
4. Case law.

DATED at [place] this [day] of [month], 2022.

____________________________
COUNSEL FOR THE PLAINTIFF''')]
