"""Summary plaint for recovery of an insurance premium balance."""
SECTIONS = [
 ('Caption', 'THE REPUBLIC OF UGANDA\nIN {{court}}\nCIVIL SUIT NO. {{case number}}\n\n{{plaintiff}} ................ PLAINTIFF\nVERSUS\n{{defendant}} ................ DEFENDANT\n\nSUMMARY SUIT\n{{procedural basis}}', 'Identify the court and parties and verify that summary procedure is available for the claim.'),
 ('Parties and claim', '1. The Plaintiff is {{plaintiff description}}. Its address for service is {{service address}}.\n\n2. The Defendant is {{defendant description}}. Service shall be effected as follows: {{defendant service}}.\n\n3. The Plaintiff claims {{claim}}.', 'Verify the identities, capacities, service and the liquidated sum claimed.'),
 ('Policy and account', '4. The Plaintiff’s cause of action arose as follows:\n\n(a) {{policy and period}}. {{policy annexure}}.\n(b) {{premium and charges}}. {{debit note annexure}}.\n(c) {{payments and balance}}. {{statement annexure}}.', 'State the policy, period, premiums and charges, payments and balance chronologically. Verify each amount and attach authentic records only.'),
 ('Demand and jurisdiction', '5. {{demand and response}}.\n\n6. {{notice details}}.\n\n7. The cause of action arose {{jurisdiction}}.', 'Verify the demands, any notice, territorial and monetary jurisdiction and applicable procedure.'),
 ('Prayer and close', 'WHEREFORE the Plaintiff prays for:\n\n(a) {{outstanding sum}}.\n(b) {{interest}}.\n(c) {{costs}}.\n\nDATED at {{place and date}}.\n\n____________________________\nCOUNSEL FOR THE PLAINTIFF\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Plead the debt, interest and costs on their verified factual and legal basis.')]

EXAMPLE = [
 ('Caption', '''THE REPUBLIC OF UGANDA
IN THE CHIEF MAGISTRATE'S COURT AT [COURT STATION]
CIVIL SUIT NO. [NUMBER] OF [YEAR]

XXXX INSURANCE COMPANY LTD .......... PLAINTIFF
VERSUS
YYYY TRANSPORT COMPANY LTD .......... DEFENDANT

SUMMARY SUIT
(Under summary procedure)'''),
 ('Parties and claim', '''1. The Plaintiff is a company incorporated in Uganda carrying on insurance business. Its address for service is c/o MMMM Advocates, [address withheld].

2. The Defendant is an incorporated company carrying on transportation business. The Plaintiff's advocates undertake to effect service of court process upon it.

3. The Plaintiff's claim against the Defendant is for UGX 22,596,242, interest and costs of the suit.'''),
 ('Policy and payments', '''4. The Plaintiff's cause of action against the Defendant arose as follows:

(a) On or about 23 July 2019 the Defendant took out a comprehensive insurance policy for a motor vehicle for the period from 23 July 2019 to 22 July 2020 and was issued a certificate of insurance. A copy of the certificate is attached hereto and marked Annexure SEK 1.

(b) The entire cost of the policy, including premium, training levy, stamp duty, sticker fees and VAT, was UGX 34,596,242. A copy of the debit note is attached hereto and marked Annexure SEK 2.

(c) The Defendant made part payment of UGX 12,000,000, leaving a balance of UGX 22,596,242 due and owing. A copy of the account statement is attached hereto and marked Annexure SEK 3.

5. The Plaintiff demanded payment of the said sum, but the Defendant has failed, refused or neglected to pay it.

6. The Defendant has no valid defence to the Plaintiff's claim.

7. Notice of intention to sue was communicated to the Defendant, which ignored it. A copy is attached hereto and marked Annexure SEK 4.

8. The cause of action arose within the jurisdiction of this Honourable Court.'''),
 ('Prayer and close', '''WHEREFORE the Plaintiff prays for a decree against the Defendant for:
(a) UGX 22,596,242 being the outstanding amount.
(b) Interest on (a) from the date of filing until payment in full.
(c) Costs of the suit.

DATED at [place] this [day] of [month], [year].

____________________________
COUNSEL FOR THE PLAINTIFF

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]''')]
