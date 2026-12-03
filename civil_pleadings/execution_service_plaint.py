"""Plaint seeking return of a payment for execution services."""

SECTIONS = [
 ('Caption', 'THE REPUBLIC OF UGANDA\nIN {{court}}\nCIVIL SUIT NO. {{case number}}\n\n{{plaintiff}} ................ PLAINTIFF\nVERSUS\n{{defendant}} ................ DEFENDANT\n\nPLAINT', 'Use the correct court and suit caption and identify each party.'),
 ('Parties and claim', '1. The Plaintiff is {{plaintiff details}}. The address for service is {{service address}}.\n\n2. The Defendant is {{defendant details}}. {{defendant service}}.\n\n3. The Plaintiff claims {{claim}}.', 'Verify the identity and legal capacity of every party and the basis of each remedy.'),
 ('Instructions and payment', '4. The facts constituting the cause of action are:\n\n(a) {{instructions and existing judgment}}.\n(b) {{payment and receipt}}.\n(c) {{agreement and refund terms}}.', 'Set out the instructions, the basis for execution, payment and the agreed terms. Identify actual records without assuming their contents.'),
 ('Performance and demand', '(d) {{warrant and initial steps}}.\n(e) {{renewal and subsequent steps}}.\n(f) {{demands and response}}.\n\n5. {{loss and breach}}.\n\n6. {{notice and jurisdiction}}.', 'Distinguish the acts of each party, court and officer. Verify the warrant, expiry, renewal, demand and the factual basis for breach, loss and jurisdiction.'),
 ('Prayer and close', 'WHEREFORE the Plaintiff prays for:\n\n(a) {{principal relief}}.\n(b) {{damages}}.\n(c) {{interest and costs}}.\n(d) {{other relief}}.\n\nDATED at {{place and date}}.\n\n____________________________\nCOUNSEL FOR THE PLAINTIFF\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Verify the proper form and legal basis of each remedy, including damages and interest. Do not assume the service provider guaranteed an execution outcome.')]

EXAMPLE = [
 ('Caption', '''THE REPUBLIC OF UGANDA
IN THE CHIEF MAGISTRATE'S COURT AT [COURT STATION]
CIVIL SUIT NO. [NUMBER] OF [YEAR]

XXXX ................................ PLAINTIFF
VERSUS
YYYY AUCTIONEERS & COURT BAILIFFS .... DEFENDANT

PLAINT'''),
 ('Parties and claim', '''1. The Plaintiff is an adult of sound mind whose address for service is c/o MMMM Advocates, [address withheld].

2. The Defendant carries on business as auctioneers and court bailiffs. The Plaintiff's advocates undertake to effect service of court process upon the Defendant.

3. The Plaintiff's claim against the Defendant is for recovery of UGX 150,000, damages and costs of the suit.'''),
 ('Facts', '''4. The facts constituting the Plaintiff's cause of action are as follows:

(a) On 13 December 2021 the Plaintiff went to the Defendant's office and met its representatives. He agreed with them that they would execute a judgment in a small claim by arresting the judgment debtor.

(b) The Defendant received UGX 150,000 from the Plaintiff as facilitation and issued him a receipt.

(c) The parties agreed that the money would be refunded if the Defendant did not accomplish the work. They also agreed that, upon arrest of the debtor, the money would be refunded to the Plaintiff and the debtor would pay the bill.

(d) On 24 December 2021 the Defendant informed the Plaintiff that a warrant had been obtained which would expire on 31 December 2021. The Defendant did not arrest the debtor under that warrant.

(e) At the beginning of January 2022 the Plaintiff asked the Defendant to renew the warrant. The Defendant promised to do so but did not renew it.

(f) On 7 February 2022 the Plaintiff applied for renewal of the warrant in the name of a police officer. During that period the debtor had moved away.

(g) On 7 March 2022 the Plaintiff asked the Defendant to renew the warrant. The Defendant responded that the warrant had already been renewed, which was untrue.

(h) The Plaintiff has given the Defendant time to act on his instructions, but the Defendant has failed to do so. The Plaintiff has demanded a refund on several occasions, but the Defendant has refused to refund the money.

5. Notice of intention to sue was communicated to the Defendant, which ignored it.

6. The cause of action arose within the jurisdiction of this Honourable Court.'''),
 ('Prayer and close', '''WHEREFORE the Plaintiff prays for judgment against the Defendant for:

(a) An order for payment of UGX 150,000.
(b) General and punitive damages.
(c) Interest and costs of the suit.

DATED at [place] this [day] of [month], [year].

____________________________
COUNSEL FOR THE PLAINTIFF

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]''')]
