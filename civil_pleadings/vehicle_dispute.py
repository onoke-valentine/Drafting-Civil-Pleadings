"""Anonymised illustrations adapted from private, OCR-extracted pleadings."""
CAPTION = 'THE REPUBLIC OF UGANDA\nIN {{court}}\n(CIVIL DIVISION)\nCIVIL SUIT NO. {{case number}}\n\n{{plaintiff}} ........................ PLAINTIFF\nVERSUS\n{{defendant}} ........................ DEFENDANT\n\n'
DEFENCE = [
 ('Caption', CAPTION+'WRITTEN STATEMENT OF DEFENCE', 'Match the court, case number and parties to the filed plaint.'),
 ('Opening and service', '1. Except as expressly admitted, the Defendant responds to the allegations in the plaint as set out below.\n\n2. The Defendant’s address for service is {{defendant service address}}.', 'Identify service details and respond to each material allegation specifically. Avoid relying only on a blanket denial.'),
 ('Preliminary matters', '3. The Defendant raises {{preliminary matters}}, based on {{preliminary particulars}}.\n\n4. In answer to the claim for relief, the Defendant states {{response to claim}}.', 'State any properly founded objection and supporting particulars. Verify the applicable rules and whether an objection should be raised by a separate application.'),
 ('Transaction and possession', '5. In response to {{plaint paragraph references}}, the Defendant states:\n\n(a) {{vehicle transaction}}.\n(b) {{purchase terms and deposit}}.\n(c) {{payments and alleged default}}.\n(d) {{return and subsequent purchase}}.\n(e) {{payment and possession}}.\n\n{{supporting documents}}.', 'Set out the defence account paragraph by paragraph, including the transaction, payment, alleged default and possession. Attach genuine documents as annexures only where appropriate.'),
 ('Further responses', '6. In response to {{remaining paragraphs}}, the Defendant states {{remaining responses}}.\n\n7. As to loss, the Defendant states {{loss response}}.\n\n8. As to jurisdiction, the Defendant states {{jurisdiction response}}.', 'Admit, deny or explain each relevant allegation, and state material facts supporting each defence.'),
 ('Prayer and close', 'WHEREFORE the Defendant prays for {{relief}}.\n\nDATED at {{place and date}}.\n\n____________________________\nCOUNSEL FOR THE DEFENDANT\n\nDRAWN AND FILED BY:\n{{filing details}}', 'State the relief sought and complete filing and signature requirements without inventing any court endorsement.')]
REPLY = [
 ('Caption', CAPTION+'REPLY TO WRITTEN STATEMENT OF DEFENCE', 'Use the same case caption and party roles as the existing pleadings.'),
 ('Opening', '1. The Plaintiff repeats the material allegations in the plaint to the extent necessary.\n\n2. In response to {{defence paragraph references}}, the Plaintiff states {{initial responses}}.', 'Check whether a reply is procedurally permitted or required. Address new matters, admissions and denials specifically rather than simply repeating the plaint.'),
 ('Vehicle transaction', '3. In response to the Defendant’s account, the Plaintiff states:\n\n(a) {{guarantor response}}.\n(b) {{deposit and purchase terms}}.\n(c) {{response to alleged payments}}.\n(d) {{response to claimed authority}}.', 'Identify which defence paragraphs are answered and distinguish what is admitted, denied or explained. Verify dates, terms and payment evidence.'),
 ('Possession and remaining allegations', '4. In response to {{possession paragraph}}, the Plaintiff states {{possession response}}.\n\n5. The Plaintiff’s response to the remaining new matters is {{remaining responses}}.', 'Respond only to relevant matters, including the alleged handover and possession. Do not imply disputed allegations are judicial findings.'),
 ('Prayer and close', 'WHEREFORE the Plaintiff prays for {{relief}}.\n\nDATED at {{place and date}}.\n\n____________________________\nCOUNSEL FOR THE PLAINTIFF\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Keep relief consistent with the plaint unless a permitted amendment is made. Verify execution and filing requirements.')]
