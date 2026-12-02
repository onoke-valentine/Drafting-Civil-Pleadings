"""Masked illustration drawn from an OCR-extracted private plaint."""
SECTIONS = [
 ('Caption', 'THE REPUBLIC OF UGANDA\nIN {{court}}\n(CIVIL DIVISION)\nCIVIL SUIT NO. {{case number}}\n\n{{plaintiffs}}\n(SUING AS ADMINISTRATORS OF THE ESTATE OF {{deceased}}) .... PLAINTIFFS\nVERSUS\n{{defendant}} ................................ DEFENDANT\n\nPLAINT', 'Insert the appropriate court, case number, parties and representative capacity. Verify standing, jurisdiction and the proper defendant.'),
 ('Parties and claim', '1. The Plaintiffs are {{plaintiffs description and capacity}}. Their address for service is {{service address}}.\n\n2. The Defendant is {{defendant description}}. Service shall be effected at {{defendant service details}}.\n\n3. The Plaintiffs claim {{claim}}.', 'Identify the administrators and bank accurately, state service particulars and specify the information or access sought.'),
 ('Administration and account', '4. The material facts are:\n\n(a) {{letters of administration}}. {{administration annexure}}.\n(b) {{account details}}.\n(c) {{initial request and verification}}.', 'Establish authority from the actual grant and identify the relevant account securely. Avoid exposing account numbers in a public illustration.'),
 ('Correspondence and response', '5. The Plaintiffs allege {{first response}}.\n\n6. The Plaintiffs subsequently requested {{subsequent request}}. {{request annexure}}.\n\n7. The Defendant responded {{bank response}}. {{response annexure}}.\n\n8. The Plaintiffs replied {{follow-up}}. {{follow-up annexure}}.\n\n9. The Plaintiffs allege {{refusal or failure}}.', 'Set out the sequence and substance of communications accurately. Attach appropriate authentic correspondence as annexures and verify each label.'),
 ('Loss, notice and jurisdiction', '10. The Plaintiffs allege {{inconvenience and loss}}.\n\n11. Notice or demand was {{notice details}}.\n\n12. The facts establishing jurisdiction are {{jurisdiction}}.', 'Plead material facts and any actual loss. Verify notice requirements, limitation, jurisdiction and the legal basis for each remedy.'),
 ('Prayer and close', 'WHEREFORE the Plaintiffs pray for:\n\n(a) {{account information or access order}}.\n(b) {{general damages}}.\n(c) {{punitive or exemplary damages}}.\n(d) {{costs and other relief}}.\n\nDATED at {{place and date}}.\n\n____________________________\nCOUNSEL FOR THE PLAINTIFFS\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Frame a precise and practicable order. Punitive or exemplary damages are not automatic: verify the facts and legal basis before claiming them.')]
EXAMPLE = [
 ('Caption', '''THE REPUBLIC OF UGANDA
IN THE HIGH COURT OF UGANDA AT [COURT STATION]
(CIVIL DIVISION)
CIVIL SUIT NO. [NUMBER] OF [YEAR]

1. XXXX
2. YYYY
(SUING AS ADMINISTRATORS OF THE ESTATE OF ZZZZ) .... PLAINTIFFS
VERSUS
NNNN BANK LTD ................................ DEFENDANT

PLAINT'''),
 ('Parties and claim', '''1. The Plaintiffs are adults and administrators of the estate of ZZZZ. Their address for service is c/o MMMM Advocates, [address withheld].

2. The Defendant is a bank incorporated under the laws of Uganda with capacity to sue and be sued. The Plaintiffs’ advocates undertake to effect service.

3. The Plaintiffs seek an order for relevant information about, and/or access to, the deceased’s account, general damages, punitive or exemplary damages and costs.'''),
 ('Authority and request', '''4. The Plaintiffs allege that:

(a) They obtained letters of administration from the High Court in respect of the deceased’s estate. A copy is referred to as Annexure A. The estate value, grant reference and dates are withheld.
(b) The deceased operated an account with the Defendant. The account number and branch are withheld.
(c) The Plaintiffs approached the Defendant for relevant information and/or access. They say they paid the charges requested for verification of the letters of administration, but the Defendant did not provide the information or access.'''),
 ('Follow-up correspondence', '''5. The Plaintiffs say their advocates again requested the information and/or access. The correspondence is referred to as Annexure B.

6. The Defendant’s legal team allegedly asked the Plaintiffs by email to visit a branch and pay verification fees so that account information could be provided. The email is referred to as Annexure C.

7. The Plaintiffs say they responded that they had already contacted a branch and paid the required fees, but had not received the information or access. Their reply is referred to as Annexure D.

8. The Plaintiffs allege that the Defendant continued to refuse or ignore their request despite reminders.'''),
 ('Notice and relief', '''9. The Plaintiffs allege that they were greatly inconvenienced and claim general and punitive or exemplary damages. The legal and factual basis for each remedy must be verified.

10. The Plaintiffs say notice of intention to sue was communicated but ignored, and that the cause of action arose within this court’s jurisdiction.

WHEREFORE the Plaintiffs pray for:
(a) An order directing the Defendant to provide relevant account information and/or access.
(b) General damages.
(c) Punitive or exemplary damages.
(d) Costs.

DATED at [place] this [day] of [month], [year].

____________________________
COUNSEL FOR THE PLAINTIFFS

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]''')]

