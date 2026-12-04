"""Representative action chamber summons before an intended suit (Order 1 rule 8 CPR)."""

CAPTION_TEMPLATE = '''THE REPUBLIC OF UGANDA
IN THE {{court}} AT {{station}}
MISCELLANEOUS CAUSE NO. {{cause number}} OF {{year}}
(IN THE MATTER OF {{subject matter}})
(IN THE MATTER OF A REPRESENTATIVE ACTION)

{{intending plaintiffs}} .................................. APPLICANTS/INTENDING PLAINTIFFS
VERSUS
{{respondents}} .................................. RESPONDENTS/INTENDING DEFENDANTS

'''
SECTIONS = [
 ('Caption', CAPTION_TEMPLATE + 'CHAMBER SUMMONS\n(Under Order 1 rule 8 of the Civil Procedure Rules and section 98 Civil Procedure Act)', 'Verify the cause number, the parties and capacity, the intended suit and the exact land, asset or claim to which the representative action relates.'),
 ('Application and orders sought', 'TAKE NOTICE that this honourable court shall be moved on the {{hearing day}} day of {{hearing month}}, {{hearing year}} at {{hearing time}} or as soon afterwards as {{applicant counsel}} may be heard on orders that:\n\na) A representative order be granted to the applicant to sue on behalf of {{class description}} having the same interest in the intended suit;\n\nb) Costs of this application be provided for.', 'State the representative order sought precisely; the class must be identified by common interest, not by an open-ended list of names; verify the current rule.'),
 ('Grounds', 'TAKE NOTICE that the grounds of this application, supported by the affidavit of {{authorised deponent}}, are briefly:\n\n1. The applicants are {{applicant description}} with capacity to sue and are authorised by {{authority source}}.\n\n2. The respondents have {{impugned conduct}} concerning {{subject matter}}.\n\n3. The persons affected are {{number affected}} and they have the same claim or action against the respondents, seeking the same relief.\n\n4. A representative action would be more expeditious and convenient than separate suits by each affected person.\n\n5. The applicants are in lawful possession or are entitled to the subject matter and the respondents have acted without colour of right.', 'Link each ground to annexed evidence; identify the authority to sue for the class; show how the same interest and same relief are established.'),
 ('Evidence and hearing', 'The application is supported by the affidavit of {{authorised deponent}}, which shall be read and relied upon at the hearing.\n\nThe applicants rely on {{annexures}}.\n\nThe application shall be served on {{service}} or as the court directs, at {{hearing details}}.', 'Annex the authority, search or title, meeting minutes, notice or publication and any expert advice; service and hearing date must match the court’s directions.')]
CAPTION = '''THE REPUBLIC OF UGANDA
IN THE {{court}} AT [STATION]
MISCELLANEOUS CAUSE NO. [NUMBER] OF 20[YEAR]
(IN THE MATTER OF LAND AT [LOCATION])
(IN THE MATTER OF A REPRESENTATIVE ACTION)

1. AAAA
2. BBBB
3. CCCC .................................. APPLICANTS/INTENDING PLAINTIFFS
VERSUS
1. DDDD
2. EEEE .................................. RESPONDENTS/INTENDING DEFENDANTS

'''
EXAMPLE = [
 ('Caption', CAPTION + 'CHAMBER SUMMONS\n(Under Order 1 rule 8 of the Civil Procedure Rules and section 98 Civil Procedure Act)'),
 ('Application and orders sought', 'TAKE NOTICE that this honourable court shall be moved on the [day] day of [month], 20[year] at [time] or as soon afterwards as [COUNSEL] may be heard on orders that:\n\na) A representative order be granted to the applicants to sue on behalf of [class description, e.g. the lawful occupants of the named land] having the same interest in the intended suit;\n\nb) Costs of this application be provided for.'),
 ('Grounds', 'TAKE NOTICE that the grounds of this application, supported by the affidavit of [AUTHORISED DEPONENT], are briefly:\n\n1. The applicants are [applicant description] with capacity to sue and are authorised by [authority source].\n\n2. The respondents have [impugned conduct, e.g. surveying or claiming the land] concerning [subject matter].\n\n3. The persons affected are [number] and they have the same claim or action against the respondents, seeking the same relief.\n\n4. A representative action would be more expeditious and convenient than separate suits by each affected person.\n\n5. The applicants are in lawful possession or are entitled to the subject matter and the respondents have acted without colour of right.'),
 ('Evidence and hearing', 'The application is supported by the affidavit of [AUTHORISED DEPONENT], which shall be read and relied upon at the hearing.\n\nThe applicants rely on [authority letter, search, minutes, radio notice or publication, meeting record].\n\nThe application shall be served on [service] or as the court directs, at [hearing details].')]
