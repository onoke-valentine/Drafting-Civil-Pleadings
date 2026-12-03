"""Masked property-rates plaint illustration adapted from a private OCR source."""
SECTIONS = [
 ('Caption', 'THE REPUBLIC OF UGANDA\nIN {{court}}\n(CIVIL DIVISION)\nCIVIL SUIT NO. {{case number}}\n\n{{plaintiff}} ................................ PLAINTIFF\nVERSUS\n{{defendant}} ................................ DEFENDANT\n\nPLAINT', 'Identify the competent court, case number, local authority and proper defendant. Verify jurisdiction and standing.'),
 ('Parties and claim', '1. The Plaintiff is {{authority description}}. Its address for service is {{service address}}.\n\n2. The Defendant is {{defendant description}}. Service shall be effected at {{defendant service details}}.\n\n3. The Plaintiff claims {{claimed debt and relief}}.', 'Identify legal capacities and the specific relief sought. Confirm the correct ratepayer and capacity to sue.'),
 ('Valuation and assessment', '4. The material facts are:\n\n(a) {{authority to levy rates}}.\n(b) {{property and ratepayer}}.\n(c) {{valuation list entry}}. {{valuation annexure}}.\n(d) {{annual assessments}}.', 'Identify the property, applicable valuation list, dates, value and rate. Check exemptions, objections and the authority to levy under current law.'),
 ('Arrears and demand', '5. The Plaintiff alleges {{arrears calculation}}.\n\n6. Interest or other charges are claimed on the basis of {{interest calculation and authority}}.\n\n7. The Plaintiff alleges {{demand and response}}. {{demand annexure}}.', 'Set out each period, principal, payments, adjustments, interest, dates and legal basis. Reconcile the statement with the claim and support it with genuine records.'),
 ('Loss, notice and jurisdiction', '8. The Plaintiff alleges {{additional harm}}.\n\n9. Notice or demand was {{notice details}}.\n\n10. The facts establishing jurisdiction are {{jurisdiction}}.', 'Plead any additional loss with particulars and its legal basis. Verify statutory notice, limitation, jurisdiction and available recovery procedures.'),
 ('Prayer and close', 'WHEREFORE the Plaintiff prays for:\n\n(a) {{rates and interest relief}}.\n(b) {{general or punitive damages}}.\n(c) {{costs and other relief}}.\n\nDATED at {{place and date}}.\n\n____________________________\nCOUNSEL FOR THE PLAINTIFF\n\nDRAWN AND FILED BY:\n{{filing details}}', 'State a supported sum and the basis of interest. General or punitive damages are not automatic: verify their factual and legal basis.')]
EXAMPLE = [
 ('Caption', '''THE REPUBLIC OF UGANDA
IN THE HIGH COURT OF UGANDA AT [COURT STATION]
(CIVIL DIVISION)
CIVIL SUIT NO. [NUMBER] OF 2022

XXXX TOWN COUNCIL ................ PLAINTIFF
VERSUS
YYYY LIMITED ............................. DEFENDANT

PLAINT'''),
 ('Parties and claim', '''1. The Plaintiff is a corporate entity, a town council established under the Local Governments Act with capacity to sue and be sued. Its address for this suit is c/o MMMM Advocates, [address withheld].

2. The Defendant is a private limited company registered under the laws of Uganda. The Plaintiff's advocates undertake to effect service of court process on the Defendant.

3. The Plaintiff's claim against the Defendant is for:

(a) Recovery of UGX 58,064,294, being unpaid property rates and interest for the Defendant's rateable property within the Plaintiff's area.
(b) General and punitive damages.
(c) Costs of the suit.'''),
 ('Cause of action', '''4. The cause of action arose as follows:

(a) The Plaintiff is a local government with powers to value, assess, levy and collect property rates under the Local Governments (Rating) Act, 2005.
(b) The Defendant owns the rateable premises described in the Plaintiff's 2015 valuation register as its district office. A certified extract is attached hereto and marked Annexure A.
(c) The premises were valued at UGX 109,905,000 as the gross rate and UGX 76,933,500 as the rateable value.
(d) The Plaintiff is mandated to charge not more than 12% of the rateable value and charged [assessment amount to be verified] for financial years 2019/2020, 2020/2021 and 2021/2022, including 2% interest for every defaulted month, making the outstanding sum UGX 58,064,294.
(e) The Plaintiff served a demand notice requiring payment, but the Defendant ignored it. A copy is attached hereto and marked Annexure AA.
(f) The Defendant, as owner of the rateable premises, is liable to pay the property rates.
(g) The Plaintiff made several demands for payment without success.

5. The Defendant's refusal to pay prevents it from providing services including road construction and maintenance, street lighting, anti-malaria drains, garbage collection and physical planning.

6. The Plaintiff avers that rates are key to development and contribute 60% of its revenue, and that non-payment affected its operations. It claims general and punitive damages.

7. The Plaintiff issued a notice of intention to sue, which the Defendant ignored.

8. The cause of action arose within the jurisdiction of this Honourable Court.'''),
 ('Prayer and close', '''WHEREFORE the Plaintiff prays for judgment against the Defendant for:

(a) Recovery of UGX 58,064,294 as property rates and interest for the Defendant's rateable property.
(b) General and punitive damages.
(c) Costs of the suit.

DATED at [place] this [day] of [month], 2022.

____________________________
COUNSEL FOR THE PLAINTIFF

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]''')]

