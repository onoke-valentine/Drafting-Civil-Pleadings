"""Court-issued warrant of arrest in execution (Order 22 rule 35 CPR) - template only."""

CAPTION_TEMPLATE = '''THE REPUBLIC OF UGANDA
IN THE {{court}} AT {{station}}
EXECUTION APPLICATION NO. {{application number}} OF {{year}}
(ARISING FROM {{decree reference}})

{{applicant}} .................................. APPLICANT/JUDGMENT CREDITOR
VERSUS
{{respondent}} .................................. RESPONDENT/JUDGMENT DEBTOR

'''
SECTIONS = [
 ('Caption', CAPTION_TEMPLATE + 'WARRANT OF ARREST IN EXECUTION\n(Order 22 rule 35 of the Civil Procedure Rules)', 'Verify the issuing court and station, the execution application number, the decree reference and the parties exactly as they appear in the decree.'),
 ('Direction to the court bailiff', 'TO:\n{{bailiff name}}\nT/A {{bailiff firm}}\nBailiff of the Court\n\nWhereas judgment was entered against {{respondent}} and it was ordered that {{applicant}} recover the decretal sum of UGX {{decretal sum}} and taxed costs of UGX {{taxed costs}}, and whereas the said sum has not been paid; this is to command you to arrest the said {{respondent}} unless he or she shall pay UGX {{decretal sum}}, taxed costs of UGX {{taxed costs}} and the costs of executing this process, and to bring the {{respondent}} before the court with all convenient speed.', 'Check the decree amount, taxed costs and the identity of the judgment debtor against the entered decree before any warrant is signed; a bailiff executes only the process actually issued and sealed by the court.'),
 ('Return and police assistance', 'You are further commanded to return this warrant on or before the {{return day}} day of {{return month}}, {{return year}}, with an endorsement certifying the day on which and the manner in which it has been executed, or the reason why it has not been executed.\n\nThis also serves to direct officers of the Uganda Police Force to ensure that the execution of this order is done in an orderly and peaceful manner.', 'The return endorsement must reflect what actually happened; police assistance is to keep order, not to substitute for lawful arrest procedure; verify the return date and the assistance request with the Registry.'),
 ('Authentication', 'Given under my hand and seal of the Court this {{day}} day of {{month}}, {{year}}.\n\n____________________________\n{{presiding officer}}', 'This is a court-issued document. Do not sign, seal or purport to issue it. The hand, seal and date are supplied by the court only after the lawful basis for arrest is shown and any required show-cause process is satisfied.')]
CAPTION = '''THE REPUBLIC OF UGANDA
IN THE GRADE I MAGISTRATES COURT OF [STATION] AT [PLACE]
EXECUTION APPLICATION NO. [NUMBER] OF 20[YEAR]
(ARISING FROM CIVIL SUIT NO. [NUMBER] OF 20[YEAR])

AAAA .................................. APPLICANT/JUDGMENT CREDITOR
VERSUS
BBBB .................................. RESPONDENT/JUDGMENT DEBTOR

'''
EXAMPLE = [
 ('Caption', CAPTION + 'WARRANT OF ARREST IN EXECUTION\n(Order 22 rule 35 of the Civil Procedure Rules)'),
 ('Direction to the court bailiff', 'TO:\n[BAILIFF NAME]\nT/A [BAILIFF FIRM]\nBailiff of the Court\n\nWhereas judgment was entered against BBBB and it was ordered that AAAA recover the decretal sum of UGX [decretal sum]/= and taxed costs of UGX [taxed costs]/=, and whereas the said sum has not been paid; this is to command you to arrest the said BBBB unless he or she shall pay UGX [decretal sum]/=, taxed costs of UGX [taxed costs]/= and the costs of executing this process, and to bring the BBBB before the court with all convenient speed.'),
 ('Return and police assistance', 'You are further commanded to return this warrant on or before the [day] day of [month], 20[year], with an endorsement certifying the day on which and the manner in which it has been executed, or the reason why it has not been executed.\n\nThis also serves to direct officers of the Uganda Police Force to ensure that the execution of this order is done in an orderly and peaceful manner.'),
 ('Authentication', 'Given under my hand and seal of the Court this [day] day of [month], 20[year].\n\n____________________________\nMAGISTRATE')]