EXAMPLE = [
 ('Caption', '''THE REPUBLIC OF UGANDA
IN THE HIGH COURT OF UGANDA AT [COURT STATION]
(CIVIL DIVISION)
CIVIL SUIT NO. [NUMBER] OF 2022

1. XXXX
2. YYYY
(SUING AS ADMINISTRATORS OF THE ESTATE OF ZZZZ) .... PLAINTIFFS
VERSUS
NNNN BANK LTD ................................ DEFENDANT

PLAINT'''),
 ('Parties and claim', '''1. The Plaintiffs are adult Ugandans of sound mind. Their address for service is c/o MMMM Advocates, [address withheld].

2. The Defendant is a body corporate under the laws of Uganda with capacity to sue and be sued in its own name. The Plaintiffs' advocates undertake to effect service of court process.

3. The Plaintiffs claim:
(a) An order directing the Defendant to furnish information about and/or access to the deceased's account.
(b) General damages.
(c) Punitive or exemplary damages.
(d) Costs of the suit.'''),
 ('Facts', '''4. The facts constituting the Plaintiffs' claim arose as follows:

(i) The Plaintiffs are administrators of the deceased's estate, valued at over UGX 50,000,000, having obtained letters of administration from the High Court. A copy of the grant is attached as Annexure A. Identifying details of the grant and estate are withheld.
(ii) The deceased operated an account with the Defendant. The account number is withheld.
(iii) In December 2021 the Plaintiffs approached the Defendant's branch seeking relevant information about and/or access to the account. The bank advised them to pay charges for verification of the grant at the High Court, which they did.
(iv) The Defendant nevertheless refused and/or neglected to furnish the information and/or access.
(v) In March 2022 the Plaintiffs, through their advocates, again communicated with the Defendant requesting the information and/or access. The communication is attached as Annexure B.
(vi) The Defendant's legal team emailed the Plaintiffs on 21 March, asking them to go to a branch and pay the verification fees so they could be furnished with account information. The email is attached as Annexure C.
(vii) By correspondence dated 29 March 2022 the Plaintiffs notified the Defendant that they had contacted the branch in December 2021 and paid the required fees, but still had not received the information and/or access. The correspondence is attached as Annexure D.
(viii) The Plaintiffs allege that despite repeated reminders the Defendant has refused and/or ignored their request.

5. The Plaintiffs allege great inconvenience from being denied access and/or relevant information and claim general and punitive damages.

6. Notice of intention to sue was communicated to the Defendant but ignored.

7. The cause of action arose within the jurisdiction of this Honourable Court.'''),
 ('Prayer and close', '''WHEREFORE the Plaintiffs pray for judgment against the Defendant for:
(a) An order directing the Defendant to furnish information about and/or access to the deceased's account.
(b) General damages.
(c) Punitive or exemplary damages.
(d) Costs of the suit.

DATED at [place] this [day] of [month], 2022.

____________________________
COUNSEL FOR THE PLAINTIFFS

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]''')]