EVIDENCE_SECTIONS = [
 ('Caption', 'THE REPUBLIC OF UGANDA\nIN {{court}}\n(CIVIL DIVISION)\nCIVIL SUIT NO. {{case number}}\n\n{{plaintiff}} ................ PLAINTIFF\nVERSUS\n{{defendant}} ................ DEFENDANT\n\nSUMMARY OF EVIDENCE', 'Match the caption and parties to the plaint and court file.'),
 ('Evidence', 'The Plaintiff shall adduce evidence to prove {{evidence summary}}.', 'Summarise the facts the witnesses can prove and reconcile the assessment and account with the pleaded claim.'),
 ('Documents', 'LIST OF DOCUMENTS\n\n{{documents}}', 'List the actual documents, dates and descriptions and comply with disclosure requirements.'),
 ('Witnesses', 'LIST OF WITNESSES\n\n{{witnesses}}', 'Identify available witnesses and the evidence each can give, subject to applicable court requirements.'),
 ('Authorities', 'LIST OF AUTHORITIES\n\n{{authorities}}', 'Verify the current legislation, citations, relevance and any directions concerning authorities.'),
 ('Close', 'DATED at {{place and date}}.\n\n____________________________\nCOUNSEL FOR THE PLAINTIFF\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Complete the actual date and filing details without inventing signatures.')]

EVIDENCE_EXAMPLE = [
 ('Caption', '''THE REPUBLIC OF UGANDA
IN THE HIGH COURT OF UGANDA AT [COURT STATION]
(CIVIL DIVISION)
CIVIL SUIT NO. [NUMBER] OF 2022

XXXX TOWN COUNCIL ................ PLAINTIFF
VERSUS
YYYY LIMITED ............................. DEFENDANT

SUMMARY OF EVIDENCE'''),
 ('Evidence', '''The Plaintiff shall adduce evidence to prove that the Defendant is liable to pay property rates and interest amounting to UGX 58,064,294, which the Defendant has defaulted in paying.'''),
 ('Documents', '''LIST OF DOCUMENTS

1. Valuation extract.
2. Notice of intention to sue.
3. Any other document with leave of court.'''),
 ('Witnesses', '''LIST OF WITNESSES

1. The Plaintiff's officers.
2. Any other witness with leave of court.'''),
 ('Authorities', '''LIST OF AUTHORITIES

1. The Constitution of the Republic of Uganda, 1995.
2. The Local Governments (Rating) Act, 2005.
3. The Local Governments (Rating) Regulations.
4. The Evidence Act.
5. The Local Governments Act.
6. Any other authority with leave of court.'''),
 ('Close', '''DATED at [place] this [day] of [month], 2022.

____________________________
COUNSEL FOR THE PLAINTIFF

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]''')]
