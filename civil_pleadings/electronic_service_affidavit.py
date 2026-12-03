"""Affidavit of service of suit papers by electronic message."""

SECTIONS = [
 ('Caption', 'THE REPUBLIC OF UGANDA\nIN {{court}}\nCIVIL SUIT NO. {{case number}}\n\n{{plaintiff}} ................ PLAINTIFF\nVERSUS\n{{defendant}} ................ DEFENDANT\n\nAFFIDAVIT OF SERVICE', 'Match the caption to the filed case and identify the person served.'),
 ('Introduction and capacity', 'I, {{deponent}}, of {{address and occupation}}, do hereby {{oath or affirmation}} and state as follows:\n\n1. THAT {{capacity and authority}}. {{process server certificate annexure}}.', 'Identify the server, capacity, relevant authority and any genuine certificate. Complete an oath or affirmation only when actually administered.'),
 ('Instructions and contact', '2. THAT {{instructions, time and documents}}.\n\n3. THAT {{contact details and source}}.\n\n4. THAT {{information received, informant and belief}}. {{contact record annexure}}.', 'Identify the documents, instruction, source of the contact and what is personal knowledge or information and belief. Protect personal contact details.'),
 ('Identification and service', '5. THAT {{steps to identify recipient}}.\n\n6. THAT {{method, date, time, address and documents sent}}. {{service evidence annexure}}.\n\n7. THAT {{delivery and opening evidence}}.', 'Describe precisely what was done and observed. Preserve contemporaneous records and verify the legal basis and any court order for this method; delivery or opening does not automatically prove valid service.'),
 ('Purpose and truth', '8. THAT {{purpose}}.\n\n9. THAT {{truth statement}}.', 'State the purpose of the affidavit and the deponent’s true knowledge and belief without making a judicial finding.'),
 ('Jurat and filing', '{{sworn or affirmed}} by {{deponent}}\nat {{jurat place and date}}\n\n____________________________\nDEPONENT\n\nBEFORE ME:\n____________________________\nCOMMISSIONER FOR OATHS\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Do not fabricate a signature, jurat, date or oath; verify filing and execution requirements.')]

EXAMPLE = [
 ('Caption', '''THE REPUBLIC OF UGANDA
IN THE CHIEF MAGISTRATE'S COURT AT [COURT STATION]
CIVIL SUIT NO. [NUMBER] OF 2026

XXXX ................................ PLAINTIFF
VERSUS
YYYY T/A ZZZZ ....................... DEFENDANT

AFFIDAVIT OF SERVICE'''),
 ('Oath and capacity', '''I, NNNN, a court process server attached to MMMM Advocates, [address withheld], do hereby affirm and state as follows:

1. THAT I am a clerk and process server working with MMMM Advocates and competent to affirm this affidavit. A copy of my certificate of court process server is attached hereto and marked Annexure A.'''),
 ('Instructions and contact', '''2. THAT on 11 September 2026 at about 11 a.m. I was instructed by counsel in personal conduct to serve the Defendant with the special plaint and summons in summary suit in this suit.

3. THAT I obtained the Defendant's telephone contact registered with WhatsApp, which was indicated on the tenancy agreement between the Plaintiff and Defendant.

4. THAT I am informed by counsel in personal conduct, which information I believe to be true, that the Defendant always used that contact to communicate with counsel during the tenancy. The front page of the tenancy agreement is attached hereto and marked Annexure B.'''),
 ('Identification and service', '''5. THAT I disguised myself as a person looking for a job at a bar to confirm that I was communicating with the Defendant, the proprietor of the business.

6. THAT upon confirming that it was him, I sent him the plaint and summons via WhatsApp. Copies of screenshots are attached hereto and marked Annexure C.

7. THAT the documents were opened by the Defendant and the WhatsApp information button confirms this.

8. THAT I affirm this affidavit as proof of service upon the Defendant.

9. THAT what is stated above is true and correct to the best of my knowledge and belief.'''),
 ('Jurat', '''AFFIRMED by NNNN
at [place] this [day] of [month], [year]

____________________________
DEPONENT

BEFORE ME:
____________________________
COMMISSIONER FOR OATHS

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]''')]
