"""Source-informed defence concerning alleged project-fund losses."""
SECTIONS = [
 ('Caption', 'THE REPUBLIC OF UGANDA\nIN {{court}}\nCIVIL SUIT NO. {{case number}}\n\n{{plaintiff}} ................. PLAINTIFF\nVERSUS\n{{defendant}} ................. DEFENDANT\n\nWRITTEN STATEMENT OF DEFENCE', 'Identify the correct parties, court and suit consistently with the plaint.'),
 ('Preliminary response', '1. {{general response}}.\n\n2. {{admissions and service address}}.\n\n3. {{response to relief}}.', 'Answer allegations specifically, admit only what is supported and identify the defendant’s address for service.'),
 ('Project and employment background', '4. In specific response to {{plaint paragraphs}}, the Defendant avers:\n\n(a) {{role and project history}}.\n(b) {{grant and project phases}}.\n(c) {{employment termination and related proceedings}}.', 'Identify the role, project, relevant periods and records. Describe any separate employment proceedings accurately without assuming their outcome.'),
 ('Procurement and audit', '5. {{response to mismanagement}}.\n\n6. {{procurement process and approvals}}.\n\n7. {{payments and oversight}}.\n\n8. {{audit objections and earlier audits}}.\n\n9. {{other participants and responsibility}}.', 'Address each alleged transaction and loss. Identify the actual decision-makers, authority, approvals, records and audit issues; do not invent expert conclusions or documentary evidence.'),
 ('Loss and prayer', '10. {{response to special loss}}.\n\n11. {{remaining paragraph responses}}.\n\nWHEREFORE the Defendant prays for {{relief and costs}}.\n\nDATED at {{place and date}}.\n\n____________________________\nCOUNSEL FOR THE DEFENDANT\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Match the defence to the particularised claim and proof, verify current law and procedure, and state the relief sought.')]

EXAMPLE = [
 ('Caption', '''THE REPUBLIC OF UGANDA
IN THE HIGH COURT OF UGANDA AT [COURT STATION]
(CIVIL DIVISION)
CIVIL SUIT NO. [NUMBER] OF [YEAR]

XXXX ORGANISATION .................. PLAINTIFF
VERSUS
YYYY ................................ DEFENDANT

DEFENDANT'S WRITTEN STATEMENT OF DEFENCE'''),
 ('Response and background', '''1. Save as expressly admitted, the Defendant denies the allegations in the plaint.

2. The Defendant admits the paragraph concerning the Defendant's description and states an address for service c/o MMMM Advocates, [address withheld].

3. The Defendant denies that the Plaintiff is entitled to the remedies sought and puts the Plaintiff to proof.

4. In specific response to the plaint, the Defendant avers:

(a) The Defendant was a local promoter and signatory to the Plaintiff's original charter, participated in its registration and served as its initial country director from 2000.
(b) The Defendant says he helped design a community cooperative development project funded through a grant. The first phase was said to be worth approximately USD 228,455 and a second phase worth over USD 431,293 was launched in 2018.
(c) The Defendant denies mismanagement during his tenure and says the alleged problems were not brought to his attention. He also alleges that his employment was unlawfully terminated in 2019 when the office was sealed and its locks changed, and says he filed a separate labour claim. Its outcome is not established in this defence.'''),
 ('Procurement and audit', '''5. The Defendant denies responsibility for the alleged losses. He says supplier contracts followed a competitive bidding process approved and monitored by the Plaintiff's officials, its head office and the donor.

6. The Defendant disputes the audit relied upon by the Plaintiff. He says he was not involved in the audit, the report lacked its author's seal, he did not have access to project records and the audit did not follow industry best practices. He says he will rely on an expert interpretation at trial; no expert conclusion is reproduced here.

7. The Defendant says payments to contractors were made after verification and approval by the relevant head office and donor. He makes the same general assertion concerning building works and agricultural supplies, and says officials visited suppliers and approved the contract.

8. The Defendant disputes sole responsibility for the claimed losses, stating that other project implementation officers were appointed and worked on the project. He says earlier audits were conducted before the second phase and showed sound management, and seeks disclosure of those audits. Their contents have not been independently verified.'''),
 ('Loss and prayer', '''9. The Defendant denies the paragraphs alleging special loss and puts the Plaintiff to proof. He also denies the remaining identified paragraph of the plaint.

WHEREFORE the Defendant prays that the Plaintiff's suit be dismissed with costs.

DATED at [place] this [day] of [month], [year].

____________________________
COUNSEL FOR THE DEFENDANT

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]''')]
