"""Notice of motion and supporting affidavit for substituted service of a notice to show cause."""

CAPTION_TEMPLATE = '''THE REPUBLIC OF UGANDA
IN {{court}}
MISCELLANEOUS APPLICATION NO. {{application number}}
(Arising from {{execution proceedings}})
(Arising out of {{underlying suit}})

{{applicant}} ............................ APPLICANT
VERSUS
{{respondent}} ........................... RESPONDENTS

'''
SECTIONS = [
 ('Motion caption', CAPTION_TEMPLATE + 'NOTICE OF MOTION\n(Under {{procedural basis}})', 'Verify the proper court, related case numbers and procedural basis.'),
 ('Application and orders', 'TAKE NOTICE that this Honourable Court shall be moved on {{hearing date and time}} or soon thereafter as counsel for the Applicant can be heard on an application for orders that:\n\n1. {{fresh notice}}.\n2. {{substituted service}}.\n3. {{costs}}.', 'Identify the lapsed or unserved notice and the precise substituted means sought.'),
 ('Grounds', 'TAKE FURTHER NOTICE that the application is supported by {{supporting affidavit}}, which shall be read and relied upon at the hearing, and briefly the grounds are:\n\n1. {{service attempts}}.\n2. {{former advocates and prior order}}.\n3. {{respondents untraceable}}.\n4. {{lapsed notice and ex parte hearing}}.\n5. {{due diligence and justice}}.', 'State only supported grounds and connect them to the orders sought.'),
 ('Date and issue', 'DATED at {{place and date}}.\n\n____________________________\nCOUNSEL FOR THE APPLICANT\n\nGIVEN under my hand and the seal of this Court this {{issue date}}.\n\n____________________________\n{{court officer}}\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Verify issue, notice and service requirements.'),
 ('Affidavit caption', CAPTION_TEMPLATE + 'AFFIDAVIT IN SUPPORT OF NOTICE OF MOTION', 'Match the motion and related proceedings.'),
 ('Affidavit', 'I, {{deponent}} of {{address}}, do solemnly swear / affirm and state:\n\n1. THAT {{capacity}}.\n\n2. THAT {{proceedings and notice}}.\n\n3. THAT {{former advocates and prior order}}.\n\n4. THAT {{attempts to serve}}.\n\n5. THAT {{respondents movements and contact}}.\n\n6. THAT {{notice lapsed}}.\n\n7. THAT {{due diligence}}.\n\n8. THAT {{earlier ex parte hearing}}.\n\n9. THAT {{relief}}.\n\n10. THAT {{truth and sources}}.', 'Verify chronology and records, distinguish personal knowledge from information, and attach genuine documents with accurate marks.'),
 ('Jurat', 'SWORN / AFFIRMED by {{deponent}} at {{jurat place and date}}.\n\n____________________________\nDEPONENT\n\nBEFORE ME:\n____________________________\nCOMMISSIONER FOR OATHS\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Complete only upon an actual oath or affirmation before an authorised officer.')]

CAPTION = '''THE REPUBLIC OF UGANDA
IN THE CHIEF MAGISTRATE'S COURT OF [COURT STATION]
MISCELLANEOUS APPLICATION NO. [NUMBER] OF 2022
(Arising from Miscellaneous Application No. [NUMBER] of 2022)
(Arising out of Civil Suit No. [NUMBER] of 2021)

XXXX ..................................... APPLICANT
VERSUS
1. YYYY
2. ZZZZ ..................................... RESPONDENTS

'''
EXAMPLE = [
 ('Motion caption', CAPTION + 'NOTICE OF MOTION\n(Under Order 5 rules 18 and 32 of the Civil Procedure Rules and [other provision to be verified])'),
 ('Application and orders', '''TAKE NOTICE that this Honourable Court shall be moved on the [day] of [month], 2022 at [time] in the fore/afternoon or soon thereafter as counsel for the Applicant can be heard on an application for orders that:

1. Fresh Notices to Show Cause why execution should not issue be issued to the Respondents.
2. Leave be granted to the Applicant to serve the Notice to Show Cause why execution should not issue by substituted means, by placing it on the court notice board and or by advertising it in the New Vision or the Daily Monitor, or in any other manner prescribed by this Honourable Court.
3. Costs of this application be provided for.'''),
 ('Grounds', '''TAKE FURTHER NOTICE that this application is supported by the affidavit of AAAA, a process server with MMMM Advocates and Solicitors, which shall be read and relied upon at the hearing, and briefly the grounds are:

1. Court process servers have made several attempts to serve the Respondents, but those attempts have been futile.
2. The Respondents' former advocates withdrew from handling the case. A previous application, Miscellaneous Application No. 420 of 2019, was filed and determined by court, and subsequent notices were served by substituted means.
3. The Respondents shifted from their usual place of residence to an unknown place. Their telephone numbers are never on and their whereabouts are unknown.
4. The earlier Notice to Show Cause lapsed or expired before service, and the hearing of the case had proceeded ex parte and through service by substituted means.
5. The process server exercised due diligence in establishing where the Respondents would be, and it is in the interests of justice that the Notice to Show Cause be served by substituted means.'''),
 ('Date and issue', '''DATED at [place] this [day] of [month], 2022.

____________________________
COUNSEL FOR THE APPLICANT

GIVEN under my hand and the seal of this Court this [day] of [month], 2022.

____________________________
[COURT OFFICER]

DRAWN AND FILED BY:
MMMM Advocates and Solicitors, [address withheld]'''),
 ('Affidavit caption', CAPTION + 'AFFIDAVIT IN SUPPORT OF NOTICE OF MOTION'),
 ('Affidavit', '''I, AAAA, of c/o MMMM Advocates and Solicitors, [address withheld], do hereby swear and state as follows:

1. THAT I am a process server with MMMM Advocates and Solicitors, the advocates for the Applicant in this matter, and I swear this affidavit in that capacity.

2. THAT the Applicant obtained judgment against the Respondents in Civil Suit No. [number] of 2021. A Notice to Show Cause why execution should not issue was issued, but it lapsed or expired before service on the Respondents. A copy of the Notice to Show Cause is Attached Hereto and Marked Annexure A.

3. THAT the Respondents' former advocates, [name withheld], withdrew from handling the case. Miscellaneous Application No. 420 of 2019 was filed and determined by court, and subsequent notices were served by substituted means. A copy of the order in that application is Attached Hereto and Marked Annexure B.

4. THAT I have attempted to effect service of court process on the Respondents on [number] occasions, on [dates to be verified], but each attempt was futile because the Respondents were not found at their known addresses.

5. THAT the Respondents shifted from their usual place of residence to an unknown place. Their telephone numbers are never on and their whereabouts are unknown.

6. THAT on each occasion I attempted to effect service, I exercised due diligence by establishing where the Respondents would be, but they could not be traced.

7. THAT the earlier Notice to Show Cause lapsed or expired before service, and the hearing of the case had proceeded ex parte and through service by substituted means.

8. THAT the Respondents cannot be served in the ordinary way and can only be served by substituted means.

9. THAT it is in the interests of justice that fresh Notices to Show Cause be issued and that leave be granted to serve them by substituted means.

10. THAT all I have stated herein is true to the best of my knowledge and belief, and I swear this affidavit in support of the application.'''),
 ('Jurat', '''SWORN by AAAA at [place]
this [day] of [month], 2022.

____________________________
DEPONENT

BEFORE ME:
____________________________
COMMISSIONER FOR OATHS

DRAWN AND FILED BY:
MMMM Advocates and Solicitors, [address withheld]''')]
