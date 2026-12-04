"""Plaint concerning alleged trespass to a tenant's shop and goods."""

SECTIONS = [
 ('Caption', 'THE REPUBLIC OF UGANDA\nIN {{court}}\nCIVIL SUIT NO. {{case number}}\n\n{{plaintiff}} .................... PLAINTIFF\nVERSUS\n{{defendants}} ................... DEFENDANTS\n\nPLAINT', 'Identify the court and parties.'),
 ('Parties and claim', '1. {{plaintiff details and service}}.\n\n2. {{defendant details and service}}.\n\n3. {{cause and relief}}.', 'Identify each party, the tenancy and the claims made.'),
 ('Facts', '4. The facts constituting the cause of action are:\n\n(a) {{goodwill and tenancy}}. {{tenancy annexures}}.\n\n(b) {{rent and arrears}}.\n\n(c) {{first entry and property}}. {{first photographs}}.\n\n(d) {{police report and later entry}}. {{correspondence annexures}}.\n\n(e) {{later removal and property}}. {{later photographs}}.\n\n(f) {{business and later occupation}}. {{business annexures}}.', 'Plead dates, possession, specific acts, goods, reports and the circumstances of the tenancy.'),
 ('Particulars', '5. PARTICULARS OF TRESPASS, CONVERSION AND DETINUE\n{{particulars}}\n\n6. PARTICULARS OF SPECIAL DAMAGE\n{{special damage and proof}}\n\n7. {{threats and further loss}}.', 'Distinguish return of goods from alternative value; particularise and prove each loss and avoid double recovery.'),
 ('Notice and relief', '8. {{notice}}.\n\n9. {{jurisdiction}}.\n\nWHEREFORE the Plaintiff prays for:\n\n(a) {{declarations}}.\n(b) {{return of goods or value}}.\n(c) {{documents and money}}.\n(d) {{damages}}.\n(e) {{interest and costs}}.\n(f) {{other relief}}.\n\nDATED at {{place and date}}.\n\n____________________________\nCOUNSEL FOR THE PLAINTIFF\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Verify lawful possession, ownership, value, limitation, interest, damages and procedure.')]

EXAMPLE = [
 ('Caption', '''THE REPUBLIC OF UGANDA
IN THE HIGH COURT OF UGANDA AT [COURT STATION]
(CIVIL DIVISION)
CIVIL SUIT NO. [NUMBER] OF 2022

XXXX .................................... PLAINTIFF
VERSUS
1. YYYY
2. ZZZZ ................................. DEFENDANTS

PLAINT'''),
 ('Parties and claim', '''1. The Plaintiff is an adult Ugandan of sound mind. His address for service is c/o MMMM Advocates, [address withheld].

2. The 1st and 2nd Defendants are adult Ugandans. The Plaintiff's advocates undertake to effect service of court process on them.

3. The Plaintiff's claim against the Defendants jointly and severally arises from trespass to his shop and goods, conversion and detinue of his merchandise and trade stock. He seeks declarations, return of goods or their value, recovery of documents and money, damages, interest and costs.'''),
 ('Facts', '''4. The facts constituting the cause of action are as follows:

(a) In 2016 the Plaintiff entered a landlord-tenant relationship with the 1st Defendant in respect of a shop in central Kampala after purchasing its goodwill for UGX 50,000,000. Copies of the sale agreement are Attached Hereto and Marked collectively as Annexure A.

(b) The Plaintiff occupied the shop under the 1st Defendant as landlord and paid monthly rent of UGX 3,000,000. Receipts were not provided as a matter of practice. Copies of trading licences issued in the Plaintiff's name for the premises are Attached Hereto and Marked Annexure B.

(c) The Plaintiff met his rent obligations until the COVID-19 lockdown closed arcade businesses and impaired his ability to pay on time. He acknowledged arrears for the lockdown months and asked the 1st Defendant to allow instalments and, if possible, waive some months, but she declined.

(d) On 28 July 2020, while the Plaintiff was away, the 1st Defendant, her son the 2nd Defendant, who managed the building, and a welder broke the Plaintiff's padlocks, removed the middle part of the shop door and took merchandise and cash in Uganda shillings and US dollars. Photographs from before and after the incident are Attached Hereto and Marked collectively as Annexure C. The Plaintiff reported the matter to police.

(e) The Defendants welded the middle of the door back and added their own padlock. Photographs are Attached Hereto and Marked Annexure D. On 8 October 2020 the Defendants again entered the shop and cut the padlocks, including the Plaintiff's. The Plaintiff reported the matter to police. Copies of complaints concerning the handling of the reports and correspondence from the Director of Public Prosecutions are Attached Hereto and Marked collectively as Annexure E.

(f) Police began the process of obtaining a search warrant or order to collect the remaining goods for investigation and safekeeping. On 9 October 2020, before that process was completed, the Plaintiff found all the shop doors removed and the remaining merchandise, account and receipt books, his passport and his sister's academic documents taken. He reported the matter to police. Photographs are Attached Hereto and Marked collectively as Annexure F.

(g) The Plaintiff was financing a bank loan for working capital. A copy of the loan facility and business call report is Attached Hereto and Marked Annexure G. The Defendants later rented the shop to third parties. The Plaintiff reported trespass by the new occupants; police requested details of the shop's tenant from the relevant authority, which provided trading licences. A copy of the police letter is Attached Hereto and Marked Annexure H.'''),
 ('Particulars', '''5. PARTICULARS OF TRESPASS, CONVERSION AND DETINUE

(a) Cutting the Plaintiff's padlocks, removing the middle door and entering the shop on 28 July 2020 and taking merchandise and trade stock.
(b) Entering the shop and cutting the padlocks on 8 October 2020.
(c) Removing the doors and taking the remaining stock, account and receipt books, passport and academic documents on 9 October 2020.
(d) Renting the premises to third parties while the Plaintiff's tenancy and interest in the goodwill subsisted.

6. PARTICULARS OF SPECIAL DAMAGE

(a) Men's shoes, including loafers, sneakers, moccasins, flats and oxfords: approximately 2,000 pairs, claimed value UGX 350,000,000, [value and inventory to be verified].
(b) Goodwill: UGX 50,000,000.
(c) Cash in Uganda shillings and US dollars: [amounts to be verified].
(d) Passport and academic document replacement and security expenses: [amounts to be particularised and verified].

7. The Defendants threatened physical injury to the Plaintiff, who hired security personnel. Due to the Defendants' acts the Plaintiff has suffered financial loss, mental anguish and strain and claims general, exemplary and punitive damages.'''),
 ('Notice and relief', '''8. Notice of intention to sue was served on the Defendants but ignored.

9. The cause of action arose in Kampala within the jurisdiction of this Honourable Court.

WHEREFORE the Plaintiff prays for:

(a) A declaration that the Defendants trespassed on the Plaintiff's goods, merchandise or property.
(b) Return of the confiscated merchandise and trade stock or, alternatively, payment of its verified value.
(c) Return of the tools of trade, account and receipt books, passport and academic documents, and payment of the verified cash taken.
(d) Special damages, general damages, punitive and exemplary damages.
(e) Interest on special damages at 24% per annum from filing until payment, and costs of the suit.
(f) Any other relief this Honourable Court deems fit.

DATED at [place] this [day] of [month], 2022.

____________________________
COUNSEL FOR THE PLAINTIFF

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]''')]
