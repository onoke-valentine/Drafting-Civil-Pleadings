"""Drafting structure informed by a private employment-related libel plaint."""
SECTIONS = [
 ('Caption', 'THE REPUBLIC OF UGANDA\nIN {{court}}\nCIVIL SUIT NO. {{case number}}\n\n{{plaintiff}} ................ PLAINTIFF\nVERSUS\n{{defendants}} ................ DEFENDANTS\n\nPLAINT', 'Identify the correct court and each party; verify the court’s jurisdiction.'),
 ('Parties and claim', '1. The Plaintiff is {{plaintiff description}}. The address for service is {{service address}}.\n\n2. The Defendants are {{defendant descriptions}}. Service will be effected as follows: {{defendant service}}.\n\n3. The Plaintiff claims {{claim}}.', 'State each party’s capacity, correct identity, service particulars and the nature of the claim.'),
 ('Employment background', '4. The facts constituting the cause of action are:\n\n(a) {{employment history}}.\n(b) {{resignation and new position}}.\n(c) {{relevant vetting or reference process}}.', 'Identify the dates and relevant roles; do not assume that a regulatory vetting requirement applies without verification.'),
 ('Publication and meaning', '5. {{publication circumstances}}.\n\n6. The words complained of are {{words complained of}}. The words refer to the Plaintiff and mean {{alleged meaning}}.\n\n7. The recipients and manner of publication were {{recipients and manner}}.\n\n8. The words were false and defamatory because {{falsity and defamatory basis}}. The particulars relied on are {{particulars}}.', 'Plead the actual words where ascertainable, who published them, to whom, when and how; explain identification and meaning. Investigate the source and avoid inventing quotations or malice. Consider applicable privilege and other defences.'),
 ('Causation, loss and notice', '9. {{causation and reputational harm}}.\n\n10. The Plaintiff claims special damages of {{special damages and calculation}}.\n\n11. Relevant notice or demand is {{notice details}}.\n\n12. The facts establishing jurisdiction are {{jurisdiction}}.', 'Distinguish alleged publication, regulator or employer decisions and proven loss. Particularise and substantiate each item, period, assumptions and mitigation; future income is not automatically recoverable as special damages. Verify notice, limitation and jurisdiction.'),
 ('Prayer and close', 'WHEREFORE the Plaintiff prays for:\n\n(a) {{declarations}}.\n(b) {{special damages}}.\n(c) {{other damages}}.\n(d) {{injunction or other orders}}.\n(e) {{interest and costs}}.\n\nDATED at {{place and date}}.\n\n____________________________\nCOUNSEL FOR THE PLAINTIFF\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Specify each remedy with a verified legal and factual basis; consider proportionality, available remedies, proper interest and procedural requirements.')]

# Allegations adapted from the source; names and direct identifiers are withheld.
EXAMPLE = [
 ('Caption', '''THE REPUBLIC OF UGANDA
IN THE HIGH COURT OF UGANDA AT [COURT STATION]
(CIVIL DIVISION)
CIVIL SUIT NO. [NUMBER] OF [YEAR]

XXXX ................................ PLAINTIFF
VERSUS
YYYY BANK LTD AND ZZZZ ............. DEFENDANTS

PLAINT'''),
 ('Parties and claim', '''1. The Plaintiff is an adult Ugandan. Her address for service is c/o MMMM Advocates, [address withheld].

2. The first Defendant is a bank. The second Defendant is its managing director. The Plaintiff's advocates undertake to effect service.

3. The Plaintiff claims that written statements communicated about her in an employment vetting process were defamatory, and seeks declarations, special and other damages, an injunction, an apology and recommendation, interest and costs.'''),
 ('Employment background', '''4. The facts constituting the cause of action arose as follows:

(a) She was employed by the first Defendant as head of compliance from 2016 until her resignation in 2021, after accepting a position with another bank. Copies of the appointment, confirmation, resignation and new appointment letters are attached hereto and marked Annexures A, B, C and D respectively.
(b) She had a banking career spanning over 17 years, had previously been vetted for her role and had no disciplinary issues or involvement in fraud or illegality. A copy of the vetting letter is attached hereto and marked Annexure E.
(c) She received A and B+ appraisals and promotions in September 2018 and October 2021. She developed and implemented compliance management and monitoring platforms, improved audit ratings from unsatisfactory to above average and ensured compliance with legal requirements. Copies of the promotion letter and memorandum are attached hereto and marked Annexures F and G respectively.
(d) Upon receiving the new offer, the Plaintiff informed the second Defendant and handed in her resignation. The second Defendant sent an email stating that the Plaintiff had accepted a transfer, whereas she had not. Copies of the email trail are attached hereto and marked Annexure H.
(e) Banking staff at head-of-department level and above must be vetted by the regulator as fit and proper for their positions, and the regulator relied on the information supplied by the former employer.'''),
 ('Publication and alleged harm', '''5. After the Plaintiff took up her new role, the Defendants gave the regulator an adverse report containing false statements about her departure and workplace relationships. Copies of the relevant communications are attached hereto and collectively marked Annexures I and J.

PARTICULARS OF MALICE AND DEFAMATION / LIBEL

(a) Stating that the Plaintiff was not fit and proper for the position of Head of Compliance, despite having promoted her.
(b) Falsely alleging that the Plaintiff had a "bad exit from [first Defendant bank]".
(c) Falsely alleging that the Plaintiff had "bad relationships in the bank".

6. As a result of the Defendants' malicious and false accusations, the Plaintiff was not vetted for the new role and lost her employment. The accusations caused embarrassment and damaged her reputation. A copy of the email trail is attached hereto and marked Annexure K.

7. The Plaintiff claims special damages for loss of income from the new employment, calculated as follows:

(a) Annual salary: UGX 90,000,000.
(b) Annual leave allowance, 12% of gross: UGX 10,800,000.
(c) Annual thirteenth cheque: UGX 7,500,000.
(d) Annual medical benefit: UGX 7,200,000.
(e) Annual employer contribution to provident fund, 5% of gross: UGX 4,500,000.
(f) Annual bonus, assuming 5% of gross: UGX 4,500,000.
(g) Annual airtime and data at UGX 230,000 per month: UGX 2,760,000.

TOTAL ANNUAL: [amount to be verified].
CLAIMED TOTAL TO RETIREMENT, 18 YEARS: UGX 2,452,680,000.

8. Notice of intention to sue was communicated to the Defendants. A copy is attached hereto and marked Annexure L. The cause of action arose within the jurisdiction of this Honourable Court.'''),
 ('Prayer and close', '''WHEREFORE the Plaintiff prays for:
(a) Declarations concerning the alleged defamatory communications and loss of employment.
(b) Special damages of UGX 2,452,680,000.
(c) An injunction against further publication and an order for an apology and recommendation.
(d) General, aggravated, exemplary and punitive damages.
(e) Interest, costs and any other appropriate relief.

DATED at [place] this [day] of [month], [year].

____________________________
COUNSEL FOR THE PLAINTIFF

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]''')]