EXAMPLE_CAPTION = '''THE REPUBLIC OF UGANDA
IN THE HIGH COURT OF UGANDA AT [COURT STATION]
(CIVIL DIVISION)
CIVIL SUIT NO. [NUMBER] OF [YEAR]

XXXX .................................... PLAINTIFF
VERSUS
YYYY .................................... DEFENDANT

'''
DEFENCE_EXAMPLE = [('Caption', EXAMPLE_CAPTION+'WRITTEN STATEMENT OF DEFENCE'), ('Initial response', '''1. Except as expressly admitted, the Defendant denies the allegations in the plaint.

2. The Defendant’s address for service is c/o MMMM Advocates, [address withheld].

3. The Defendant raises an objection to the competence of the suit and contends that it discloses no cause of action. The Plaintiff disputes this position.

4. The Defendant denies that the Plaintiff is entitled to the relief sought.'''), ('Transaction', '''5. In response to the allegations concerning the vehicle, the Defendant states:

(a) The Defendant introduced the Plaintiff to ZZZZ Ltd, a vehicle vendor, to purchase the vehicle on credit for UGX 70,000,000.
(b) The vendor requested a deposit of UGX 16,000,000 and monthly instalments of UGX 4,500,000. The Defendant says he lent the Plaintiff UGX 5,000,000 to supplement the Plaintiff’s UGX 11,000,000.
(c) The Plaintiff allegedly used the vehicle but failed to meet the monthly instalments, paying only UGX 3,000,000 over five months.
(d) The Defendant alleges the Plaintiff returned the vehicle and authorised its subsequent sale to the Defendant, who offered to buy it from the vendor.
(e) The Defendant says he undertook to reimburse the Plaintiff’s deposit and paid UGX 5,500,000 through a relative of the Plaintiff. He says he used the vehicle and paid the vendor by cash and mobile money. Copies of receipts are attached hereto and marked Annexure B. The receipts are not reproduced here.'''), ('Further response', '''6. The Defendant denies taking the vehicle unlawfully from the Plaintiff’s driver. He says the driver handed over the keys following negotiations and was later employed by the Defendant.

7. The Defendant denies the remaining allegations concerning possession and loss, states that he holds the vehicle lawfully and submits to the court’s jurisdiction.'''), ('Close', '''WHEREFORE the Defendant prays that the suit be dismissed with costs.

DATED at [place] this [day] of [month], [year].

____________________________
COUNSEL FOR THE DEFENDANT

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]''')]
REPLY_EXAMPLE = [('Caption', EXAMPLE_CAPTION+'REPLY TO WRITTEN STATEMENT OF DEFENCE'), ('Initial responses', '''1. The Plaintiff repeats the contents of the plaint.

2. The Plaintiff disputes the Defendant’s objections and says he has a cause of action. The Plaintiff admits the contents of paragraph 2 of the defence and otherwise repeats the relevant paragraphs of the plaint in response to paragraphs 3 to 5 of the defence.'''), ('Transaction', '''3. In response to paragraph 6 of the defence, the Plaintiff states:

(a) The Defendant did not introduce him to ZZZZ Ltd but helped as guarantor for the purchase of the vehicle.
(b) The vendor requested a deposit of UGX 16,000,000 to release the vehicle, with the balance payable by instalments within one year.
(c) The Plaintiff denies the allegations in the specified subparagraphs concerning the alleged default, return and transfer.
(d) The Plaintiff denies receiving money from the Defendant and says no formal authority was given for payment to the Plaintiff’s wife.
(e) The Plaintiff denies the remaining allegations in paragraph 6 identified in the reply.'''), ('Possession and close', '''4. In response to the allegations concerning negotiations and possession, the Plaintiff says he never instructed the driver to hand over the keys and was surprised when the vehicle was taken from the driver and given to another person on the Defendant’s orders.

5. The Plaintiff says the Defendant is unlawfully holding the vehicle, denies the other identified allegations and repeats the relevant paragraphs of the plaint.

WHEREFORE the Plaintiff prays for the relief sought in the plaint.

DATED at [place] this [day] of [month], [year].

____________________________
COUNSEL FOR THE PLAINTIFF

DRAWN AND FILED BY:
NNNN Advocates, [address withheld]''')]
EVIDENCE = [
 ('Caption', CAPTION+'SUMMARY OF EVIDENCE', 'Match the caption and party roles to the case file.'),
 ('Summary', 'The Plaintiff shall adduce evidence to prove {{evidence summary}}.', 'Summarise the evidence to be offered on the pleaded issues; disputed assertions are not findings.'),
 ('Witnesses', 'LIST OF WITNESSES\n\n1. {{principal witness}}.\n2. {{other witnesses}}.', 'Identify actual witnesses and verify any disclosure and leave requirements.'),
 ('Documents', 'LIST OF DOCUMENTS\n\n1. {{purchase agreement}}.\n2. {{payment receipts}}.\n3. {{vehicle photographs}}.\n4. {{demand notice}}.\n5. {{police reference}}.\n6. {{other documents}}.', 'List genuine available records, not invented items. Protect sensitive information and observe court directions on disclosure and annexures.'),
 ('Authorities and close', 'LIST OF AUTHORITIES\n\n{{authorities}}.\n\nDATED at {{place and date}}.\n\n____________________________\nCOUNSEL FOR THE PLAINTIFF\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Verify all authorities and requirements under current law. Leave the signature and date for proper completion.')]
