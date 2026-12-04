"""Notice of presentation of a constitutional petition to the Attorney General."""

CAPTION_TEMPLATE = '''THE REPUBLIC OF UGANDA
IN {{court}}
{{petition number}}
{{originating proceedings}}

{{petitioner}} .................................. PETITIONER
VERSUS
{{respondent}} .................................. RESPONDENT

'''
SECTIONS = [
 ('Caption', CAPTION_TEMPLATE + 'NOTICE OF PRESENTATION', 'Verify the court, the petition number as allocated, and the originating proceedings (the criminal case numbers or other matters from which the petition arises) exactly as they appear on the petition; confirm the petition was lodged before this notice is issued.'),
 ('Notice to respondent', 'TO: THE {{respondent title}}\n\nWhereas the above petitioner has instituted the petition particulars of which are set out in the copy of the petition attached hereto.\n\nYou are hereby required to file an answer to the said petition within {{number of days}} days.', 'The respondent is the Attorney General as the respondent to a constitutional petition against the government; verify the copy of the petition attached is the complete filed petition with annexures; the seven-day period is the default under the Constitutional Petitions Rules and must be verified against the current rules as at the date of issue.'),
 ('Default', 'Should you fail to file the said answer, the petition may proceed and judgment may be given in your absence.', 'Reproduce the default warning faithfully; do not soften or omit it.'),
 ('Issue and seal', 'Given under my hand and seal of the court this {{day}} day of {{month}}, {{year}}.\n\n____________________________\nREGISTRAR', 'The notice may only be signed and sealed by the Registrar of the court; do not generate a signed or sealed notice; the signature and seal are the court\'s; serve on the Attorney General promptly with proof of service, otherwise the time for the answer may not begin to run.')]

CAPTION = '''THE REPUBLIC OF UGANDA
IN {{court}}
{{petition number}}
{{originating proceedings}}

{{petitioner}} .................................. PETITIONER
VERSUS
{{respondent}} .................................. RESPONDENT

'''
EXAMPLE = [
 ('Caption', CAPTION + 'NOTICE OF PRESENTATION'),
 ('Notice to respondent', '''TO: THE ATTORNEY GENERAL OF THE REPUBLIC OF UGANDA

Whereas the above petitioner has instituted the petition particulars of which are set out in the copy of the petition attached hereto.

You are hereby required to file an answer to the said petition within seven (7) days.'''),
 ('Default', 'Should you fail to file the said answer, the petition may proceed and judgment may be given in your absence.'),
 ('Issue and seal', '''Given under my hand and seal of the court this [day] day of [month], 20[year].

____________________________
REGISTRAR''')]
