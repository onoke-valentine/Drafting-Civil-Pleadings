"""Dependency plaint and summons following an alleged security-guard shooting."""

SECTIONS = [
 ('Caption', 'THE REPUBLIC OF UGANDA\nIN {{court}}\nCIVIL SUIT NO. {{case number}}\n\n{{plaintiffs and next friends}} .......... PLAINTIFFS\nVERSUS\n{{defendants}} ........................... DEFENDANTS\n\nPLAINT', 'Identify the parties, minors, next friends and court.'),
 ('Parties and claim', '1. {{plaintiffs and representation}}.\n\n2. {{individual defendants and service}}.\n\n3. {{employer and service}}.\n\n4. {{claim}}.', 'Verify representation of minors, capacities, dependants and relief.'),
 ('Facts', '5. The facts constituting the cause of action are:\n\n(a) {{incident}}. {{incident annexures}}.\n\n(b) {{firearm and defendants}}. {{firearm annexure}}.\n\n(c) {{initial treatment}}. {{police annexure}}.\n\n(d) {{transfer and death}}. {{medical annexures}}.\n\n(e) {{investigation and employment}}. {{employment annexures}}.\n\n(f) {{dependants}}.', 'Plead facts, roles, medical chronology, supporting records and the basis of employer liability.'),
 ('Loss', '6. PARTICULARS OF LOSS\n\n{{earnings and expenses}}\n\n7. {{demands and notice}}.\n\n8. {{jurisdiction}}.', 'Particularise income, actual dependency and burial expenditure; check calculations and legal entitlement.'),
 ('Prayer', 'WHEREFORE the Plaintiffs pray for:\n\n(a) {{dependency and other compensation}}.\n(b) {{general and special damages}}.\n(c) {{costs and other relief}}.\n\nDATED at {{place and date}}.\n\n____________________________\nCOUNSEL FOR THE PLAINTIFFS\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Verify the proper causes, parties, dependency, loss and remedies.'),
 ('Summons', 'SUMMONS TO FILE A DEFENCE\n\nTO: {{defendants}}\n\nWHEREAS the Plaintiffs have instituted a suit against you upon the claim in the attached plaint.\n\nYOU ARE HEREBY REQUIRED to file a defence within {{response period}} after service in the manner prescribed by the applicable rules. If you fail to do so the Plaintiffs may proceed and judgment may be given in your absence in accordance with those rules.\n\nGIVEN under my hand and the seal of this Court at {{issue place and date}}.\n\n____________________________\nREGISTRAR', 'Use the current court-issued form, applicable response period and proper service requirements.')]

