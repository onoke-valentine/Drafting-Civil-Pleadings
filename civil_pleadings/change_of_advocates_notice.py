"""Notice of change of advocates (taking over conduct of a matter)."""

CAPTION_TEMPLATE = '''THE REPUBLIC OF UGANDA
IN THE {{court}} AT {{station}}
{{proceedings number}}
(ARISING FROM {{underlying proceedings}})

{{plaintiff}} ............................ PLAINTIFF
VERSUS
{{defendant}} ............................ DEFENDANT

'''
SECTIONS = [
 ('Caption', CAPTION_TEMPLATE + 'NOTICE OF CHANGE OF ADVOCATES', 'Verify the court, the proceedings number and the underlying proceedings; confirm the exact description of the party instructing the incoming firm and the party order as it appears on the record.'),
 ('Notice of taking over', 'TAKE NOTICE that we {{incoming firm}} C/o {{incoming firm}}, {{incoming firm address}}, have been instructed by the {{instructing party}} to take over from {{former firm}}, the conduct of this suit and all related matters.', 'Name the incoming firm exactly as it appears on the roll, the postal and physical address for service, the capacity of the instructing party (plaintiff, respondent, applicant and so on) and the date on which instructions were received.'),
 ('Service address clause', 'Any notice, correspondence and/or court process in this matter should be served on us at the address provided below.', 'Give one service address only; confirm it is staffed during business hours; do not leave service to an email address unless the court has directed electronic service.'),
 ('Dated and signed', 'DATED at {{place}} this {{day}} day of {{month}}, {{year}}.\n\n____________________________\n{{incoming firm}}\nADVOCATES FOR THE {{instructing party}}', 'The notice is signed by the incoming firm; date it on the day of filing; keep evidence of service on the former firm and the other side.'),
 ('To be served on', 'To be served on:\n\n{{other side firm}},\n{{other side address}}.\n\nCOPY TO: {{former firm}},\n{{former firm address}}.', 'Serve the notice on the other side\'s counsel and copy the former firm; file a copy on the court record; obtain proof of service for the file.')]

CAPTION = '''THE REPUBLIC OF UGANDA
IN THE CHIEF MAGISTRATE'S COURT OF [STATION] AT [PLACE]
MISCELLANEOUS APPLICATION NO. [NUMBER] OF [YEAR]
(ARISING FROM CIVIL SUIT NO. [NUMBER] OF [YEAR])

AAAA ............................ PLAINTIFF
VERSUS
BBBB ............................ DEFENDANT

'''
EXAMPLE = [
 ('Caption', CAPTION + 'NOTICE OF CHANGE OF ADVOCATES'),
 ('Notice of taking over', 'TAKE NOTICE that we [FIRM ONE] Advocates C/o [FIRM ONE] Advocates, [address withheld], have been instructed by the Plaintiff/Respondent herein to take over from [FIRM TWO], the conduct of this suit and all related matters.'),
 ('Service address clause', 'Any notice, correspondence and/or court process in this matter should be served on us at the address provided below.'),
 ('Dated and signed', '''DATED at [PLACE] this [DAY] day of [MONTH], [YEAR].

____________________________
[FIRM ONE] Advocates
ADVOCATES FOR THE PLAINTIFF'''),
 ('To be served on', '''To be served on:

[FIRM TWO],
[address withheld].

COPY TO: [FORMER FIRM],
[address withheld].''')]