EVIDENCE_EXAMPLE = [('Caption', EXAMPLE_CAPTION+'SUMMARY OF EVIDENCE'), ('Summary', '''The Plaintiff shall adduce evidence that he purchased the vehicle and that the Defendant unlawfully took it away and failed to return it. The Defendant disputes that account.'''), ('Lists', '''LIST OF WITNESSES
1. XXXX, the Plaintiff.
2. Other witnesses, subject to leave of court.

LIST OF DOCUMENTS
1. Purchase agreement.
2. Payment receipts.
3. Photographs of the vehicle.
4. Demand notice.
5. Police case reference, with identifying details withheld.
6. Other documents, subject to leave of court.

LIST OF AUTHORITIES
1. Evidence Act.
2. Civil Procedure Act.
3. Civil Procedure Rules.
4. Other authorities, subject to leave of court. Verify current versions and relevance.'''), ('Close', '''DATED at [place] this [day] of [month], [year].

____________________________
COUNSEL FOR THE PLAINTIFF

DRAWN AND FILED BY:
NNNN Advocates, [address withheld]''')]

# Detailed masked account follows the defence's numbered responses and prayer.
DEFENCE_EXAMPLE = [
 ('Caption', EXAMPLE_CAPTION+'WRITTEN STATEMENT OF DEFENCE'),
 ('Opening and objection', '''1. Save as expressly admitted below, the Defendant denies each allegation of fact in the plaint as if set out and traversed separately.

2. Paragraphs 1 and 2 of the plaint are noted, save that the Defendant's address for service is c/o MMMM Advocates, [address withheld].

3. The Defendant states that a preliminary objection will be raised concerning the competence of the suit, including that it discloses no cause of action, and seeks dismissal or striking out with costs.

4. Paragraph 3 of the plaint is denied. The Defendant avers that the Plaintiff is not entitled to the relief claimed.

5. Paragraphs 4(a) to (c) of the pleading are noted.'''),
 ('Transaction and payments', '''6. In specific reply to paragraphs 4(d) to (i), the Defendant avers:

(a) On or about 6 May 2021, the Defendant introduced the Plaintiff to ZZZZ Ltd, a dealer in new and used vehicles, to purchase a vehicle on credit for UGX 70,000,000. Registration and chassis identifiers are withheld.
(b) The vendor's director requested a deposit of UGX 16,000,000 to release the vehicle and monthly instalments of UGX 4,500,000 towards the purchase price.
(c) The Plaintiff had UGX 11,000,000 and requested that the Defendant lend him UGX 5,000,000 to complete the deposit.
(d) The Plaintiff began using the vehicle but allegedly failed to remit the monthly instalments.
(e) The Plaintiff allegedly paid only UGX 3,000,000 over five months and told the Defendant that the vehicle business had failed and he could not keep up payments.
(f) The Defendant says the Plaintiff returned the vehicle to the vendor and that the Defendant offered to purchase it, which the vendor accepted.
(g) The Defendant alleges that the Plaintiff relinquished his interest and authorised the vendor to sell and transfer the vehicle to the Defendant.
(h) The Defendant undertook to pay the Plaintiff the initial UGX 11,000,000 deposit and says UGX 5,500,000 was remitted through the Plaintiff's wife.
(i) The Defendant says he used the vehicle and made weekly payments to the vendor in cash and by mobile money. Copies of receipts are attached hereto and marked Annexure B.'''),
 ('Further responses', '''7. The Defendant denies unlawfully taking the vehicle from the Plaintiff's driver and puts the Plaintiff to proof.

8. The Defendant says that after negotiations the Plaintiff called his driver, who directed the Defendant to the vehicle and handed over its keys. The Defendant says he then hired the driver, who remained in charge of the vehicle for two months before dismissal.

9. The Defendant denies the identified allegations in paragraphs 4(e) to (i) and puts the Plaintiff to proof.

10. The Defendant avers that he holds the vehicle lawfully and disputes the Plaintiff's allegations.

11. In reply to paragraph 6 of the plaint, the Defendant alleges that the Plaintiff rescinded the contract with the vendor and relinquished his interest after failing to remit instalments.

12. The Defendant denies causing financial loss, inconvenience or mental anguish to the Plaintiff.

13. The Defendant submits to the court's jurisdiction but contends that no cause of action accrued against him and that the suit lacks merit.'''),
 ('Prayer and close', '''WHEREFORE the Defendant prays that the Plaintiff's suit be dismissed with costs.

DATED at [place] this [day] of [month], [year].

____________________________
COUNSEL FOR THE DEFENDANT

LODGED IN THE REGISTRY: [date]
____________________________
DEPUTY REGISTRAR

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]''')]

