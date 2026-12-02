"""Anonymised illustrations from a private family investment dispute."""
from .chattel_templates import section_records

PLAINT = [
('Caption', 'THE REPUBLIC OF UGANDA\nIN {{court}}\n(CIVIL DIVISION)\nCIVIL SUIT NO. {{case number}}\n\n{{plaintiffs}} ........................ PLAINTIFFS\nVERSUS\n{{defendant}} ....................... DEFENDANT\n\nPLAINT', 'Identify the court, case number and the proper parties and capacities.'),
('Parties and claim','1. The Plaintiffs are {{plaintiff details}}. Their address for service is {{service address}}.\n\n2. The Defendant is {{defendant details}}. The Plaintiffs undertake to effect service through {{service arrangements}}.\n\n3. The Plaintiffs claim {{claim}}.', 'Identify each party, service address and nature and amount of the claim.'),
('Material facts','4. The facts constituting the cause of action are:\n\n(a) {{relationship and background}}.\n(b) {{rental understanding}}.\n(c) {{recreation understanding}}.\n(d) {{farm arrangement}}.\n(e) {{transfers and amounts}}.\n(f) {{alleged exclusion and diversion}}.\n\nThe relevant documents are {{supporting records}}.', 'Set out the material facts chronologically and distinguish allegations from established facts. Verify the records and attach any required annexures.'),
('Loss and jurisdiction','5. The Plaintiffs contend {{loss and damages}}.\n\n6. Notice or demand was {{notice details}}.\n\n7. The facts establishing this court’s jurisdiction are {{jurisdiction}}.', 'Plead loss, notice and jurisdiction with supporting particulars, as applicable.'),
('Relief and close','WHEREFORE the Plaintiffs pray for judgment for:\n\n(a) {{principal relief}}.\n(b) {{interest}}.\n(c) {{general damages}}.\n(d) {{costs}}.\n(e) {{other relief}}.\n\nDATED at {{place and date}}.\n\n____________________________\nCOUNSEL FOR THE PLAINTIFFS\n\nDRAWN AND FILED BY:\n{{filing details}}', 'State the relief and the basis for any interest accurately. Complete execution only by the appropriate person.')]
EVIDENCE = [
('Caption',PLAINT[0][1].replace('PLAINT','SUMMARY OF EVIDENCE',1).replace('{{plaintiffs}} ........................ SUMMARY OF EVIDENCES','{{plaintiffs}} ........................ PLAINTIFFS').replace('\n\nPLAINT','\n\nSUMMARY OF EVIDENCE'),'Match the case caption to the plaint and court record.'),
('Evidence summary','The Plaintiffs shall adduce evidence to prove {{evidence summary}}.\n\nThe Plaintiffs further allege {{disputed conduct}}.', 'Summarise the evidence and its relationship to the pleaded issues without treating allegations as findings.'),
('Documents','LIST OF DOCUMENTS\n\n1. {{agreement}}.\n2. {{transfers and statements}}.\n3. {{photographs or other records}}.\n4. {{additional documents}}.', 'Identify genuine documents. Observe current disclosure and court directions; attach and mark annexures only where appropriate.'),
('Witnesses and authorities','LIST OF WITNESSES\n\n1. {{witnesses}}.\n2. {{other witnesses}}.\n\nLIST OF AUTHORITIES\n\n{{authorities}}.', 'Identify witnesses and verify that cited authorities are current and applicable. Do not assume leave of court.'),
('Close','DATED at {{place and date}}.\n\n____________________________\nCOUNSEL FOR THE PLAINTIFFS\n\nDRAWN AND FILED BY:\n{{filing details}}','Complete the filing details and signature as required by the court.')]
EVIDENCE[0] = ('Caption', 'THE REPUBLIC OF UGANDA\nIN {{court}}\n(CIVIL DIVISION)\nCIVIL SUIT NO. {{case number}}\n\n{{plaintiffs}} ........................ PLAINTIFFS\nVERSUS\n{{defendant}} ....................... DEFENDANT\n\nSUMMARY OF EVIDENCE', 'Match the case caption to the plaint and court record.')
CAPTION='THE REPUBLIC OF UGANDA\nIN THE HIGH COURT OF UGANDA AT [COURT STATION]\n(CIVIL DIVISION)\nCIVIL SUIT NO. [NUMBER] OF [YEAR]\n\nXXXX AND YYYY ........................ PLAINTIFFS\nVERSUS\nZZZZ ........................................ DEFENDANT\n\n'
PLAINT_EXAMPLE=[('Caption',CAPTION+'PLAINT'),('Parties and claim', '''1. The Plaintiffs are adults whose address for service is c/o MMMM Advocates, [address withheld].

2. The Defendant is an adult. The Plaintiffs' advocates undertake to effect service of court process.

3. The Plaintiffs claim recovery of UGX 408,897,068 as money had and received, interest at commercial rate, general damages and costs.'''),('Material facts', '''4. The facts constituting the cause of action are alleged as follows:

(a) The first Plaintiff is a daughter of the Defendant and is married to the second Plaintiff. The Plaintiffs have lived and worked abroad.
(b) In 2019 the parties entered into a memorandum of understanding under which the Plaintiffs contributed money to complete the Defendant's rental units in return for a 50% share of monthly rent. A copy is attached and marked Annexure A.
(c) Under another understanding, the Plaintiffs contributed to developing a recreation facility in return for a 60% share.
(d) The Defendant also supervised the Plaintiffs' farm as caretaker and received money for activities there.
(e) The Plaintiffs sent money on different dates through different payment systems, including through an intermediary, totalling approximately UGX 408,897,068. Copies of transfers and bank statements are attached collectively and marked Annexure B.
(f) The Defendant allegedly excluded the Plaintiffs from the rental and recreation developments and diverted money intended for the farm to develop neighbouring land. Photographs are referred to in the source; their labels must be checked against the original.'''),('Loss and jurisdiction', '''5. The Plaintiffs allege loss of trust, inability to continue the ventures, inconvenience and mental anguish.

6. Notice of intention to sue was communicated but allegedly ignored.

7. The Plaintiffs say the cause of action arose within the jurisdiction of this Honourable Court.'''),('Prayer and close', '''WHEREFORE the Plaintiffs pray for judgment for:
(a) Recovery of UGX 408,897,068 as money had and received.
(b) Interest at commercial rate.
(c) General damages.
(d) Costs of the suit.
(e) Any other relief the court considers appropriate.

DATED at [place] this [day] of [month], [year].

____________________________
COUNSEL FOR THE PLAINTIFFS

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]''')]
EVIDENCE_EXAMPLE=[('Caption',CAPTION+'SUMMARY OF EVIDENCE'),('Summary', '''The Plaintiffs shall adduce evidence that they agreed with the Defendant to contribute money towards developing rental property and a recreation facility, and sent money for activities at their farm.

They allege that, notwithstanding the contributions, the Defendant excluded them from the developments and threatened to dispose of them.'''),('Lists', '''LIST OF DOCUMENTS
1. Copy of the memorandum of understanding.
2. Copies of remittances and bank statements.
3. Photographs of developments on the properties.
4. Other documents subject to leave of court.

LIST OF WITNESSES
1. The Plaintiffs.
2. Other witnesses subject to leave of court.

LIST OF AUTHORITIES
1. Civil Procedure Act.
2. Civil Procedure Rules as amended.
3. Evidence Act.
4. Case law.
5. Other authorities subject to leave of court.'''),('Close', '''DATED at [place] this [day] of [month], [year].

____________________________
COUNSEL FOR THE PLAINTIFFS

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]''')]
