"""Notice of demand under the Small Claims Procedure (pre-claim demand)."""

CAPTION_TEMPLATE = '''THE REPUBLIC OF UGANDA
IN THE CHIEF MAGISTRATE'S COURT OF {{court station}} AT {{place}}

DEMAND NOTICE NO. {{number}} OF {{year}}

{{claimant}} ............................ CLAIMANT
VERSUS
{{defendant}} ............................ DEFENDANT

'''
SECTIONS = [
 ('Caption', CAPTION_TEMPLATE + 'NOTICE OF DEMAND', 'Verify the court station and the claimant and defendant names and descriptions; confirm the demand-notice numbering in use in the small claims registry; confirm the claim meets the small claims jurisdictional limit before issuing.'),
 ('Recipient and claim', 'TO: {{defendant}}\n\nI, {{claimant}}, a {{occupation}} residing in {{residence}}, claim {{amount in words}} ({{amount in figures}}) from you, arising from ({{nature of the debt}}).', 'Identify the claimant by full name, occupation and residence; state the exact sum claimed both in words and figures; describe the nature of the debt precisely (loan, goods supplied, services rendered and so on) so the defendant knows the basis of the claim.'),
 ('Requirement to pay', 'YOU ARE REQUIRED within fourteen (14) days from the service of this notice of demand to pay or settle the debt mentioned above. If you pay or settle the debt, I will give you a receipt acknowledging settlement of the debt owing.', 'Keep the fourteen (14) day demand period unless the rules in force prescribe another period; offer a receipt on settlement; do not threaten criminal action for a civil debt.'),
 ('Consequence of failure', 'IF YOU FAIL to comply with this notice of demand within the fourteen (14) days, I will file a claim against you under the Small Claims Procedure to obtain a decree for the amount claimed together with the expenses permitted by the Court.', 'State the consequence accurately: a civil claim under the Small Claims Procedure, a decree and the permitted expenses - nothing more; do not exaggerate or threaten improper consequences.'),
 ('Dated and signature', 'Dated this {{day}} day of {{month}} {{year}}.\n\n____________________________\n{{claimant}}\nCLAIMANT\n\n({{claimant telephone}})', 'The claimant signs personally; include a working telephone contact for service and settlement discussions; keep a copy of the served notice and the affidavit of service for the eventual claim.')]

CAPTION = '''THE REPUBLIC OF UGANDA
IN THE CHIEF MAGISTRATE'S COURT OF [STATION] AT [PLACE]

DEMAND NOTICE NO. [NUMBER] OF [YEAR]

AAAA ............................ CLAIMANT
VERSUS
BBBB ............................ DEFENDANT

'''
EXAMPLE = [
 ('Caption', CAPTION + 'NOTICE OF DEMAND'),
 ('Recipient and claim', 'TO: BBBB\n\nI, AAAA, a business person residing in [WARD], [CELL], claim [AMOUNT IN WORDS] shillings ([AMOUNT IN FIGURES]) from you, arising from (DEBT).'),
 ('Requirement to pay', 'YOU ARE REQUIRED within fourteen (14) days from the service of this notice of demand to pay or settle the debt mentioned above. If you pay or settle the debt, I will give you a receipt acknowledging settlement of the debt owing.'),
 ('Consequence of failure', 'IF YOU FAIL to comply with this notice of demand within the fourteen (14) days, I will file a claim against you under the Small Claims Procedure to obtain a decree for the amount claimed together with the expenses permitted by the Court.'),
 ('Dated and signature', '''Dated this [DAY] day of [MONTH] [YEAR].

____________________________
AAAA
CLAIMANT

([TELEPHONE])''')]
