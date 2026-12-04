"""Taxation hearing notice issued by court fixing the date and time for taxation of a bill of costs (ECCMIS)."""

CAPTION_TEMPLATE = '''THE REPUBLIC OF UGANDA
IN THE {{court}} AT {{station}}
TAXATION APPLICATION NO. {{application number}} OF {{year}}

{{applicant}} .................................. APPLICANT
VERSUS
{{respondent}} .................................. RESPONDENT

'''
SECTIONS = [
 ('Caption', CAPTION_TEMPLATE + 'TAXATION HEARING NOTICE', 'Verify the taxation application number, the court and station, and the exact description of the parties; confirm the bill of costs to which the notice relates.'),
 ('To the parties', 'To: {{parties and counsel}}.\n\nTAKE NOTICE that the taxation of this case has been fixed for the {{date}} day of {{month}}, {{year}} at {{time}} o\'clock in the fore/afternoon or soon thereafter as the case may be heard in this Court.', 'Insert the date, time and seat of the taxation exactly as the taxing officer directs; state the forenoon/afternoon as applicable; do not amend a court-issued date.'),
 ('Non-appearance', 'If no appearance is made on your behalf by yourself or by a pleader or by someone by law authorised to act for you, the case may be taxed in your absence.', 'The warning about being taxed in absence must be reproduced faithfully; do not weaken it.'),
 ('Given under hand and seal', 'Given under my hand and the Seal of this Court this {{issue date}}.\n\n____________________________\n{{taxing officer}}', 'The notice is signed and sealed by the taxing officer; the applicant or respondent may apply in writing for a change of date if a genuine conflict exists.'),
 ('ECCMIS security code', 'To access this case in ECCMIS for the first time, register to get credentials, then click on the button "Find Case with Security Code" and enter the case number and the security code: {{security code}}.', 'The ECCMIS security code is case-sensitive and confidential; share it only with the parties and their counsel; do not publish it in open filings or on notice boards.'),
 ('Service', 'To be served on:\n{{parties and counsel to be served}}.', 'Serve the notice on the parties and their counsel by the method the court directs (ECCMIS/email/physical); file proof of service before the taxation date.')]

CAPTION = '''THE REPUBLIC OF UGANDA
IN THE CHIEF MAGISTRATE'S COURT OF [STATION] AT [PLACE]
TAXATION APPLICATION NO. [NUMBER] OF [YEAR]

AAAA .................................. APPLICANT
VERSUS
BBBB .................................. RESPONDENT

'''
EXAMPLE = [
 ('Caption', CAPTION + 'TAXATION HEARING NOTICE'),
 ('To the parties', '''To: AAAA
Through [FIRM ONE] Advocates, [address withheld]
And to BBBB
Through [FIRM TWO] Advocates, [address withheld].

TAKE NOTICE that the taxation of this case has been fixed for the [DAY] day of [MONTH], [YEAR] at [TIME] o'clock in the fore/afternoon or soon thereafter as the case may be heard in this Court.'''),
 ('Non-appearance', 'If no appearance is made on your behalf by yourself or by a pleader or by someone by law authorised to act for you, the case may be taxed in your absence.'),
 ('Given under hand and seal', '''Given under my hand and the Seal of this Court this [ISSUE DATE].

____________________________
MAGISTRATE / TAXING OFFICER'''),
 ('ECCMIS security code', 'To access this case in ECCMIS for the first time, register to get credentials, then click on the button "Find Case with Security Code" and enter the case number and the security code: [SECURITY CODE].'),
 ('Service', '''To be served on:
AAAA through [FIRM ONE] Advocates, [address withheld]
BBBB through [FIRM TWO] Advocates, [address withheld]''')]
