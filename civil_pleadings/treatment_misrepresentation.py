"""Plaint and evidence summary concerning alleged treatment misrepresentation."""

SECTIONS = [
 ('Caption', 'THE REPUBLIC OF UGANDA\nIN {{court}}\nCIVIL SUIT NO. {{case number}}\n\n{{plaintiff}} .................... PLAINTIFF\nVERSUS\n{{defendant}} .................... DEFENDANT\n\nPLAINT', 'Identify the parties, court and any representative capacity.'),
 ('Parties and claim', '1. {{plaintiff details and service}}.\n\n2. {{defendant details and service}}.\n\n3. {{cause and claim}}.', 'Identify the claimant, defendant, nature of the claim and relief.'),
 ('Facts', '4. The facts constituting the cause of action are:\n\n(a) {{representations}}.\n\n(b) {{reliance and purchase}}. {{purchase annexures}}.\n\n(c) {{medical chronology and outcome}}. {{medical annexures}}.\n\n5. {{knowledge and approval allegations}}.', 'Plead who made each representation, reliance, purchase, medical chronology and evidential basis without assuming causation.'),
 ('Particulars', 'PARTICULARS OF NEGLIGENT OR FRAUDULENT MISREPRESENTATION\n\n{{particulars}}\n\n6. {{loss}}.\n\n7. {{demand}}. {{demand annexure}}.\n\n8. {{jurisdiction}}.', 'Particularise fraud and negligence separately, including knowledge and reliance, and protect medical information.'),
 ('Prayer', 'WHEREFORE the Plaintiff prays for:\n\n(a) {{declaration}}.\n(b) {{damages}}.\n(c) {{interest}}.\n(d) {{costs and other relief}}.\n\nDATED at {{place and date}}.\n\n____________________________\nCOUNSEL FOR THE PLAINTIFF\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Verify standing, causation, evidence, damages, limitation and current law.'),
 ('Summary of evidence', 'SUMMARY OF EVIDENCE\n\n{{summary of evidence}}\n\nLIST OF WITNESSES\n{{witnesses}}\n\nLIST OF DOCUMENTS\n{{documents}}\n\nLIST OF AUTHORITIES\n{{authorities}}\n\nDATED at {{place and date}}.\n\n____________________________\nCOUNSEL FOR THE PLAINTIFF', 'List the evidence and authorities subject to applicable disclosure and privacy rules.')]

EXAMPLE = [
 ('Caption', '''THE REPUBLIC OF UGANDA
IN THE HIGH COURT OF UGANDA AT [COURT STATION]
(CIVIL DIVISION)
CIVIL SUIT NO. [NUMBER] OF 2022

XXXX .................................... PLAINTIFF
VERSUS
YYYY .................................... DEFENDANT

PLAINT'''),
 ('Parties and claim', '''1. The Plaintiff is an adult Ugandan of sound mind. His address for service is c/o MMMM Advocates, [address withheld].

2. The Defendant is an adult Ugandan. The Plaintiff's advocates undertake to effect service of court process upon him.

3. The Plaintiff's cause of action is negligent or fraudulent misrepresentation, for which he seeks general damages of UGX 100,000,000, exemplary damages, interest and costs.'''),
 ('Facts', '''4. The facts constituting the cause of action are as follows:

(a) The Defendant held himself out to the Plaintiff as a medical practitioner and represented that he had medicine or herbs for the cure of sickle cell disease in humans. He further represented that if the Plaintiff purchased and used the product for six months, a child or relative with the disease would be permanently cured.

(b) Relying on those representations, the Plaintiff purchased the product from the Defendant and administered it to his child for six months beginning in June 2021. Copies of the Plaintiff's mobile money statement and photographs of the product are Attached Hereto and Marked Annexures A and B respectively.

(c) The child's condition deteriorated, with several severe sickle cell attacks, and the child is undergoing medical treatment. Copies of laboratory results and medical forms are Attached Hereto and Marked Annexures C and D respectively.

5. The Defendant made the representations knowing that the product did not treat or cure sickle cell disease and without approval from the mandated government agencies.'''),
 ('Particulars', '''PARTICULARS OF NEGLIGENT OR FRAUDULENT MISREPRESENTATION

(a) Knowingly and without belief in the truth of his statement, representing that his product treats or cures sickle cell disease in humans.
(b) Representing that he was an approved herbalist or medical practitioner.
(c) With intent to obtain money from the Plaintiff, recklessly or carelessly misleading him into purchasing and administering the product to his child for a cure.

6. The representations caused the Plaintiff distress, inconvenience, mental anguish, loss and suffering while his child continued to suffer acute attacks.

7. The Plaintiff made several demands and communicated his intention to seek legal redress, but the Defendant deliberately ignored them. A copy of the demand notice is Attached Hereto and Marked Annexure E.

8. The cause of action arose in Kampala within the jurisdiction of this Honourable Court.'''),
 ('Prayer', '''WHEREFORE the Plaintiff prays for:

(a) A declaration that the Defendant negligently or fraudulently misrepresented that his medicine or herb treats or cures sickle cell disease in humans.
(b) General damages of UGX 100,000,000.
(c) Exemplary damages.
(d) Interest at court rate on the damages from the date of award until payment in full.
(e) Costs of the suit.

DATED at [place] this [day] of [month], 2022.

____________________________
COUNSEL FOR THE PLAINTIFF

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]'''),
 ('Summary of evidence', '''THE REPUBLIC OF UGANDA
IN THE HIGH COURT OF UGANDA AT [COURT STATION]
(CIVIL DIVISION)
CIVIL SUIT NO. [NUMBER] OF 2022

XXXX .................................... PLAINTIFF
VERSUS
YYYY .................................... DEFENDANT

SUMMARY OF EVIDENCE

The Plaintiff shall adduce evidence that the Defendant made negligent or fraudulent representations that his medicine or herbs could cure or treat sickle cell disease in humans.

LIST OF WITNESSES
1. The Plaintiff.
2. Any other witness with leave of Court.

LIST OF DOCUMENTS
1. Annexures to the plaint.
2. Any other document with leave of Court.

LIST OF AUTHORITIES
1. The Civil Procedure Act and Civil Procedure Rules.
2. The Evidence Act.
3. Case law.
4. Any other authority with leave of Court.

DATED at [place] this [day] of [month], 2022.

____________________________
COUNSEL FOR THE PLAINTIFF''')]
