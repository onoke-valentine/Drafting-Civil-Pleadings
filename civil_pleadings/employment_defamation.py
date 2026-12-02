"""Drafting structure informed by a private employment-related libel plaint."""
SECTIONS = [
 ('Caption', 'THE REPUBLIC OF UGANDA\nIN {{court}}\nCIVIL SUIT NO. {{case number}}\n\n{{plaintiff}} ................ PLAINTIFF\nVERSUS\n{{defendants}} ................ DEFENDANTS\n\nPLAINT', 'Identify the correct court and each party; verify the court’s jurisdiction.'),
 ('Parties and claim', '1. The Plaintiff is {{plaintiff description}}. The address for service is {{service address}}.\n\n2. The Defendants are {{defendant descriptions}}. Service will be effected as follows: {{defendant service}}.\n\n3. The Plaintiff claims {{claim}}.', 'State each party’s capacity, correct identity, service particulars and the nature of the claim.'),
 ('Employment background', '4. The facts constituting the cause of action are:\n\n(a) {{employment history}}.\n(b) {{resignation and new position}}.\n(c) {{relevant vetting or reference process}}.', 'Identify the dates and relevant roles; do not assume that a regulatory vetting requirement applies without verification.'),
 ('Publication and meaning', '5. The Plaintiff alleges that {{publication circumstances}}.\n\n6. The words complained of are {{words complained of}}. The Plaintiff says they refer to the Plaintiff and mean {{alleged meaning}}.\n\n7. The recipients and manner of publication were {{recipients and manner}}.\n\n8. The Plaintiff alleges that the words were false and defamatory because {{falsity and defamatory basis}}. The particulars relied on are {{particulars}}.', 'Plead the actual words where ascertainable, who published them, to whom, when and how; explain identification and meaning. Investigate the source and avoid inventing quotations or malice. Consider applicable privilege and other defences.'),
 ('Causation, loss and notice', '9. The Plaintiff alleges {{causation and reputational harm}}.\n\n10. The Plaintiff claims special damages of {{special damages and calculation}}.\n\n11. Relevant notice or demand is {{notice details}}.\n\n12. The facts establishing jurisdiction are {{jurisdiction}}.', 'Distinguish alleged publication, regulator or employer decisions and proven loss. Particularise and substantiate each item, period, assumptions and mitigation; future income is not automatically recoverable as special damages. Verify notice, limitation and jurisdiction.'),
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
 ('Employment background', '''4. The Plaintiff alleges that:

(a) She was employed by the first Defendant as head of compliance from 2016 until her resignation in 2021, after accepting a position with another bank. The source refers to appointment, confirmation, resignation and new appointment documents as Annexures A, B, C and D.
(b) She had an established banking career, had previously been vetted for her role and had no disciplinary issues or involvement in fraud or illegality. A prior vetting letter is referred to as Annexure E.
(c) She received favourable appraisals and promotions and contributed to the bank's compliance systems and audit performance. Promotion documents are referred to as Annexures F and G.
(d) She alleges that she gave notice and informed the second Defendant of the new offer. She says that he instead circulated an email indicating that she had agreed to a transfer, which she disputes. The source refers to email correspondence as Annexure H.
(e) She says that senior banking appointments are subject to regulatory vetting and that the regulator relied on the former employer's report. The exact regulatory requirements and the basis for that allegation require independent verification.'''),
 ('Publication and alleged harm', '''5. The Plaintiff alleges that after she took up the new role, the Defendants gave the regulator an adverse report containing false statements about her departure and workplace relationships. Communications are referred to as Annexures I and J. The precise words, recipients and publication must be checked against the underlying records; this summary is not a quotation.

6. The Plaintiff alleges that the adverse report resulted in her not being vetted for the new role and losing that employment. The source refers to an email trail as Annexure K. It also alleges malice and reputational harm. These are allegations, not findings.

7. The Plaintiff claims loss of income from the new employment. The source calculates annual salary and allowances at UGX 136,260,000, multiplied by 18 years to give UGX 2,452,680,000. It includes assumptions about future salary, benefits and bonus; classification, causation, duration, mitigation and proof require legal and evidential review.

8. The Plaintiff says notice of intention to sue was communicated; the source refers to Annexure L. The cause of action is said to have arisen within the jurisdiction of the court.'''),
 ('Prayer and close', '''WHEREFORE the Plaintiff prays for:
(a) Declarations concerning the alleged defamatory communications and loss of employment.
(b) Special damages of UGX 2,452,680,000 as pleaded, subject to proof and review.
(c) An injunction against further publication and an order for an apology and recommendation.
(d) General, aggravated, exemplary and punitive damages.
(e) Interest, costs and any other appropriate relief.

DATED at [place] this [day] of [month], [year].

____________________________
COUNSEL FOR THE PLAINTIFF

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]''')]
