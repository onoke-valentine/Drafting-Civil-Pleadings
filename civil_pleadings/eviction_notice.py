"""Court-issued notice of eviction (Constitution (Land Evictions) (Practice) Directions, 2021) - template only."""

CAPTION_TEMPLATE = '''THE REPUBLIC OF UGANDA
IN THE {{court}} AT {{station}}
EXECUTION (MISCELLANEOUS) APPLICATION NO. {{application number}} OF {{year}}
(ARISING FROM {{suit reference}})

{{applicants}} .................................. APPLICANTS
VERSUS
{{respondents}} .................................. RESPONDENTS

'''
SECTIONS = [
 ('Caption', CAPTION_TEMPLATE + 'NOTICE OF EVICTION\n(Under the Constitution (Land Evictions) (Practice) Directions, 2021)', 'Verify the execution reference, the underlying suit, the court and station and the parties exactly as they appear in the order; this notice issues only pursuant to an eviction order actually made by the court.'),
 ('To the persons identified', 'TO:\n{{affected persons}}', 'List only the persons identified in the court’s eviction order and only the portions of land they are found to occupy; the notice does not extend to anyone else.'),
 ('Take notice', 'TAKE NOTICE that, pursuant to an eviction order issued by {{court}} at {{station}} in {{suit reference}}, you are required to vacate the portion of land identified below, subject to the terms of the court’s order.\n\nLAND: {{land description}}', 'Set out the land description exactly as in the order and the registered title; do not enlarge the area or override any reservation in the order.'),
 ('Vacate and remove property', 'You are required to vacate the identified portion of land, and to remove your household, movable property and other belongings, on or before the {{vacate date}}, being the date specified in the court’s eviction order. You must comply with the period and terms set out in that order.', 'Use only the date and terms in the court’s order; if the order is silent or unclear, the notice must be settled by the registry rather than by counsel.'),
 ('If you do not comply', 'If you fail to comply with the eviction order within the time allowed, the Applicants may apply for a warrant of eviction, and execution may be carried out by a duly licensed court bailiff in accordance with the law and the court’s directions.', 'Execution requires a warrant of eviction; do not represent that removal will happen without one or without the bailiff’s lawful process.'),
 ('Your rights', 'You are advised to remove your belongings peacefully and to seek independent legal advice if you require assistance in understanding this notice or the court order. This notice does not authorise eviction of any person or occupation not covered by the court’s order.', 'Keep this protective framing verbatim in substance; the Directions protect persons outside the order and prescribe notice before any eviction.'),
 ('Authentication', 'DATED at {{place}} this {{day}} day of {{month}}, {{year}}.\n\n____________________________\n{{issuing officer}}\n{{court title}}', 'This is a court-issued document. Do not sign, date or purport to issue it; the date, hand and title are supplied by the court only when the notice is actually prepared and sealed under its authority.')]
CAPTION = '''THE REPUBLIC OF UGANDA
IN THE HIGH COURT OF UGANDA AT [STATION]
EXECUTION (MISCELLANEOUS) APPLICATION NO. [NUMBER] OF 20[YEAR]
(ARISING FROM CIVIL SUIT NO. [NUMBER] OF 20[YEAR])

1. AAAA
2. BBBB .................................. APPLICANTS
VERSUS
CCCC & OTHERS .................................. RESPONDENTS

'''
EXAMPLE = [
 ('Caption', CAPTION + 'NOTICE OF EVICTION\n(Under the Constitution (Land Evictions) (Practice) Directions, 2021)'),
 ('To the persons identified', 'TO:\nCCCC and the other persons specifically identified in schedule [A] to the court’s eviction order'),
 ('Take notice', 'TAKE NOTICE that, pursuant to an eviction order issued by THE HIGH COURT OF UGANDA AT [STATION] in CIVIL SUIT NO. [NUMBER] OF 20[YEAR], you are required to vacate the portion of land identified below, subject to the terms of the court’s order.\n\nLAND: [land description]'),
 ('Vacate and remove property', 'You are required to vacate the identified portion of land, and to remove your household, movable property and other belongings, on or before [vacate date], being the date specified in the court’s eviction order. You must comply with the period and terms set out in that order.'),
 ('If you do not comply', 'If you fail to comply with the eviction order within the time allowed, the Applicants may apply for a warrant of eviction, and execution may be carried out by a duly licensed court bailiff in accordance with the law and the court’s directions.'),
 ('Your rights', 'You are advised to remove your belongings peacefully and to seek independent legal advice if you require assistance in understanding this notice or the court order. This notice does not authorise eviction of any person or occupation not covered by the court’s order.'),
 ('Authentication', 'DATED at [PLACE] this [day] day of [month], 20[year].\n\n____________________________\nREGISTRAR\nHIGH COURT OF UGANDA AT [STATION]')]
