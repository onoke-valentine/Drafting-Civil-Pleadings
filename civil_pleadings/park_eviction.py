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

EXAMPLE = [
 ('Caption', '''THE REPUBLIC OF UGANDA
IN THE HIGH COURT OF UGANDA AT [COURT STATION]
(CIVIL DIVISION)
CIVIL SUIT NO. [NUMBER] OF 2022

XXXX ASSOCIATION LTD ................ PLAINTIFF
VERSUS
YYYY MUNICIPAL COUNCIL ............ DEFENDANT

PLAINT'''),
 ('Parties and claim', '''1. The Plaintiff is a body corporate registered under the laws of Uganda with capacity to sue and be sued. Its address for service is c/o MMMM Advocates, [address withheld].

2. The Defendant is a corporate body with capacity to sue and be sued. The Plaintiff's advocates undertake to effect service of court process upon it.

3. The Plaintiff claims unlawful eviction and seeks declarations that the Defendant is unlawfully evicting the Plaintiff from its taxi park premises and that its actions are illegal, an order cancelling the eviction, special damages, general damages and costs.'''),
 ('Facts', '''4. The facts constituting the cause of action are:

(a) The Plaintiff was incorporated in 2011 as a company limited by guarantee, with the main objective of carrying out business as a group by establishing good relationships among drivers, taxi owners and conductors within and outside taxi parks.
(b) The Plaintiff has managed the operation of the existing taxi stage since 2011 with the knowledge of the authorities. Copies of the tender and receipts are attached as Annexures A1 and A2 respectively.
(c) On 30 March 2022 the Plaintiff was served with an invitation to a meeting concerning commencement of operations at a new taxi park. The letter is attached as Annexure B.
(d) At the meeting the Defendant informed the Plaintiff that it was to vacate its premises for the new taxi park by 5 April 2022.
(e) The Plaintiff says it was not given an opportunity to express its views about vacating; instead, oral directives for eviction were issued contrary to the meeting's agenda.
(f) The Defendant claims ownership of land where the new taxi park was established. The Plaintiff alleges that it is registered instead in the name of ZZZZ Ltd and is subject to registered mortgages. Property and lender identifiers are withheld.
(g) The Plaintiff asked about the agreement between the Defendant and ZZZZ Ltd, but the Defendant failed to produce documents concerning their relationship.
(h) The Defendant has failed to submit documentation approving the designated new taxi park.
(i) The Plaintiff alleges that heavy power lines surrounding and crossing the new premises make it hazardous to users.
(j) By letter dated 4 April 2022 the Plaintiff requested the town clerk and mayor to hold a consultative stakeholders' meeting to reach a mutual agreement, but received no response. The letter is attached as Annexure C.

5. The Plaintiff alleges that unless restrained, the Defendant will proceed with the eviction, injuring the Plaintiff's reputation and finances.

6. The Plaintiff claims UGX 200,000,000 as special damages for money it had been receiving from the old taxi park premises.

7. The cause of action arose within the jurisdiction of this Honourable Court.

8. Notice of intention to sue was communicated to the Defendant but ignored.'''),
 ('Prayer and close', '''WHEREFORE the Plaintiff prays for:
(a) A declaration that the Defendant is unlawfully evicting the Plaintiff from its taxi park premises.
(b) A declaration that the Defendant's actions are illegal.
(c) An order cancelling the eviction.
(d) Special damages of UGX 200,000,000.
(e) General damages.
(f) Costs of the suit.

DATED at [place] this [day] of [month], 2022.

____________________________
COUNSEL FOR THE PLAINTIFF

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]''')]
