"""Plaint for personal injury arising from a security guard's firearm."""

SECTIONS = [
 ('Caption', 'THE REPUBLIC OF UGANDA\nIN {{court}}\nCIVIL SUIT NO. {{case number}}\n\n{{plaintiff}} ............................ PLAINTIFF\nVERSUS\n{{first defendant}}\n{{second defendant}} ..................... DEFENDANTS\n\nPLAINT', 'Identify court, parties and capacities accurately.'),
 ('Parties', '1. The Plaintiff is {{plaintiff details}}. The address for service is {{service address}}.\n\n2. The 1st Defendant is {{first defendant details}}.\n\n3. The 2nd Defendant is {{second defendant details}}. {{defendant service}}.', 'Identify each party and provide a proper address and service particulars.'),
 ('Cause and claim', '4. The Plaintiff\'s cause of action against the Defendants jointly and severally is {{cause of action}}.\n\n5. The Plaintiff claims {{principal claims}}.', 'Separate allegations against the individual and employer and state the relief claimed.'),
 ('Facts', '6. The facts constituting the cause of action are:\n\n(a) {{incident and deployment}}. {{injury photographs}}.\n\n(b) {{report and medical treatment}}. {{medical documents}}.\n\n(c) {{discharge and continuing treatment}}.\n\n(d) {{business and income}}.\n\n(e) {{hospital and transport expenses}}.', 'Plead dates, deployment, injury, treatment, records and monetary particulars supported by available evidence.'),
 ('Negligence', 'PARTICULARS OF NEGLIGENCE OF THE 1ST DEFENDANT\n\n{{particulars of negligence}}\n\n7. {{injury and continuing effects}}.\n\n8. {{dependants and loss}}.\n\n9. {{employer liability}}.', 'Plead specific acts, causation and the factual basis for vicarious liability without assuming negligence or liability is established.'),
 ('Notice and relief', '10. {{demand and notice}}.\n\n11. {{jurisdiction}}.\n\nWHEREFORE the Plaintiff prays for:\n\n(a) {{declarations}}.\n(b) {{general damages}}.\n(c) {{special damages}}.\n(d) {{interest and costs}}.\n(e) {{other relief}}.\n\nDATED at {{place and date}}.\n\n____________________________\nCOUNSEL FOR THE PLAINTIFF\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Particularise and prove special damages, avoid double recovery, and verify claims, interest, jurisdiction and filing requirements.')]

EXAMPLE = [
 ('Caption', '''THE REPUBLIC OF UGANDA
IN THE HIGH COURT OF UGANDA AT [COURT STATION]
(CIVIL DIVISION)
CIVIL SUIT NO. [NUMBER] OF 2022

XXXX ..................................... PLAINTIFF
VERSUS
1. YYYY
2. ZZZZ SECURITY LIMITED ................. DEFENDANTS

PLAINT'''),
 ('Parties', '''1. The Plaintiff is an adult Ugandan of sound mind. His address for service is c/o MMMM Advocates, [address withheld].

2. The 1st Defendant is an adult Ugandan. The Plaintiff's advocates undertake to effect service of court process on him.

3. The 2nd Defendant is a corporate body with capacity to sue and be sued. The Plaintiff's advocates undertake to effect service of court process upon it.'''),
 ('Cause and claim', '''4. The Plaintiff's cause of action against the Defendants jointly and severally is negligence causing bodily injury.

5. The Plaintiff claims declarations concerning the shooting and the 2nd Defendant's vicarious liability, general damages for bodily pain, mental suffering and disability and for loss of income, special damages for hospital and transport expenses, and other relief.'''),
 ('Facts', '''6. The facts constituting the cause of action are as follows:

(a) On [day to be verified] February 2022 at about 3:00 p.m., the 1st Defendant, who had been deployed by the 2nd Defendant to guard a building in central Kampala, shot the Plaintiff in the upper thigh while in the course of his duties, rendering the Plaintiff disabled. Photographs of the bullet wound are Attached Hereto and Marked Annexures A and B.

(b) The incident was reported to police as attempted murder. The Plaintiff was rushed to a national referral hospital and later, at the request of the 2nd Defendant which admitted liability, transferred to another hospital where he was admitted for nearly a week. Copies of the medical documents are Attached Hereto and Marked Annexures C and D respectively.

(c) Upon discharge the Plaintiff was given two crutches and advised by his doctor to rest for at least three months without his routine activities to allow the wound to heal.

(d) Before the incident the Plaintiff supplied phone accessories at retail and wholesale in and out of Kampala, earning a daily profit of between UGX 120,000 and UGX 200,000 while working Monday to Saturday. His business involved frequent travel according to his customers' needs.

(e) Apart from medical bills paid by the 2nd Defendant, while in hospital the Plaintiff spent an average of UGX 80,000 per day on his welfare and that of two attendants who travelled between the hospital and the Plaintiff's family home.

(f) The Plaintiff incurred UGX 110,000 in special-hire transport for travel to and from hospital for routine medical review on four occasions, apart from instances when the 2nd Defendant made a partial contribution.'''),
 ('Negligence', '''PARTICULARS OF NEGLIGENCE OF THE 1ST DEFENDANT

(a) Carrying a gun in public when there was no imminent threat of thuggery.
(b) Cocking the gun when there was no threat to the property being guarded.
(c) Shooting a bullet with knowledge that it would bounce on the ground and catch a user of the building.

7. As a result of the shooting the Plaintiff's normal life has been disrupted. He continues to suffer pain and the bullet remains in his body. Doctors recommended removal after he regained strength and the wound had physically healed.

8. The Plaintiff was the sole breadwinner for six dependants, including his wife, three children and parents, who depended on him for school fees, food, medical care, clothing and other needs. He has suffered trauma and scarring and is uncertain when he can resume normal life and business.

9. The 2nd Defendant is vicariously liable for the acts of the 1st Defendant, its employee, who was in the ordinary course of official duty at the time of the incident.'''),
 ('Notice and relief', '''10. Notice of intention to sue was communicated to the Defendants, who ignored it.

11. The cause of action arose in Kampala within the jurisdiction of this Honourable Court.

WHEREFORE the Plaintiff prays for judgment against the Defendants jointly and severally for:

(a) A declaration that the 1st Defendant shot and injured the Plaintiff using a firearm.
(b) A declaration that the 1st Defendant was an employee of the 2nd Defendant and was in the ordinary course of official duty at the material time.
(c) A declaration that the 2nd Defendant is vicariously liable for the acts of the 1st Defendant.
(d) General damages of UGX 350,000,000 for bodily pain, mental suffering and disability.
(e) General damages of UGX 250,000,000 for loss of income due to inability to carry on the Plaintiff's usual business.
(f) Special damages of UGX 18,000,000 for hospital expenses and transport for medical review.
(g) Any other relief this Honourable Court deems fit.

DATED at [place] this [day] of [month], 2022.

____________________________
COUNSEL FOR THE PLAINTIFF

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]''')]
