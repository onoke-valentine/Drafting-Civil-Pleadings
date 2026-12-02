"""Fatal road accident plaint and drafting structure."""
SECTIONS = [
 ('Caption', 'THE REPUBLIC OF UGANDA\nIN {{court}}\nCIVIL SUIT NO. {{case number}}\n\n{{plaintiff}} ................ PLAINTIFF\nVERSUS\n{{defendant}} ................ DEFENDANT\n\nPLAINT', 'Identify the proper court and parties.'),
 ('Parties and claim', '1. The Plaintiff is {{plaintiff description and capacity}}. The address for service is {{service address}}.\n\n2. The Defendant is {{defendant description}}. Service shall be effected as follows: {{defendant service}}.\n\n3. The Plaintiff claims {{claim}}.', 'Verify the claimant’s capacity and standing, the persons for whose benefit each claim is brought, the proper defendant and any representative authority required.'),
 ('Accident and negligence', '4. The facts constituting the cause of action are:\n\n(a) {{deceased background}}.\n(b) {{journey and collision}}.\n(c) {{driver and employment}}.\n(d) {{injury and death}}. {{accident records and annexures}}.\n\n5. The Defendant is liable because {{vicarious liability}}.\n\nPARTICULARS OF NEGLIGENCE\n{{negligence particulars}}.', 'Set out who did what, when and where, the alleged causal connection and the basis of each defendant’s liability. Particularise negligence using evidence, without assuming it from the accident alone.'),
 ('Dependency and loss', '6. The deceased’s earnings and support were {{income and contributions}}.\n\n7. The dependants are {{dependants and relationships}}.\n\n8. The loss suffered is {{dependency and other loss}}.\n\n9. Particulars of special damages are:\n{{special damages particulars}}.', 'Identify the relevant dependants, support, periods and supporting documents. Particularise and prove each special loss; distinguish estate and dependency claims and avoid double recovery.'),
 ('Notice and jurisdiction', '10. {{notice details}}.\n\n11. The cause of action arose {{jurisdiction}}.', 'Verify any statutory notice, limitation, representative capacity, jurisdiction and current law.'),
 ('Prayer and close', 'WHEREFORE the Plaintiff prays for:\n\n(a) {{declarations}}.\n(b) {{special damages}}.\n(c) {{general damages}}.\n(d) {{interest and costs}}.\n(e) {{other relief}}.\n\nDATED at {{place and date}}.\n\n____________________________\nCOUNSEL FOR THE PLAINTIFF\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Match each remedy and interest request to its factual and legal basis. Verify the applicable procedure before filing.')]

EXAMPLE = [
 ('Caption', '''THE REPUBLIC OF UGANDA
IN THE HIGH COURT OF UGANDA
(CIVIL DIVISION)
CIVIL SUIT NO. [NUMBER] OF [YEAR]

XXXX ................................ PLAINTIFF
VERSUS
ATTORNEY GENERAL ................... DEFENDANT

PLAINT'''),
 ('Parties and claim', '''1. The Plaintiff is an adult Ugandan and the mother of the deceased. Her address for service is c/o MMMM Advocates, [address withheld].

2. The Defendant is sued as the principal legal representative of the Government for the acts and omissions of its servants in the course of employment. The Plaintiff's advocates undertake to effect service.

3. The Plaintiff seeks a declaration concerning the death of her son, general and special damages, interest and costs.'''),
 ('Accident and negligence', '''4. The facts constituting the cause of action arose as follows:

(a) The deceased worked as a research assistant and had been granted study leave to complete the bar course. He was undertaking clerkship which was due to end on 9 April 2021.
(b) On 8 April 2021 the deceased reported to the office where he was being supervised and was assigned a task requiring travel by motorcycle.
(c) While travelling as a passenger, the deceased was knocked down by a police motor vehicle. A copy of the sketch map is attached hereto and marked Annexure A.
(d) The vehicle was driven by a police officer in the ordinary course of duty. A copy of the police abstract is attached hereto and marked Annexure B.
(e) The deceased sustained fatal injuries and died. Copies of the post-mortem report, medical certificate of cause of death and death certificate are attached hereto and marked Annexures C1, C2 and C3 respectively.

5. The accident and death were caused by the negligence of the Defendant's agent, for whose acts the Defendant is vicariously liable.

PARTICULARS OF NEGLIGENCE
(a) Disregarding traffic rules and regulations.
(b) Driving a vehicle in a dangerous mechanical condition.
(c) Driving recklessly on a public road without regard to other road users.'''),
 ('Dependency and special damages', '''6. The deceased earned at least UGX 2,000,000 per month as a research assistant and supported his family. He also operated a retail shop generating at least UGX 60,000 per week and engaged in seasonal farming said to yield at least UGX 5,000,000 per season.

7. The deceased provided monthly support including UGX 270,000 for food, UGX 600,000 for medical expenses and UGX 120,000 for other expenses. He also paid his siblings' school fees of UGX 700,000 per term.

8. The deceased's family and dependants included his parents, siblings, cousins and grandmothers. They have been deprived of the financial support and reasonable possibility of pecuniary benefit they received or expected from him.

9. The Plaintiff claims special damages for funeral and burial expenses as follows:

(a) Food and beverages for mourners: UGX 3,000,000.
(b) Transport of the body: UGX 150,000.
(c) Transport for burial: UGX 80,000.
(d) Duwah: UGX 6,000,000.
(e) Medical certificate of cause of death: UGX 50,000.
(f) Tents and chairs: UGX 400,000.
(g) Sound system: UGX 100,000.
(h) Cemetery: UGX 100,000.
(i) Miscellaneous: UGX 120,000.

TOTAL: UGX 10,000,000.'''),
 ('Notice and prayer', '''10. The Plaintiff and family have suffered bereavement, mental anguish, inconvenience and loss of dependency. The Defendant is vicariously liable for the acts of its employee.

11. Statutory notice was served upon the Defendant but ignored. A copy is attached hereto and marked Annexure D.

12. The cause of action arose within the jurisdiction of this Honourable Court.

WHEREFORE the Plaintiff prays for:
(a) Special damages of UGX 10,000,000 for funeral and burial expenses.
(b) General damages of UGX 1,000,000,000 for loss of expectation of life, bereavement and loss of dependency.
(c) Interest on (a) and (b) at court rate from filing until payment in full.
(d) Costs of the suit.
(e) Any other relief this Honourable Court deems appropriate.

DATED at [place] this [day] of [month], [year].

____________________________
COUNSEL FOR THE PLAINTIFF

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]''')]
