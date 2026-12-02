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
 ('Billing and alleged detention', '''4. The Plaintiffs allege the following facts:

(a) The first Plaintiff employed the second and third Plaintiffs as managers at business premises supplied by the second Defendant.
(b) In 2018 the first Defendant allegedly demanded UGX 18,000,000 for a water bill from the second Plaintiff and threatened arrest. The Plaintiffs allege that the second Plaintiff was taken to an unknown location and that the first Plaintiff paid the amount into the second Defendant's account.
(c) In 2022 the first Defendant allegedly came to the premises with other personnel and demanded UGX 10,000,000 from the third Plaintiff for a water bill. The Plaintiffs allege that the third Plaintiff was taken away without justification and that the first Plaintiff paid UGX 10,000,000 into the second Defendant's account.
(d) The Plaintiffs characterise the demands, threats and alleged detention as fraudulent billing. The bills, authority, payments, circumstances and any allegation of fraud must be verified and supported; a disputed bill alone does not establish fraud.'''),
 ('Other allegations and loss', '''5. The first Plaintiff alleges that the first Defendant made disparaging statements about him in a local language in the presence of tenants, cleaners and other members of the public. The source includes both the alleged words and a translation. The words, translation, publication and meaning must be verified from the original; no quotation is reproduced here.

6. The first Plaintiff also alleges that the first Defendant entered his office and attempted to arrest him. The Plaintiffs say the events caused embarrassment, anxiety and other loss, including alleged business losses.

7. The prayer particularises special damages of UGX 2,300,000 for a broken door and UGX 2,700,000 for damaged furniture. Each item and causation require proof.

8. The Plaintiffs say it was not practicable to serve notice of intention to sue and that the alleged causes of action arose within the court's jurisdiction. Check whether notice was legally required and whether the court has jurisdiction.'''),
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
