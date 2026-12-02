"""Anonymised illustration adapted from a private OCR-extracted plaint."""
SECTIONS = [
 ('Caption', 'THE REPUBLIC OF UGANDA\nIN {{court}}\n(CIVIL DIVISION)\nCIVIL SUIT NO. {{case number}}\n\n{{plaintiff}} ........................ PLAINTIFF\nVERSUS\n{{defendant}} ........................ DEFENDANT\n\nPLAINT', 'Identify the proper court, case number and legal parties. Verify their capacities and whether other parties should be joined.'),
 ('Parties and claim', '1. The Plaintiff is {{plaintiff description}}. Its address for service is {{plaintiff service address}}.\n\n2. The Defendant is {{defendant description}}. Service will be effected at {{defendant service details}}.\n\n3. The Plaintiff claims {{claim}}.', 'Describe the parties and state the relief claimed. Check standing, the correct public authority and service requirements.'),
 ('Operation and notice', '4. The material facts constituting the cause of action are:\n\n(a) {{association and purpose}}.\n(b) {{management and contractual history}}.\n(c) {{meeting invitation}}.\n(d) {{relocation directive}}.\n\n{{supporting records}}.', 'Identify the source and term of any right to operate, the notices and meeting, and the authority said to have issued the directive. Check each annexure against the original.'),
 ('Consultation and site', '5. The Plaintiff alleges {{consultation complaint}}.\n\n6. The Plaintiff alleges {{ownership and documents}}.\n\n7. The Plaintiff alleges {{site safety concerns}}.\n\n8. The Plaintiff requested {{stakeholder meeting request}}. {{request annexure}}.', 'Separate allegations from established facts. Verify procedural fairness, ownership, approvals, safety concerns and correspondence using genuine records.'),
 ('Loss and jurisdiction', '9. The Plaintiff alleges {{threatened harm}}.\n\n10. The Plaintiff claims special damages of {{special damages and particulars}}.\n\n11. Notice or demand was {{notice details}}.\n\n12. The facts establishing jurisdiction are {{jurisdiction}}.', 'Particularise and substantiate special damages. Verify notice, jurisdiction, limitation and the procedural basis for any interim relief.'),
 ('Prayer and close', 'WHEREFORE the Plaintiff prays for:\n\n(a) {{declarations}}.\n(b) {{eviction relief}}.\n(c) {{special damages}}.\n(d) {{general damages}}.\n(e) {{costs and other relief}}.\n\nDATED at {{place and date}}.\n\n____________________________\nCOUNSEL FOR THE PLAINTIFF\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Specify the requested relief and verify its factual and legal basis. A request for urgent restraint may require a separate application under applicable rules.')]
EXAMPLE = [
 ('Caption', '''THE REPUBLIC OF UGANDA
IN THE HIGH COURT OF UGANDA AT [COURT STATION]
(CIVIL DIVISION)
CIVIL SUIT NO. [NUMBER] OF [YEAR]

XXXX ASSOCIATION LTD ................ PLAINTIFF
VERSUS
YYYY MUNICIPAL COUNCIL ............ DEFENDANT

PLAINT'''),
 ('Parties and claim', '''1. The Plaintiff is an incorporated body with capacity to sue and be sued. Its address for service is c/o MMMM Advocates, [address withheld].

2. The Defendant is a corporate body. The Plaintiff’s advocates undertake to effect service of court process.

3. The Plaintiff claims declarations and relief concerning an alleged unlawful eviction from a taxi park, together with special damages, general damages and costs.'''),
 ('Management and meeting', '''4. The Plaintiff alleges that:

(a) It was incorporated as a company limited by guarantee to promote cooperation among drivers, vehicle owners and conductors operating in and around taxi parks.
(b) It managed operations at the existing taxi stage with the knowledge of the relevant authorities. Tender documents and receipts are referred to as Annexures A1 and A2.
(c) The Defendant invited it to a meeting concerning the opening of a new taxi park. The invitation is referred to as Annexure B.
(d) At the meeting, the Defendant informed the Plaintiff that it should vacate the existing premises and move to the new park by a stated date. The Plaintiff alleges it was not given an opportunity to express its views and that oral eviction directions went beyond the meeting agenda.'''),
 ('Site and correspondence', '''5. The Plaintiff alleges that the Defendant claimed ownership of the proposed site, but that the land was registered in the name of a third party and was subject to registered mortgages. Land identifiers and third-party names are withheld.

6. The Plaintiff says it requested documents concerning the Defendant’s relationship with the third party and approval of the proposed site, but those documents were not provided.

7. The Plaintiff alleges that overhead power lines in and around the proposed park created a hazard for users.

8. The Plaintiff says it wrote to the relevant officials requesting a consultative meeting with stakeholders to reach a mutual resolution, but received no response. The letter is referred to as Annexure C.'''),
 ('Loss and relief', '''9. The Plaintiff alleges that the threatened eviction would injure its reputation and finances. It claims UGX 200,000,000 as special damages in relation to income from the existing premises. The calculation and proof of that sum must be verified.

10. The Plaintiff says the cause of action arose within this court’s jurisdiction and that notice of intention to sue was communicated but ignored.

WHEREFORE the Plaintiff prays for:
(a) Declarations that the alleged eviction and actions of the Defendant are unlawful.
(b) An order cancelling the eviction.
(c) UGX 200,000,000 as special damages, subject to particulars and proof.
(d) General damages.
(e) Costs.

DATED at [place] this [day] of [month], [year].

____________________________
COUNSEL FOR THE PLAINTIFF

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]''')]
