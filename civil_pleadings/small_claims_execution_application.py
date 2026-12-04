"""Small Claims Procedure execution application: warrant of arrest (Order 22 rule 8 CPR)."""

CAPTION_TEMPLATE = '''THE CHIEF MAGISTRATE OF {{court}} AT {{station}}
EXECUTION APPLICATION NO. {{application number}} OF {{year}}
THE JUDICATURE (SMALL CLAIMS PROCEDURE) RULES, 2011
SMALL CLAIMS NO. {{small claims number}} OF {{year}}

{{claimant}} .................................. CLAIMANT/JUDGMENT CREDITOR
VERSUS
{{respondent}} .................................. RESPONDENT/JUDGMENT DEBTOR

'''
SECTIONS = [
 ('Caption', CAPTION_TEMPLATE + 'APPLICATION FOR EXECUTION OF DECREE\n(Order 22 rule 8 of the Civil Procedure Rules)', 'Verify the Chief Magistrate court and station, the small claims number and year, the parties exactly as styled in the decree, and the application number allocated by the registry.'),
 ('Application table', 'I, {{claimant}}, the decree-holder, hereby apply for execution of the order/decree herein below set forth:\n\nNAME OF THE SUIT | | Small Claims No. {{small claims number}}\nNAME OF THE PARTIES | | {{parties}}\nWHETHER ANY APPEAL PREFERRED FROM JUDGMENT | | {{appeal or NIL}}\nPAYMENT OF ADJUSTMENT MADE, IF ANY | | {{adjustment or NIL}}\nPREVIOUS APPLICATION, IF ANY, WITH DATE AND RESULT | | {{previous applications or NIL}}\nDECRETAL SUM | | {{decretal sum}}\nCOSTS | | {{costs or NIL}}\nCOURT FILING FEES | | {{filing fees}}\nTOTAL | | {{total}}\nAGAINST WHOM TO BE EXECUTED | | {{persons against whom}}', 'Complete every row from the small claims decree; state amounts in words and figures; if a row does not apply write NIL rather than leaving it blank; confirm the decree is final and no appeal is pending.'),
 ('Mode of execution', 'ASSISTANCE OF COURT IS REQUIRED.\n\nI pray that the total amount of {{amount in words}} (UGX {{total}}/=) together with interest on the principal sum up to date of payment and the costs of taking out this execution be realized by way of arrest and detention in civil prison.', 'Civil imprisonment in execution is available where the judgment debtor has or has had the means to pay and has refused or neglected to pay; verify the means position, the absence of an appeal or pending application, and that the Chief Magistrate has power to issue a warrant of arrest for this decree under Order 22 rule 8.'),
 ('Small claims decree extract', 'This matter coming up for final disposal before {{presiding officer}} in the presence of the claimant and the absence of the respondent, IT IS HEREBY ORDERED;\n\n1. That the respondent pay the principal sum of UGX {{principal}}/= ({{principal in words}}).\n\n2. Filing fees of {{filing fees}}/= ({{filing fees in words}}).\n\n3. All this totaling to UGX {{total}}/= ({{total in words}}) to be paid by the respondent.\n\nGiven under my hand and seal of the Court this {{day}} day of {{month}}, {{year}}.\n\n____________________________\n{{presiding officer}}\nSMALL CLAIMS DECREE', 'Attach a certified or stamped copy of the small claims decree; the application must correspond exactly with the decree (parties, principal, filing fees, total); the extract is court-issued - do not complete or alter it.'),
 ('Dated and signed', 'DATED at {{place}} this {{day}} day of {{month}}, {{year}}.\n\n____________________________\n{{claimant or counsel}}\n\nEXTRACT/EXTRACTED BY:\n{{filing details}}', 'Date on the day of filing; the claimant signs personally where permitted by the Small Claims Procedure or through counsel; the court then issues a notice to show cause which must be served and a return filed before any warrant of arrest issues.')]

CAPTION = '''THE CHIEF MAGISTRATE OF [COURT] AT [STATION]
EXECUTION APPLICATION NO. [NUMBER] OF 20[YEAR]
THE JUDICATURE (SMALL CLAIMS PROCEDURE) RULES, 2011
SMALL CLAIMS NO. [NUMBER] OF 20[YEAR]

AAAA .................................. CLAIMANT/JUDGMENT CREDITOR
VERSUS
BBBB .................................. RESPONDENT/JUDGMENT DEBTOR

'''
EXAMPLE = [
 ('Caption', CAPTION + 'APPLICATION FOR EXECUTION OF DECREE\n(Order 22 rule 8 of the Civil Procedure Rules)'),
 ('Application table', '''I, AAAA, the decree-holder, hereby apply for execution of the order/decree herein below set forth:

NAME OF THE SUIT | | Small Claims No. [NUMBER] of 20[YEAR]
NAME OF THE PARTIES | | AAAA\nVERSUS BBBB
WHETHER ANY APPEAL PREFERRED FROM JUDGMENT | | NIL
PAYMENT OF ADJUSTMENT MADE, IF ANY | | NIL
PREVIOUS APPLICATION, IF ANY, WITH DATE AND RESULT | | NIL
DECRETAL SUM | | [decretal sum in figures]/=
COSTS | | NIL
COURT FILING FEES | | [filing fees]/=
TOTAL | | UGX [TOTAL IN FIGURES]/=
AGAINST WHOM TO BE EXECUTED | | BBBB'''),
 ('Mode of execution', '''ASSISTANCE OF COURT IS REQUIRED.

I pray that the total amount of [total in words] (UGX [TOTAL IN FIGURES]/=) together with interest on the principal sum up to date of payment and the costs of taking out this execution be realized by way of arrest and detention in civil prison.'''),
 ('Small claims decree extract', '''This matter coming up for final disposal before H/W [PRESIDING OFFICER] in the presence of the claimant and the absence of the respondent, IT IS HEREBY ORDERED;

1. That the respondent pay the principal sum of UGX [principal]/= ([principal in words]).

2. Filing fees of [filing fees]/= ([filing fees in words]).

3. All this totaling to UGX [total]/= ([total in words]) to be paid by the respondent.

Given under my hand and seal of the Court this [day] day of [month], 20[year].

____________________________
MAGISTRATE
SMALL CLAIMS DECREE'''),
 ('Dated and signed', '''DATED at [PLACE] this [day] day of October, 20[year].

____________________________
CLAIMANT

EXTRACT/EXTRACTED BY:
CLAIMANT''')]