REPLY_EXAMPLE = [
 ('Caption', EXAMPLE_CAPTION+'REPLY TO WRITTEN STATEMENT OF DEFENCE'),
 ('Opening and responses', '''1. The Plaintiff repeats the contents of his pleading contained in the plaint filed in this Honourable Court.

2. The Defendant's defences and claims in the written statement of defence are, according to the Plaintiff, technical denials and false claims incapable of defeating the Plaintiff's lawful claims.

3. The Plaintiff admits the contents of paragraph 2 of the written statement of defence.

4. In response to paragraph 3 of the written statement of defence, the Plaintiff avers that he has a cause of action against the Defendant which is not misconceived, prolix, frivolous or vexatious, is good in law and is not an abuse of court process. He shall adduce evidence to prove the allegations in the plaint.

5. In response to paragraph 4, the Plaintiff repeats the contents of paragraph 3 of the plaint.

6. The contents of paragraph 5 of the written statement of defence are noted, but the Plaintiff repeats paragraph 4(a) to (c) of the plaint.'''),
 ('Transaction', '''7. In reply to paragraph 6 of the written statement of defence, the Plaintiff avers:

(a) In reply to paragraph 6(a), the Defendant did not introduce him to ZZZZ Ltd to purchase the vehicle, but helped him by acting as guarantor to obtain it.
(b) In reply to paragraph 6(b), the Plaintiff acknowledges that the vendor's director requested a deposit of UGX 16,000,000 to release the vehicle, with the purchase price to be completed in instalments within one year.
(c) The Plaintiff denies the contents of paragraphs 6(d), (e), (f) and (g) of the written statement of defence.
(d) In reply to paragraph 6(h), the Defendant has never paid any money to the Plaintiff. At the time when the Defendant claims to have paid him, the Plaintiff says he was away on a journey to Juba, South Sudan, and there was no formal communication authorising the Defendant to give money to the alleged Plaintiff's wife.
(e) The contents of paragraph 6(i) of the written statement of defence are denied.'''),
 ('Further responses', '''8. In specific response to paragraph 7, the Plaintiff repeats paragraph 4(d) of the plaint.

9. In reply to paragraph 8, the Plaintiff avers that he has never been in negotiations with the Defendant and never instructed his driver to hand the keys to the Defendant. He says he was surprised that the vehicle was removed from the driver and given to another person on the Defendant's orders.

10. In reply to paragraph 9 of the written statement of defence, the Plaintiff repeats paragraph 4(e) to (i) of the plaint.

11. In response to paragraph 10, the Plaintiff avers that the Defendant is illegally holding the suit vehicle and that his action is injudicious and unjust.

12. The contents of paragraph 11 of the written statement of defence are denied.

13. In reply to paragraph 12, the Plaintiff upholds paragraph 7 of the plaint.

14. In reply to paragraph 13, the Plaintiff avers that he has a cause of action against the Defendant and shall adduce evidence to prove the allegations.'''),
 ('Prayer and close', '''WHEREFORE the Plaintiff prays that judgment be entered against the Defendant with the reliefs sought in the plaint.

DATED at [place] this [day] of [month], 2022.

____________________________
COUNSEL FOR THE PLAINTIFF

DRAWN AND FILED BY:
NNNN Advocates, [address withheld]''')]
