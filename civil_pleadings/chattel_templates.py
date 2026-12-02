"""Private-source drafting structures and redacted OCR-informed illustrations."""
SUMMONS = [
 ('Caption','THE REPUBLIC OF UGANDA\nIN {{court}}\nORIGINATING SUMMONS NO. {{case number}}\n\nBETWEEN\n{{plaintiff}} ................................ PLAINTIFF\nAND\n{{defendant}} .............................. DEFENDANT\n\nORIGINATING SUMMONS\n(Arising out of {{transaction}}; brought under {{procedural basis}})','Identify the court, parties, transaction and current applicable procedure. Verify the historical source citation before relying on it.'),
 ('Addressee and capacity','TO: {{defendant}}\n\nWHEREAS {{plaintiff}} of {{plaintiff address}}, who claims an interest as {{mortgage interest}}, has applied for the determination of the following questions:','Identify the recipient, service address and the applicant’s claimed interest; do not assume the claim is established.'),
 ('Questions and grounds','1. Whether {{foreclosure question}}, based on the following facts:\n\n(a) {{principal facility}}.\n(b) {{insurance facility}}.\n(c) {{security particulars}}.\n(d) {{alleged default}}.\n(e) {{claimed balance}}.\n\n2. Whether {{sale question}}.\n\n3. Whether {{possession question}}.','Set out each question and supporting material fact accurately; verify arithmetic, security, applicable notices and available remedies.'),
 ('Attendance and issuance','YOU ARE REQUIRED, if you desire to be heard, to appear personally or by advocate on {{hearing details}}, when the court may make such orders as it considers appropriate.\n\nDATED: {{date}}\n\n{{signature}}\nCOUNSEL FOR THE PLAINTIFF\n\nLODGED IN THE REGISTRY: {{registry details}}\n\n{{court seal}}\nMAGISTRATE','Use the court-fixed hearing details and leave issuance and signature to the authorised person. Do not invent a seal.'),
 ('Filing address','DRAWN AND FILED BY:\n{{filing address}}','Use the actual drafter and address only in a real filing.'),
]
AFFIDAVIT = [
 ('Caption','THE REPUBLIC OF UGANDA\nIN {{court}}\nORIGINATING SUMMONS NO. {{case number}}\n\nBETWEEN\n{{plaintiff}} ................................ PLAINTIFF\nAND\n{{defendant}} .............................. DEFENDANT\n\nAFFIDAVIT IN SUPPORT','Match the originating summons and party roles.'),
 ('Deponent','I, {{deponent}} of {{deponent address}}, do solemnly swear or affirm and state as follows:\n\n1. That I am {{deponent capacity}} and make this affidavit in that capacity.','Identify the person with knowledge, employment or other capacity, and actual authority.'),
 ('Loan and security','2. The principal credit facility and repayment terms are {{principal facility}}. Copies of {{principal records}} are attached and marked {{principal annexures}}.\n\n3. The insurance premium facility and repayment terms are {{insurance facility}}. Copies of {{insurance records}} are attached and marked {{insurance annexures}}.\n\n4. Repayment was secured by {{security particulars}}. A copy of {{security record}} is attached and marked {{security annexure}}.','Give dates and terms supported by records. Attach genuine documents as annexures and label them consistently; do not fabricate attachments.'),
 ('Default and statements','5. The alleged default is {{alleged default}}.\n\n6. The demand notices and dates are {{demand details}}. Copies are attached and marked {{demand annexures}}.\n\n7. Insurance facility payments and balance are {{insurance balance}}. The statement is attached and marked {{insurance statement annexure}}.\n\n8. Principal facility payments and balance are {{principal balance}}. The statement is attached and marked {{principal statement annexure}}.\n\n9. The claimed total and basis for enforcement are {{claimed balance}}.','Check every date, payment, balance, calculation and annexure label against actual records. The OCR source contains inconsistent dates and amounts requiring verification.'),
 ('Belief and legal advice','10. The relevant facts concerning possession are {{possession facts}}.\n\n11. The factual basis of the claimed entitlement is {{entitlement facts}}.\n\n12. I am advised by {{adviser}} and believe the advice to be true that the questions are {{questions}}.\n\n13. The advice regarding the procedure is {{procedure advice}}.\n\n14. The factual grounds for this application are {{grounds}}.\n\n15. I make this affidavit in support of the originating summons.\n\n16. The matters stated are true to my knowledge and belief except where the source of information is disclosed.','Separate personal knowledge from belief and legal advice. Only include truthful advice actually received, identifying the source.'),
 ('Jurat and filing','SWORN / AFFIRMED by {{deponent}} at {{jurat}}\n\n________________________\nDEPONENT\n\nBEFORE ME:\n{{commissioner}}\nCOMMISSIONER FOR OATHS\n\nDRAWN AND FILED BY:\n{{filing address}}','Complete the jurat before an authorised commissioner and insert the actual filing details. No signature or oath is supplied.'),
]

def section_records(sections):
    import re
    pattern = re.compile(r'\{\{([^{}]+)\}\}')
    return [{'id':f'section-{i}','heading':heading,'text':text,'fields':pattern.findall(text),'instruction':instruction} for i,(heading,text,instruction) in enumerate(sections,1)]

