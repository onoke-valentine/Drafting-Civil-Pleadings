"""Notice of withdrawal of a civil or taxation application."""

CAPTION_TEMPLATE = '''THE REPUBLIC OF UGANDA
IN {{court}}
{{application number}}
{{originating proceedings}}

{{applicant}} .................................. APPLICANT
VERSUS
{{respondent}} .................................. RESPONDENT

'''
SECTIONS = [
 ('Caption', CAPTION_TEMPLATE + 'NOTICE OF WITHDRAWAL\n({{rule basis}})', 'Verify the court, the application number, the originating proceedings from which the application arises and the parties as they appear on the application and the court record.'),
 ('Withdrawal', 'TAKE NOTICE that the Applicant{{multiple applicants}} hereby withdraw{{verb agreement}} the said application against the {{all or some respondents}} and do not intend to further prosecute the same.', 'Name every respondent against whom the withdrawal operates; confirm with each client that the withdrawal instruction is documented; if only some respondents are affected, list them expressly; if a hearing is pending, notify the registry or ECCMIS forthwith.'),
 ('Costs and settlement', '{{costs basis}}', 'State the costs position expressly (for example that each party bears its own costs, or the costs agreed under a settlement, mediation or consent); if the withdrawal is pursuant to a settlement, identify the settlement instrument (settlement agreement, mediation cause or consent order) without disclosing privileged material beyond what the court needs; confirm the other side has been given notice of the withdrawal.'),
 ('Date and signature', 'DATED at {{place}} this {{day}} day of {{month}}, {{year}}.\n\n____________________________\n{{advocates}}\nCOUNSEL FOR THE {{capacity}}', 'Sign in the correct capacity; confirm the advocate is on the record for the applicant; serve a copy on the other side and lodge a copy with the registry/ECCMIS before the next hearing, or the matter may be disposed of in error.')]

CAPTION = '''THE REPUBLIC OF UGANDA
IN THE {{court}}
{{application number}}
{{originating proceedings}}

{{applicant}} .................................. APPLICANT
VERSUS
{{respondent}} .................................. RESPONDENT

'''
EXAMPLE = [
 ('Caption', CAPTION + 'NOTICE OF WITHDRAWAL\n(Rule 94 of the Court of Appeal Rules)'),
 ('Withdrawal', 'TAKE NOTICE that the Applicants hereby wholly withdraw the application against the Respondents and do not intend to further prosecute the application.'),
 ('Costs and settlement', 'THAT pursuant to the settlement reached by the parties, the 1st and 3rd Respondents consent that each party bear its own costs of the application.'),
 ('Date and signature', '''DATED at Kampala this [day] day of [month], 20[year].

____________________________
[FIRM] ADVOCATES
COUNSEL FOR THE APPLICANTS

LODGED in the Registry of this Honourable Court this [day] day of [month], 20[year].

____________________________
REGISTRAR

DRAWN & FILED BY:
[FIRM] ADVOCATES, [address withheld]''')]
