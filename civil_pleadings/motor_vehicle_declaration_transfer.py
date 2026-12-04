"""Notice of motion to declare beneficial ownership of a motor vehicle and compel transfer."""

CAPTION_TEMPLATE = '''THE REPUBLIC OF UGANDA
IN THE {{court}} AT {{station}}
MISCELLANEOUS CAUSE NO. {{cause number}} OF {{year}}

{{applicant}} .................................. APPLICANT
VERSUS
{{respondents}} .................................. RESPONDENTS

'''
SECTIONS = [
 ('Caption', CAPTION_TEMPLATE + 'NOTICE OF MOTION\n(Brought under section 98 Civil Procedure Act and Order 52 rules 1, 2 and 3 Civil Procedure Rules)', 'Verify the cause number, parties, the vehicle and the exact statutory provisions before issuing; service or an application to proceed ex parte must match the court’s directions.'),
 ('Application and orders sought', 'TAKE NOTICE that this honourable court shall be moved on the {{hearing day}} day of {{hearing month}}, {{hearing year}} at {{hearing time}} or as soon afterwards as {{applicant counsel}} can be heard on the application for orders that:\n\n1. This application be heard and determined notwithstanding the inability to trace {{untraceable respondent}}.\n\n2. A declaration be made that the applicant is the lawful and beneficial owner of motor vehicle {{vehicle description and registration}}, currently registered in the names of {{registered owner}}.\n\n3. An order be made directing {{registration authority}} to transfer and register the vehicle into the names of the applicant upon presentation of this order together with {{registration documents}}.\n\n4. Costs of this application be provided for.', 'Describe the vehicle exactly as in the logbook; quote the registration authority and documents accurately; do not ask for a transfer beyond the court’s actual power to direct.'),
 ('Grounds', 'TAKE NOTICE that the grounds of this application are contained in the affidavit of {{deponent}}, but briefly are:\n\n1. The applicant lawfully acquired {{vehicle description}} from {{first seller}} on {{acquisition date}} for valuable consideration of UGX {{consideration}}/=, under {{sale instrument}}.\n\n2. The vehicle is registered in the names of {{registered owner}} while the applicant purchased it through {{chain of transactions}}.\n\n3. The applicant has exercised continuous possession, use and control since acquisition.\n\n4. Despite diligent efforts, {{untraceable respondent}} cannot be located or served.\n\n5. A public notice was published in {{publication}} on {{publication date}} calling for objections, and no objection has been received.\n\n6. It is just, equitable and in the interests of justice that the ownership be formalised to end continuing prejudice to the applicant.', 'Attach the sale agreement chain, logbook, search, advertisement and identity evidence; state the search efforts actually undertaken; do not invent publication or non-objection.'),
 ('Evidence and hearing', 'The application is supported by the affidavit of {{deponent}} which shall be read and relied upon at the hearing.\n\nThe applicant relies on {{annexures}}.\n\nThe application shall be served on {{service or ex parte basis}} at {{hearing details}}.', 'Mark annexures consistently; attach the advertisement proof and identification documents; confirm the ex parte basis only after showing failed service.')]
CAPTION = '''THE REPUBLIC OF UGANDA
IN THE CHIEF MAGISTRATE’S COURT OF [STATION] AT [PLACE]
MISCELLANEOUS CAUSE NO. [NUMBER] OF 20[YEAR]

AAAA .................................. APPLICANT
VERSUS
1. BBBB
2. CCCC
3. DDDD .................................. RESPONDENTS

'''
EXAMPLE = [
 ('Caption', CAPTION + 'NOTICE OF MOTION\n(Brought under section 98 Civil Procedure Act and Order 52 rules 1, 2 and 3 Civil Procedure Rules)'),
 ('Application and orders sought', 'TAKE NOTICE that this honourable court shall be moved on the [day] day of [month], 20[year] at [time] or as soon afterwards as [COUNSEL] can be heard on the application for orders that:\n\n1. This application be heard and determined notwithstanding the inability to trace DDDD.\n\n2. A declaration be made that the applicant is the lawful and beneficial owner of motor vehicle [make, colour, model, registration], currently registered in the names of DDDD.\n\n3. An order be made directing the Chief Licensing Officer, Ministry of Works and Transport, to transfer and register the vehicle into the names of the applicant upon presentation of this order together with the logbook, sale agreements, identification documents and advertisement proof.\n\n4. Costs of this application be provided for.'),
 ('Grounds', 'TAKE NOTICE that the grounds of this application are contained in the affidavit of [DEPONENT], but briefly are:\n\n1. The applicant lawfully acquired the vehicle from BBBB on [date] for valuable consideration of UGX [amount]/=, under a sale agreement.\n\n2. The vehicle is registered in the names of DDDD while the applicant purchased it through [chain of transactions].\n\n3. The applicant has exercised continuous possession, use and control since acquisition.\n\n4. Despite diligent efforts, DDDD cannot be located or served.\n\n5. A public notice was published in [newspaper] on [date] calling for objections, and no objection has been received.\n\n6. It is just, equitable and in the interests of justice that the ownership be formalised to end continuing prejudice to the applicant.'),
 ('Evidence and hearing', 'The application is supported by the affidavit of [DEPONENT] which shall be read and relied upon at the hearing.\n\nThe applicant relies on [sale agreement chain, logbook, search, advertisement proof, identification documents].\n\nThe application shall be served on [service or ex parte basis] at [hearing details].')]
