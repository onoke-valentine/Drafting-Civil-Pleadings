"""Source-informed structure for a utility billing and detention dispute."""
SECTIONS = [
 ('Caption', 'THE REPUBLIC OF UGANDA\nIN {{court}}\nCIVIL SUIT NO. {{case number}}\n\n{{plaintiffs}} ................ PLAINTIFFS\nVERSUS\n{{defendants}} ................ DEFENDANTS\n\nPLAINT', 'Identify each plaintiff and defendant and verify the appropriate court.'),
 ('Parties and claim', '1. The Plaintiffs are {{plaintiff descriptions}}. Their address for service is {{service address}}.\n\n2. The Defendants are {{defendant descriptions}}. Service will be effected as follows: {{defendant service}}.\n\n3. The Plaintiffs claim {{claim}}.', 'State each party’s capacity, relationship to the premises or utility, and service particulars. Identify who claims which remedy against whom.'),
 ('Billing and payment', '4. The material facts are:\n\n(a) {{utility and premises background}}.\n(b) {{first demand and supporting bills}}.\n(c) {{first alleged detention and payment}}.\n(d) {{subsequent demand}}.\n(e) {{subsequent alleged detention and payment}}.', 'Give the chronological facts, individual actors, payment and account records, and the basis for disputing each bill. Differentiate a disputed demand from established fraud; plead fraud with specific factual particulars only where supported.'),
 ('Other alleged wrongs', '5. The Plaintiffs allege {{trespass particulars}}.\n\n6. The Plaintiff concerned alleges that {{defamation particulars}}.\n\n7. The basis upon which each Defendant is said to be liable is {{liability particulars}}.', 'If defamation is claimed, identify the actual words, language, translation if necessary, speaker, recipients, time, place and alleged meaning. For trespass and detention identify the conduct, persons, timing, duration and basis for each defendant’s liability. Do not invent details.'),
 ('Loss, notice and jurisdiction', '8. The Plaintiffs allege {{injury and loss}}.\n\n9. Particulars of special damages are {{special damages particulars}}.\n\n10. The position regarding notice is {{notice details}}.\n\n11. The facts establishing jurisdiction are {{jurisdiction}}.', 'Link each alleged loss to the claimant and act. Itemise and substantiate special damages, check payments and avoid double recovery. Verify notice requirements, limitation, jurisdiction and current law.'),
 ('Prayer and close', 'WHEREFORE the Plaintiffs pray for:\n\n(a) {{declarations}}.\n(b) {{compensation and damages}}.\n(c) {{injunction or other orders}}.\n(d) {{interest and costs}}.\n\nDATED at {{place and date}}.\n\n____________________________\nCOUNSEL FOR THE PLAINTIFFS\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Match each order to the claimant, defendant, facts and applicable law. Check whether interim relief requires a separate application; verify the basis for damages and interest.')]

EXAMPLE = [
 ('Caption', '''THE REPUBLIC OF UGANDA
IN THE CHIEF MAGISTRATE'S COURT AT [COURT STATION]
CIVIL SUIT NO. [NUMBER] OF [YEAR]

XXXX, YYYY AND ZZZZ ................. PLAINTIFFS
VERSUS
AAAA AND BBBB ...................... DEFENDANTS

PLAINT'''),
 ('Parties and claim', '''1. The Plaintiffs are adults. The first Plaintiff operates business premises and the second and third Plaintiffs are employees. Their address for service is c/o MMMM Advocates, [address withheld].

2. The first Defendant is an employee and manager of the second Defendant, a utility corporation. The Plaintiffs' advocates undertake to effect service.

3. The Plaintiffs claim compensation for alleged wrongful arrest and false imprisonment, defamation, trespass and disputed billing, together with special, punitive and exemplary damages, declarations, restraining orders and costs.'''),
 ('Billing and alleged detention', '''4. The facts constituting the cause of action are as follows:

(a) The first Plaintiff employed the second and third Plaintiffs as managers at business premises supplied by the second Defendant.
(b) In 2018 the first Defendant demanded UGX 18,000,000 for a water bill from the second Plaintiff and threatened arrest. The first Defendant arrested the second Plaintiff and took him to an unknown location. The first Plaintiff paid the amount into the second Defendant's account.
(c) In 2022 the first Defendant came to the premises with other personnel and demanded UGX 10,000,000 from the third Plaintiff for a water bill. The first Defendant arrested the third Plaintiff and took her away without justification. The first Plaintiff paid UGX 10,000,000 into the second Defendant's account.
(d) The Defendants fraudulently billed the first Plaintiff by demanding payment without bills, threatening employees with arrest, arresting employees and demanding payment into the second Defendant's account, thereby causing fear among the employees.'''),
 ('Other allegations and loss', '''5. On the same day, the first Defendant, in the presence of tenants, cleaners and members of the public, uttered words in a local language referring to the first Plaintiff. The words, in their natural meaning or by innuendo, portrayed him as dishonest, a thief and a fraudster who stole water, thereby damaging his standing and goodwill.

6. The first Defendant entered his office and attempted to arrest him. The Defendants' actions caused embarrassment, anxiety and other loss, including loss of business and income.

7. The first Plaintiff claims special damages as follows:
(a) Cost of broken door: UGX 2,300,000.
(b) Cost of destroyed furniture: UGX 2,700,000.

8. In the circumstances, it was not practicable to serve notice of intention to sue. The causes of action arose within the jurisdiction of this Honourable Court.'''),
 ('Prayer and close', '''WHEREFORE the Plaintiffs pray for:
(a) UGX 10,000,000 each for the second and third Plaintiffs for alleged wrongful arrest and false imprisonment.
(b) UGX 20,000,000 for the first Plaintiff for alleged defamation.
(c) A declaration of trespass and a declaration concerning the disputed bills.
(d) Special damages as particularised; a restraining order; punitive and exemplary damages; and costs.

DATED at [place] this [day] of [month], [year].

____________________________
COUNSEL FOR THE PLAINTIFFS

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]''')]