SUMMONS_EXAMPLE = [('Caption', '''THE REPUBLIC OF UGANDA
IN THE CHIEF MAGISTRATE'S COURT OF [COURT STATION] AT [COURT STATION]
ORIGINATING SUMMONS NO. [NUMBER] OF [YEAR]

BETWEEN
XXXX LTD ........................................ PLAINTIFF
AND
YYYY ............................................... DEFENDANT

ORIGINATING SUMMONS
(Arising out of a chattel mortgage transaction: procedural basis to be verified)'''),('Application', '''TO: YYYY

WHEREAS XXXX LTD of c/o MMMM & Co. Advocates, [address withheld], who claims to be interested in this matter as a legal mortgagee, has applied for determination of the following questions:

1. Whether the Plaintiff as a legal mortgagee of motor vehicle registration [masked], engine number [masked], chassis number [masked], year of manufacture 2008, is entitled to foreclose and sell the mortgaged property belonging to the Defendant as registered proprietor, to recover principal, interest and incidental charges, based on the following:

(a) In [year to be verified], the Plaintiff advanced a credit facility of UGX 10,941,500, capitalised, payable in 12 equal monthly instalments of UGX 1,368,154 each.
(b) The Defendant further obtained an insurance premium loan of UGX 1,232,899.28, capitalised, repayable in 12 monthly instalments of UGX 127,399.58 each.
(c) The facilities were secured with the motor vehicle and the Plaintiff registered a caveat.
(d) The Defendant allegedly defaulted in payment of principal and interest.
(e) The Plaintiff claims the Defendant is indebted in the sum of UGX 8,461,972.97.

2. Whether the Plaintiff is entitled to sell the chattel mortgaged property by private treaty or public auction to recover the sum due and related costs or expenses.

3. Whether the Defendant or persons claiming under him must hand over possession to the Plaintiff or purchaser, or whether the Plaintiff may manage, lease, charter, operate or otherwise use the property to recover the outstanding sums.'''),('Close', '''YOU ARE REQUIRED, if you desire to be heard, to appear personally or by advocate at this court on [date and time to be fixed], when the court will proceed to make such orders as it considers just.

DATED: [date]

____________________________
MMMM & Co. Advocates
COUNSEL FOR THE PLAINTIFF

LODGED IN THE REGISTRY: [date]
____________________________
MAGISTRATE

DRAWN AND FILED BY:
MMMM & Co. Advocates
[address withheld]''')]

AFFIDAVIT_EXAMPLE = [('Caption', SUMMONS_EXAMPLE[0][1].replace('ORIGINATING SUMMONS\n(Arising out of a chattel mortgage transaction: procedural basis to be verified)', 'AFFIDAVIT IN SUPPORT')),('Opening', '''I, ZZZZ, c/o MMMM & Co. Advocates, [address withheld], do solemnly swear and state as follows:

1. That I am a portfolio manager in the Plaintiff company, duly authorised, and depone this affidavit in that capacity.'''),('Facilities and security', '''2. That in [year to be verified], the Plaintiff advanced a credit facility of UGX 10,941,500, capitalised, payable in 12 equal monthly instalments of UGX 1,368,154 each. Copies of the loan application, offer letter and mortgage deed are attached and marked Annexures A1, A2 and A3.

3. That the Defendant obtained an insurance premium loan facility of UGX 1,232,899.28, capitalised, repayable in 12 monthly instalments of UGX 127,399.58 each. Copies of the application and offer are attached and marked Annexures B1 and B2.

4. That the Defendant secured repayment by a chattel mortgage over motor vehicle registration [masked], engine number [masked], chassis number [masked], year of manufacture 2008. A copy of the logbook with the Plaintiff's caveat is attached and marked Annexure C.'''),('Default and balance', '''5. That in breach of the loan agreement, the Defendant did not service the facilities on the due dates and the loans were often in arrears.

6. That the Plaintiff issued demand notices on [dates to be verified], which the Defendant allegedly ignored. Copies are attached and marked Annexures D1 and D2.

7. That the Defendant paid UGX 892,503.20 towards the insurance facility and UGX 636,291.73 remained unpaid. The insurance loan statement is attached and marked Annexure E.

8. That the Defendant paid UGX 10,509,313.75 towards the principal facility and UGX 7,825,681.24 remained unpaid. The loan statement is attached and marked Annexure F.

9. That the Plaintiff commenced proceedings to foreclose under the mortgage agreement to recover outstanding sums and interest stated as UGX 8,461,972.97. Reference is made to Annexures E and F above.'''),('Grounds and verification', '''10. That I believe that upon sale the registered owner or persons claiming under him should hand over possession to the Plaintiff or purchaser.

11. That I believe the Plaintiff is entitled to seek foreclosure and sale to recover the outstanding amounts.

12. That I am advised by MMMM & Co. Advocates, whose advice I believe, that the court can determine the questions of foreclosure, sale and possession as set out in the originating summons.

13. That I am further advised by the said advocates, and believe, that the matters are suitable for the procedure chosen.

14. That I believe the application is supported by the facts and the law.

15. That I swear this affidavit in support of the originating summons.

16. That the matters stated are true to the best of my knowledge and belief, save for matters based on information from sources disclosed.'''),('Jurat', '''SWORN by ZZZZ at [place] this [day] of [month], [year].

____________________________
DEPONENT

BEFORE ME:
____________________________
COMMISSIONER FOR OATHS

DRAWN AND FILED BY:
MMMM & Co. Advocates
[address withheld]''')]
