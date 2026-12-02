"""Private-source-informed illustration of a disability compensation plaint.

Specific medical details, service numbers, event locations and dates are withheld.
"""
SECTIONS = [
 ('Caption', 'THE REPUBLIC OF UGANDA\nIN {{court}}\n(CIVIL DIVISION)\nCIVIL SUIT NO. {{case number}}\n\n{{plaintiffs}} ........................ PLAINTIFFS\nVERSUS\n{{defendant}} ........................ DEFENDANT\n\nPLAINT', 'Identify the proper court, parties and capacities. Verify the appropriate representative defendant.'),
 ('Parties and claim', '1. The Plaintiffs are {{plaintiff descriptions}}. Their address for service is {{service address}}.\n\n2. The Defendant is {{defendant description}}. Service is to be effected at {{defendant service address}}.\n\n3. The Plaintiffs claim {{claim}}.', 'Identify the parties and the basis on which the defendant is sued. State the compensation claim and other relief in concise terms.'),
 ('Service and injuries', '4. The material facts giving rise to the claim are:\n\n(a) {{service and retirement}}.\n(b) {{first plaintiff injury}}.\n(c) {{second plaintiff injury}}.\n(d) {{disability assessments}}.\n\nThe relevant service and medical records are {{service and medical records}}.', 'State the service, retirement, injury and assessment facts supported by evidence. Treat sensitive medical records carefully and attach only if procedurally appropriate.'),
 ('Payments and complaint', '5. The compensation and allowances received are {{payments and allowances}}.\n\n6. The Plaintiffs allege that {{complaint about assessment}}.\n\n7. The steps taken to seek reconsideration are {{correspondence}}.\n\n8. The alleged consequences are {{loss and consequences}}.', 'Separate each claimant’s assessment, payments, complaint and loss. Identify documentary support and use consistent annexure labels where attachments are appropriate.'),
 ('Notice and jurisdiction', '9. The facts relevant to timing are {{timing facts}}.\n\n10. The notice and service details are {{notice details}}.\n\n11. The facts establishing jurisdiction are {{jurisdiction}}.', 'Verify limitation and any notice requirements under current law. Do not assume that disability or notice automatically satisfies a legal requirement.'),
 ('Prayer and close', 'WHEREFORE the Plaintiffs pray for:\n\n(a) {{declarations}}.\n(b) {{compensation relief}}.\n(c) {{review or allowance relief}}.\n(d) {{general damages}}.\n(e) {{interest}}.\n(f) {{costs and other relief}}.\n\nDATED at {{place and date}}.\n\n____________________________\nCOUNSEL FOR THE PLAINTIFFS\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Set out each remedy and its legal and factual basis. Verify that the court can grant each remedy and that the amounts and interest are supported.')]

EXAMPLE = [
 ('Caption', '''THE REPUBLIC OF UGANDA
IN THE HIGH COURT OF UGANDA AT [COURT STATION]
(CIVIL DIVISION)
CIVIL SUIT NO. [NUMBER] OF [YEAR]

XXXX AND YYYY ........................ PLAINTIFFS
VERSUS
ATTORNEY GENERAL ................ DEFENDANT

PLAINT'''),
 ('Parties and claim', '''1. The Plaintiffs are former members of the armed forces. Their address for service is c/o MMMM Advocates, [address withheld].

2. The Defendant is the Attorney General, sued in a representative capacity. The Plaintiffs' advocates undertake to effect service.

3. The Plaintiffs claim fair and adequate compensation following retirement on medical grounds, general damages, interest and costs.'''),
 ('Cause of action', '''4. The Plaintiffs allege the following facts:

(a) They retired from active service on medical grounds. Service and discharge records are relied upon.
(b) The first Plaintiff sustained an injury during operations and continues to experience medical consequences. A medical report is relied upon.
(c) The second Plaintiff sustained an injury in a military aircraft accident and continues to experience medical consequences. A medical report is relied upon.
(d) The Plaintiffs were assessed for permanent disability. The assessment records are relied upon as Annexures C1 and C2 respectively.

5. Each Plaintiff received disability compensation and continues to receive a monthly disability allowance. The Plaintiffs allege the payments and allowances were inadequate. [Amounts and dates withheld.]

6. The Plaintiffs seek review and reconsideration of their assessments, compensation and allowances, having regard to their present health and service. They allege that the assessments did not properly reflect their circumstances under the applicable provisions.

7. The Plaintiffs say they made written and oral representations to the relevant authorities without obtaining the requested relief. Copies of relevant notices and letters are relied upon as Annexures D1 to D6, subject to verification of the original labels.

8. The Plaintiffs allege that the conduct complained of caused medical suffering, pain, inconvenience, embarrassment and loss of livelihood, for which they claim general damages.'''),
 ('Notice and jurisdiction', '''9. The Plaintiffs say their medical conditions affected the timing of their claim. The legal effect of that assertion must be verified.

10. The Plaintiffs say a notice of intention to sue was served and ignored. The applicable notice requirements and proof of service must be verified.

11. The Plaintiffs allege that the cause of action arose within the jurisdiction of this Honourable Court.'''),
 ('Prayer and close', '''WHEREFORE the Plaintiffs pray for:
(a) Declarations concerning the assessments and their entitlement.
(b) Compensation in the amounts pleaded for each Plaintiff, subject to proof.
(c) Review of disability compensation and monthly allowances, and housing allowance as claimed.
(d) General damages.
(e) Interest as claimed, subject to clarification of the relief and applicable basis.
(f) Costs and any further or alternative relief the court considers appropriate.

DATED at [place] this [day] of [month], [year].

____________________________
COUNSEL FOR THE PLAINTIFFS

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]''')]
