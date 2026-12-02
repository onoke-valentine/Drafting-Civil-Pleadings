"""Source-informed defence to a claim concerning withdrawal of an offer."""
SECTIONS = [
 ('Caption', 'THE REPUBLIC OF UGANDA\nIN {{court}}\nCIVIL SUIT NO. {{case number}}\n\n{{plaintiff}} ................. PLAINTIFF\nVERSUS\n{{defendant}} ................. DEFENDANT\n\nWRITTEN STATEMENT OF DEFENCE', 'Identify the court, suit and parties consistently with the plaint.'),
 ('Preliminary response', '1. {{general response}}.\n\n2. {{admissions and service address}}.\n\n3. {{preliminary objections}}.\n\n4. {{response to relief claimed}}.', 'Make specific admissions, denials and matters not admitted, referencing the actual plaint. Raise objections only with a verified basis and in the correct procedure.'),
 ('Offer and conditions', '5. In response to {{plaint paragraphs}}, the Defendant avers:\n\n(a) {{offer and role}}.\n(b) {{conditions and contract requirement}}.\n(c) {{acceptance}}.\n(d) {{reference and withdrawal}}.\n(e) {{communications and records}}.', 'Set out the offer, acceptance, conditions, reference and withdrawal chronologically. Verify the actual documents and distinguish allegations from proven facts. Handle personal and medical records confidentially.'),
 ('Paragraph responses and position', '6. {{paragraph specific responses}}.\n\n7. {{contract formation position}}.\n\n8. {{causation and loss response}}.\n\n9. {{notice response}}.\n\n10. {{jurisdiction response}}.', 'Answer each material allegation fairly and specifically. Consider alternative liability, causation and loss; do not assume that a label on an offer conclusively decides contract formation. Verify limitation, jurisdiction and current law.'),
 ('Prayer and close', 'WHEREFORE the Defendant prays for {{relief and costs}}.\n\nDATED at {{place and date}}.\n\n____________________________\nCOUNSEL FOR THE DEFENDANT\n\nDRAWN AND FILED BY:\n{{filing details}}', 'State the requested relief, costs and filing details, subject to the applicable rules and actual instructions.')]

EXAMPLE = [
 ('Caption', '''THE REPUBLIC OF UGANDA
IN THE HIGH COURT OF UGANDA
(CIVIL DIVISION)
CIVIL SUIT NO. [NUMBER] OF [YEAR]

XXXX ................................ PLAINTIFF
VERSUS
YYYY COMPANY ....................... DEFENDANT

WRITTEN STATEMENT OF DEFENCE'''),
 ('General response', '''1. Save as expressly admitted, the Defendant denies the allegations in the plaint.

2. The Defendant admits the paragraphs identifying the parties and states its address for service as c/o MMMM Advocates, [address withheld].

3. The Defendant says it will raise preliminary objections that the suit is frivolous and vexatious and that the Plaintiff has no cause of action. These are the Defendant's contentions, not findings.

4. In the alternative, the Defendant denies that the Plaintiff is entitled to the relief claimed and puts the Plaintiff to proof. It denies the identified factual paragraphs, except as specifically addressed below.'''),
 ('Offer and withdrawal', '''5. In specific response to the plaint, the Defendant avers:

(a) On 2 February 2022 it made the Plaintiff a conditional offer of employment for a coordinator position.
(b) The offer specified pre-employment conditions, including satisfactory professional references and other checks. Individual medical details are withheld. It stated that confirmation of employment would follow signature of an employment contract by both parties.
(c) On 3 February 2022 the Plaintiff signed acceptance of the offer and its conditions. The offer and acceptance are referred to as Annexure A.
(d) Before onboarding and before an employment contract was signed, the Defendant says it received an adverse recommendation from the Plaintiff's former employer. The reference is referred to as Annexure B; its contents are not reproduced.
(e) The Defendant says it halted onboarding, withdrew the offer and communicated this to the Plaintiff. It refers to the withdrawal document as Annexure J to the plaint.
(f) The Defendant says the Plaintiff knew that the offer was conditional and could be withdrawn if its conditions were not fulfilled.'''),
 ('Specific responses', '''6. The Defendant says some allegations are unknown to it and puts the Plaintiff to proof; it admits only that it advertised the position in response to one paragraph, and admits certain other paragraphs as set out in the source. It denies further allegations and maintains that it received the adverse recommendation. These responses must be checked against the actual plaint; neither that pleading nor its paragraph contents are reproduced here.

7. The Defendant says it asked the Plaintiff through counsel to engage his then employer concerning disengagement. It disputes liability for the Plaintiff's decisions and the alleged loss.

8. The Defendant contends that the offer was not itself an employment contract, that the proposed employment relationship required execution of a contract by both parties, and that no employment contract was formed. It disputes the claim for future earnings and general damages. These are disputed legal positions, not findings; the effect of the documents and applicable law must be independently assessed.

9. The Defendant admits notice of intention to sue and says it responded. It submits to the jurisdiction of the court.'''),
 ('Prayer and close', '''WHEREFORE the Defendant prays that the suit be dismissed with costs.

DATED at [place] this [day] of [month], [year].

____________________________
COUNSEL FOR THE DEFENDANT

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]''')]
