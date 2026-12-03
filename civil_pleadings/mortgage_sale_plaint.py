"""Plaint challenging a proposed sale of mortgaged property."""

SECTIONS = [
 ('Caption', 'THE REPUBLIC OF UGANDA\nIN {{court}}\nCIVIL SUIT NO. {{case number}}\n\n{{plaintiff}} ................ PLAINTIFF\nVERSUS\n{{defendant}} ................ DEFENDANT\n\nPLAINT', 'Match the case caption and identify the court and parties.'),
 ('Parties and claim', '1. The Plaintiff is {{plaintiff details}} and the address for service is {{plaintiff service}}.\n\n2. The Defendant is {{defendant details}}. {{defendant service}}.\n\n3. The Plaintiff claims {{claim}}.', 'Verify the parties, legal capacities, service and relief.'),
 ('Facility and security', '4. {{loan offer and terms}}. {{loan annexure}}.\n\n5. {{security description and interest}}.\n\n6. {{payments and account}}. {{payment annexures}}.', 'Identify the facility and security, payments and account position. Check the mortgage, ownership, notices and all calculations; protect identifiers as appropriate.'),
 ('Proposed sale and notice', '7. {{proposed sale and advertisement}}. {{advertisement annexure}}.\n\n8. {{notice and service allegations}}.\n\n9. {{disputed balance and redemption}}.\n\n10. {{anticipated loss}}.', 'Plead material facts concerning the proposed sale, notices, service, disputed debt and redemption. Check the mortgage instrument, correspondence and current law; a dispute alone does not establish a defective sale.'),
 ('Jurisdiction and relief', '11. {{jurisdiction}}.\n\n12. {{notice before action}}.\n\nWHEREFORE the Plaintiff prays for:\n\n(a) {{declaration}}.\n(b) {{injunction or other relief}}.\n(c) {{damages}}.\n(d) {{costs and interest}}.\n(e) {{further relief}}.\n\nDATED at {{place and date}}.\n\n____________________________\nCOUNSEL FOR THE PLAINTIFF\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Verify jurisdiction, the factual and legal basis for each remedy and whether interim relief requires a separate application. Identify other parties whose interests may be affected.')]

EXAMPLE = [
 ('Caption', '''THE REPUBLIC OF UGANDA
IN THE CHIEF MAGISTRATE'S COURT AT [COURT STATION]
CIVIL SUIT NO. [NUMBER] OF [YEAR]

XXXX ................................ PLAINTIFF
VERSUS
YYYY FINANCIAL INSTITUTION LTD ....... DEFENDANT

PLAINT'''),
 ('Parties and claim', '''1. The Plaintiff is an adult Ugandan of sound mind whose address for service is c/o MMMM Advocates, [address withheld].

2. The Defendant is a microfinance institution. The Plaintiff's counsel undertakes to effect service of court process on the Defendant.

3. The Plaintiff claims a declaration that the intended sale of the suit property is illegal and has not been preceded by statutory notice.'''),
 ('Facts', '''4. On 18 August 2016 the Defendant offered the Plaintiff a loan of UGX 18,000,000. The security for the loan was land in Wakiso District. A copy of the loan offer is attached hereto and marked Annexure A.

5. The Defendant has advertised the suit land for sale. A copy of the advertisement is attached hereto and marked Annexure B.

6. The advertisement and intended sale were not preceded by statutory notice or any notice to the Plaintiff.

7. The outstanding loan has been significantly reduced and is not UGX 20,150,000 as claimed by the Defendant. The relevant account document is attached hereto and marked Annexure D.

8. The Plaintiff obtained UGX 18,000,000 and has paid more than UGX 14,000,000 towards the loan. The relevant payment document is attached hereto and marked Annexure C.

9. The Plaintiff is entitled to an opportunity to redeem the property pledged as security.

10. The Plaintiff stands to suffer immense damage if the Defendant proceeds with the intended sale.

11. The cause of action arose within the jurisdiction of this Honourable Court.

12. Notice before action was issued and ignored.'''),
 ('Prayer and close', '''WHEREFORE the Plaintiff prays for judgment against the Defendant for:

(a) A declaration that the intended sale is premature and illegal.
(b) A permanent injunction prohibiting sale of the suit property.
(c) General damages.
(d) Costs of the suit.
(e) Interest on the damages and costs.
(f) Any other remedy this Honourable Court deems necessary.

DATED at [place] this [day] of [month], [year].

____________________________
COUNSEL FOR THE PLAINTIFF

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]''')]
