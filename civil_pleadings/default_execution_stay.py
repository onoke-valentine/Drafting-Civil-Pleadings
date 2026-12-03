"""Notice of motion and affirmation for stay pending a set-aside application."""

CAPTION_TEMPLATE = '''THE REPUBLIC OF UGANDA
IN {{court}}
MISCELLANEOUS APPLICATION NO. {{application number}}
(Arising from {{execution proceedings}})
(Arising from {{underlying suit}})

{{applicant}} ............................ APPLICANT
VERSUS
{{respondent}} ........................... RESPONDENT

'''
SECTIONS = [
 ('Motion caption', CAPTION_TEMPLATE + 'NOTICE OF MOTION\n(Under {{procedural basis}})', 'Verify the proper court, jurisdiction, statutory basis and case numbers.'),
 ('Hearing and relief', 'TAKE NOTICE that this Honourable Court shall be moved on {{hearing date and time}} or soon thereafter as counsel for the Applicant can be heard on an application for orders that:\n\n1. {{stay and duration}}.\n2. {{costs}}.', 'Identify the judgment, execution orders and pending set-aside application; specify duration and scope.'),
 ('Grounds', 'TAKE FURTHER NOTICE that the application is supported by {{supporting affidavit}}, which shall be read and relied upon at the hearing, and briefly the grounds are:\n\n1. {{pending set-aside application}}.\n2. {{grounds and merits}}.\n3. {{execution and risk}}.\n4. {{interests of justice}}.', 'State supported grounds, delay and the connection between the stay and set-aside applications.'),
 ('Date and issue', 'DATED at {{place and date}}.\n\n____________________________\nCOUNSEL FOR THE APPLICANT\n\nGIVEN under my hand and seal this {{issue date}}.\n\n____________________________\n{{court officer}}\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Verify issue, notice and service requirements.'),
 ('Affidavit caption', CAPTION_TEMPLATE + 'AFFIDAVIT IN SUPPORT OF NOTICE OF MOTION', 'Match the motion and related proceedings.'),
 ('Affidavit', 'I, {{deponent}} of {{address}}, do solemnly affirm / swear and state:\n\n1. THAT {{capacity}}.\n\n2. THAT {{underlying claim and judgment}}.\n\n3. THAT {{service and taxation}}.\n\n4. THAT {{execution notice and hearing}}.\n\n5. THAT {{bailiff and threatened execution}}.\n\n6. THAT {{payment and disputed balance}}. {{payment annexure}}.\n\n7. THAT {{pending set-aside application and timing}}. {{application annexure}}.\n\n8. THAT {{harm and relief sought}}.\n\n9. THAT {{truth and sources}}.', 'Verify chronology and court records, distinguish personal knowledge from information, and attach only genuine documents with accurate marks.'),
 ('Jurat', 'AFFIRMED / SWORN by {{deponent}} at {{jurat place and date}}.\n\n____________________________\nDEPONENT\n\nBEFORE ME:\n____________________________\nCOMMISSIONER FOR OATHS\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Complete only upon an actual affirmation or oath before an authorised officer.')]

CAPTION = '''THE REPUBLIC OF UGANDA
IN THE CHIEF MAGISTRATE'S COURT OF [COURT STATION]
MISCELLANEOUS APPLICATION NO. [NUMBER] OF 2022
(Arising from Execution Miscellaneous Application No. [NUMBER] of 2019)
(Arising from Civil Suit No. [NUMBER] of 2017)

XXXX ..................................... APPLICANT
VERSUS
YYYY ..................................... RESPONDENT

'''
EXAMPLE = [
 ('Motion caption', CAPTION + 'NOTICE OF MOTION\n(Under section 98 of the Civil Procedure Act, Order 22 rule 23 of the Civil Procedure Rules and [other provisions to be verified])'),
 ('Hearing and relief', '''TAKE NOTICE that this Honourable Court shall be moved on the [day] of [month], 2022 at [time] in the fore/afternoon or soon thereafter as counsel for the Applicant can be heard on an application for orders that:

1. Execution of the orders in Civil Suit No. [number] of 2017 be stayed pending hearing and determination of the application to set aside the ex parte judgment, Miscellaneous Application No. [number] of 2022.
2. Costs of this application be provided for.'''),
 ('Grounds', '''TAKE FURTHER NOTICE that this application is supported by the affidavit of XXXX, which shall be read and relied upon at the hearing, and briefly the grounds are:

1. An application to set aside the ex parte judgment and decree in the civil suit is pending.
2. The application to set aside has a high likelihood of success.
3. If execution is not stayed, the application to set aside the ex parte judgment will be rendered nugatory.
4. It is in the interest of justice that execution be stayed pending hearing and determination of the application to set aside.'''),
 ('Date and issue', '''DATED at [place] this [day] of [month], 2022.

____________________________
COUNSEL FOR THE APPLICANT

GIVEN under my hand and the seal of this Court this [day] of [month], 2022.

____________________________
[COURT OFFICER]

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]'''),
 ('Affidavit caption', CAPTION + 'AFFIDAVIT IN SUPPORT OF NOTICE OF MOTION'),
 ('Affidavit', '''I, XXXX, of c/o MMMM Advocates, [address withheld], do hereby affirm and state as follows:

1. THAT I am a co-defendant in Civil Suit No. [number] of 2017 and affirm this affidavit in that capacity.

2. THAT the Respondent filed the civil suit against me for recovery of money. Judgment in the suit was entered in my absence in [date to be verified] and included an award of costs to the Respondent.

3. THAT we were not served with a taxation hearing notice or bill of costs. The Respondent's bill was taxed in our absence and we were served with a notice to show cause why execution should not issue on [date to be verified].

4. THAT when we attended Court on [date to be verified], we informed it that we had not been served with court summons and were consequently unable to file a defence, leading to an ex parte judgment. Court ruled in favour of the Respondent and ordered execution to issue.

5. THAT on 28 February 2022 court bailiffs threatened to arrest and commit me to civil prison, but later left us free and gave an extension to 15 March 2022 to pay the judgment creditor.

6. THAT the court bailiff has threatened to advertise my residential house for auction on 15 March 2022 to recover the sum demanded.

7. THAT it is the other party, ZZZZ, who owes the Respondent the sum demanded and not me, because I already met my part of the bargain amounting to UGX 3,000,000. The Respondent acknowledged receipt of that amount as my outstanding sum and I do not owe the Respondent any money.

8. THAT I have filed an application to set aside the ex parte judgment on grounds of non-service of court summons and for stay of execution of the judgment and orders. The application would be rendered nugatory if execution proceeds.

9. THAT it is in the interests of justice that execution of the orders in the civil suit be stayed pending hearing and determination of the application to set aside the ex parte judgment.

10. THAT all I have stated herein is true to the best of my knowledge and belief, and I affirm this affidavit in support of the application for stay of execution.'''),
 ('Jurat', '''AFFIRMED by XXXX at [place]
this [day] of [month], 2022.

____________________________
AFFIRMANT

BEFORE ME:
____________________________
COMMISSIONER FOR OATHS

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]''')]