EXAMPLE = [
 ('Caption', '''THE REPUBLIC OF UGANDA
IN THE HIGH COURT OF UGANDA AT [COURT STATION]
(CIVIL DIVISION)
CIVIL SUIT NO. [NUMBER] OF 2022

1. XXXX
2. YYYY
3. ZZZZ
Suing through their next friends, their aunt AAAA and uncle BBBB .... PLAINTIFFS
VERSUS
1. CCCC
2. DDDD
3. EEEE SECURITY LIMITED ......................................... DEFENDANTS

PLAINT'''),
 ('Parties and claim', '''1. The Plaintiffs, aged 11, 4 and 1 years respectively, are the biological children of the deceased and sue through their next friends, their aunt and uncle. Their address for service is c/o MMMM Advocates, [address withheld].

2. The 1st and 2nd Defendants are employees of the 3rd Defendant. The Plaintiffs' advocates undertake to effect service upon them.

3. The 3rd Defendant is a security company limited by shares with capacity to sue and be sued. The Plaintiffs' advocates undertake to effect service upon it.

4. The Plaintiffs seek compensation for loss of support, dependency and expectancy, inconvenience, anguish, pain and mental suffering, general and special damages and costs.'''),
 ('Facts', '''5. The facts constituting the cause of action are as follows:

(a) On 11 October 2021 the Plaintiffs' father, aged 32, was riding a motorcycle when the 1st Defendant, a security officer employed by the 3rd Defendant, shot and injured him. Statements of the complainant and the 2nd Defendant and a sketch plan of the scene are Attached Hereto and Marked collectively as Annexure A.

(b) The 1st Defendant was armed with a gun and cartridges and travelled on a motorcycle ridden by the 2nd Defendant under the management of the 3rd Defendant. The firearms examiner's laboratory report is Attached Hereto and Marked Annexure B.

(c) The wounded man was immediately taken to hospital on 11 October 2021, admitted and underwent two operations at a fee. The police report is Attached Hereto and Marked Annexure C.

(d) On 14 October 2021, because oxygen was unavailable, transfer to another hospital was recommended, where oxygen was administered. Photographs are Attached Hereto and Marked Annexure D. On 15 October 2021 he died in intensive care from bullet wounds. The death certificate and post-mortem report are Attached Hereto and Marked Annexure E.

(e) The 2nd Defendant was arrested and charged with murder. The 1st Defendant handed the gun to the 3rd Defendant and disappeared. The 1st and 2nd Defendants acted in the course of their employment, for which the 3rd Defendant is vicariously liable. The controller's statement, application and appointment letter are Attached Hereto and Marked Annexure F.

(f) The Plaintiffs bring this suit on their own behalf as children of the deceased and on behalf of his father, sister, niece, nephew and brother. The security officers' actions were wrongful, unlawful and a violation of human rights.'''),
 ('Loss', '''6. PARTICULARS OF EARNINGS AND LOSS

(a) The deceased operated two motorcycles in public transport. Daily collections were UGX 80,000 less UGX 50,000 expenses, leaving UGX 30,000 per day. The claim calculates this at UGX 302,400,000 over 28 years, using 30 days per month and 12 months per year.

(b) The deceased traded in produce including beans, maize, soya, rice and simsim. A weekly trip involved ten bags at a cost of UGX 150,000 each, sold at UGX 200,000 each. After UGX 300,000 for transport and labour, the weekly saving was UGX 200,000. The claim calculates UGX 268,800,000 over 28 years, using four weeks per month and 12 months per year.

(c) Burial expenses and any balance due are [to be particularised and verified]. Income, dependency, deductions and the calculation of the total claim are [to be verified].

7. Demands and notices of intention to sue were communicated to the Defendants, who declined to make support available to the bereaved family.

8. The cause of action arose in Kampala within the jurisdiction of this Honourable Court.'''),
 ('Prayer', '''WHEREFORE the Plaintiffs pray for judgment against the Defendants for:

(a) Compensation for loss of support, dependency and expectancy.
(b) Compensation for inconvenience, anguish, pain and mental suffering.
(c) General damages and special damages.
(d) Costs of the suit.

DATED at [place] this [day] of [month], 2022.

____________________________
COUNSEL FOR THE PLAINTIFFS

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]'''),
 ('Summons', '''THE REPUBLIC OF UGANDA
IN THE HIGH COURT OF UGANDA AT [COURT STATION]
(CIVIL DIVISION)
CIVIL SUIT NO. [NUMBER] OF 2022

1. XXXX
2. YYYY
3. ZZZZ
Suing through their next friends AAAA and BBBB ................... PLAINTIFFS
VERSUS
1. CCCC
2. DDDD
3. EEEE SECURITY LIMITED ......................................... DEFENDANTS

SUMMONS TO FILE A DEFENCE

TO: THE DEFENDANTS

WHEREAS the Plaintiffs have instituted a suit against you upon the claim set out in the attached plaint.

YOU ARE HEREBY REQUIRED to file a defence within [period prescribed by the applicable rules] after service of this summons, in the prescribed manner. If you fail to file a defence the Plaintiffs may proceed and judgment may be given in your absence in accordance with the applicable rules.

GIVEN under my hand and the seal of this Court at [place] this [day] of [month], 2022.

____________________________
REGISTRAR''')]
