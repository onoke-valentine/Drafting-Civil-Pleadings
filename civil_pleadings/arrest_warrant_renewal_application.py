"""Application to renew an expired unexecuted warrant of arrest in execution."""

CAPTION_TEMPLATE = '''THE REPUBLIC OF UGANDA
IN THE {{court}} AT {{station}}
EXECUTION APPLICATION NO. {{application number}} OF {{year}}
(ARISING FROM {{underlying reference}})

{{applicant}} .................................. APPLICANT
VERSUS
{{respondent}} .................................. RESPONDENT

'''
SECTIONS = [
 ('Caption', CAPTION_TEMPLATE + 'APPLICATION FOR RENEWAL OF WARRANT OF ARREST IN EXECUTION', 'Verify the execution application, the underlying suit or taxation reference, the court station and the parties exactly as they appear in the decree.'),
 ('Application', 'TO THE {{registrar}}\n\nYOUR WORSHIP, the warrant of arrest issued against {{judgment debtors}} and, where applicable, the consent guarantors {{consent guarantors}}, expired before it was executed because the judgment debtors and consent guarantors were in hiding and their whereabouts could not be traced.\n\nThe applicant, through {{bailiff identity}}, now prays that this court renew the warrant of arrest so that the decretal sum of UGX {{amount unpaid}}/= can be recovered, the whereabouts having now been traced to {{trace location or particulars withheld}}.', 'Identify precisely which warrants have expired; show the tracing evidence and the consent position; do not present an unverified trace report as proof of the judgment debtor’s present location.'),
 ('Annexures', 'Attached hereto are:\n\nA. A copy of the expired warrant or warrants for endorsement or re-issue.\n\nB. A trace report or particulars supporting the statement that the judgment debtors and consent guarantors can now be located.\n\nC. The decree, taxation or execution record showing the unpaid balance of UGX {{amount unpaid}}/=.', 'Annex genuine copies only; mark each annexure consistently; confirm the attachment order before filing.'),
 ('Request and signature', 'BAILIFF OF THE COURT\n\n{{bailiff name}}\nLicence No. {{licence number}}\nContact: {{contact details}}\n\nDated at {{place}} this {{day}} day of {{month}}, {{year}}.', 'Only the licensed bailiff signs the request; verify licence currency, the warrant terms, the decree balance and any consent-guarantor position before asking the Registrar to renew.')]
CAPTION = '''THE REPUBLIC OF UGANDA
IN THE HIGH COURT OF UGANDA AT [STATION]
EXECUTION APPLICATION NO. [NUMBER] OF 20[YEAR]
(ARISING FROM CIVIL SUIT NO. [NUMBER] OF 20[YEAR])

AAAA .................................. APPLICANT
VERSUS
1. BBBB
2. CCCC .................................. RESPONDENTS

'''
EXAMPLE = [
 ('Caption', CAPTION + 'APPLICATION FOR RENEWAL OF WARRANT OF ARREST IN EXECUTION'),
 ('Application', 'TO THE DEPUTY REGISTRAR\n\nYOUR WORSHIP, the warrant of arrest issued against BBBB and CCCC and, where applicable, the consent guarantors [CONSENT GUARANTORS], expired before it was executed because the judgment debtors and consent guarantors were in hiding and their whereabouts could not be traced.\n\nThe applicant, through [BAILIFF NAME], now prays that this court renew the warrant of arrest so that the decretal sum of UGX [amount unpaid]/= can be recovered, the whereabouts having now been traced to [particulars withheld].'),
 ('Annexures', 'Attached hereto are:\n\nA. A copy of the expired warrant or warrants for endorsement or re-issue.\n\nB. A trace report or particulars supporting the statement that the judgment debtors and consent guarantors can now be located.\n\nC. The decree, taxation or execution record showing the unpaid balance of UGX [amount unpaid]/=.'),
 ('Request and signature', 'BAILIFF OF THE COURT\n\n[BAILIFF NAME]\nLicence No. [licence number]\nContact: [contact details]\n\nDated at [PLACE] this [day] day of [month], 20[year].')]
