"""Notice of motion and supporting affidavit citing a party for contempt of court for disobedience of a court order."""

CAPTION_TEMPLATE = '''THE REPUBLIC OF UGANDA
IN THE {{court}} AT {{station}}
MISCELLANEOUS APPLICATION NO. {{application number}}
(ARISING FROM {{prior application}})
(Arising from {{earlier application}})
(Arising from {{underlying suit}})

{{applicant}} .................................. APPLICANT
VERSUS
{{respondent}} .................................. RESPONDENT

'''
SECTIONS = [
 ('Motion caption', CAPTION_TEMPLATE + 'NOTICE OF MOTION\n(Under Section 33 of the Judicature Act, Section 98 of the Civil Procedure Act Cap 282, and Order 52 rules 1 and 2 of the Civil Procedure Rules, S.I. 71-1)', 'Verify the full chain of applications and the underlying suit; confirm the procedural basis cited against the current rules; confirm the court has jurisdiction to commit for contempt.'),
 ('Orders sought', 'TAKE NOTICE that this Honourable Court shall be moved on the {{hearing day}} day of {{month}}, {{year}} at {{time}} o\'clock in the forenoon or soon thereafter as Counsel for the Applicant may be heard, for orders that:\n\n1. A Declaration that the Respondent, jointly and/or severally, has disobeyed and is in contempt of the interim injunction of this Honourable Court dated {{order date}}, issued in {{prior application}}.\n\n2. An Order that the Respondent forthwith complies strictly with the said Order of interim injunction and ceases from {{prohibited acts}}.\n\n3. An Order directing the Respondent to appear personally before this Honourable Court to show cause why he should not be punished for contempt of court.\n\n4. That this Honourable Court be pleased to impose such lawful sanction as it considers appropriate, including committal to civil prison and/or a fine, in accordance with the law.\n\n5. The Respondent and his servants, assigns, agents or any other person acting under him be ordered to cease any continuing acts of disobedience and restore compliance with the interim order, to the extent lawfully and practically possible.\n\n6. Costs of this application be provided for.', 'Tailor the declaration, compliance, show-cause, sanction, restoration and costs orders to the order allegedly disobeyed; name the order precisely by date and application number; confine the restraining words to the actual terms of the order.'),
 ('Grounds', 'TAKE FURTHER NOTICE that this application is supported by the affidavit of {{deponent}}, the applicant herein which shall be read and relied upon at the hearing, but briefly the grounds are that:\n\na) This Honourable Court issued a lawful and subsisting interim order of injunction on {{order date}}, issued in {{prior application}}.\n\nb) The Respondent and his Counsel were duly served with the ruling containing the Order by ECCMIS notification / personal service on {{service date}} and therefore had actual knowledge of its terms.\n\nc) The interim order of injunction clearly restrained the Respondent, his agents, servants, workmen and persons acting under/through him from {{prohibited acts}}.\n\nd) Despite knowledge of the order and ability to comply, the Respondent deliberately continued {{prohibited acts}}.\n\ne) The disobedience is continuing and threatens the authority of this Court and the preservation of {{subject of the order}}.\n\nf) It is in the interests of justice that the Respondent be compelled to obey the order and answer for any established contempt.\n\nDATED at {{place}} this {{day}} day of {{month}}, {{year}}.\n\n____________________________\nCOUNSEL FOR THE APPLICANT\n\nDrawn & Filed by:\n{{filing details}}', 'Serve the motion and affidavit personally where practicable; ECCMIS service evidence should show notification to the respondent and counsel; particularise each act of disobedience with dates and witnesses.'),
 ('Affidavit caption', CAPTION_TEMPLATE + 'AFFIDAVIT IN SUPPORT', 'Match the motion and the chain of applications exactly.'),
 ('Affidavit in support', 'I, {{deponent}}, adult {{nationality}} of c/o {{firm}}, {{address}}, do hereby make oath and state as follows:\n\n1. THAT I am the Applicant in the above matter, competent to swear this affidavit and conversant with the facts herein, save where stated otherwise.\n\n2. THAT I instituted {{underlying suit}} and {{applications}} for interim and temporary injunction respectively, seeking protection of my interests in {{subject of the order}}.\n\n3. THAT on {{order date}} this Honourable Court delivered a ruling (via ECCMIS) by which it issued an interim injunction/order in {{prior application}} restraining the Respondent, his agents or assigns from {{prohibited acts}}. A copy of the ruling is attached marked {{annexure order}}.\n\n4. THAT the Respondent through his lawyers had actual knowledge of the order and its terms because it was issued on ECCMIS to which they are linked / they were personally served.\n\n5. THAT the order expressly restrained the Respondent and persons acting through him from {{prohibited acts}}.\n\n6. THAT notwithstanding the interim order, the Respondent personally and/or through his agents, servants, workmen or persons acting under his authority, has {{description of the acts of disobedience}}.\n\n7. THAT I know that the Respondent is capable of complying with the order by refraining from the prohibited acts, but he knowingly failed and/or refused to do so.\n\n8. THAT the disobedience has caused and continues to cause damage, and threatens to defeat the purpose of the order and the fair determination of the suit.\n\n9. THAT I bring this application to secure obedience to the Court\'s subsisting order and uphold the authority of this Honourable Court.\n\n10. THAT I pray that the Respondent be cited to show cause, be compelled to comply with the order, and be dealt with according to law if contempt is proved.\n\n11. THAT whatever is stated herein is true to the best of my knowledge and belief, save where stated otherwise.', 'Annex the ruling/order itself as an annexure; particularise each act of disobedience; disclose the source of anything not within the deponent\'s direct knowledge; the penal notice/show-cause prayer signals the seriousness.'),
 ('Jurat', 'SWORN at {{place}} by the said\n{{deponent}}\nthis {{day}} day of {{month}}, {{year}}.\n\n____________________________\nDEPONENT\n\nBEFORE ME:\n____________________________\nCOMMISSIONER FOR OATHS\n\nDrawn & Filed by:\n{{filing details}}', 'Complete only upon an actual oath before an authorised officer; for service on a corporation or firm, join the responsible officer personally where the order bound them.')]

CAPTION = '''THE REPUBLIC OF UGANDA
IN THE CHIEF MAGISTRATE'S COURT OF [STATION] AT [PLACE]
MISCELLANEOUS APPLICATION NO. [NUMBER] OF [YEAR]
(ARISING FROM MISC. APPLICATION NO. [NUMBER] OF [YEAR])
(Arising from MISC. APPLICATION NO. [NUMBER] OF [YEAR])
(Arising from CIVIL SUIT NO. [NUMBER] OF [YEAR])

AAAA .................................. APPLICANT
VERSUS
BBBB .................................. RESPONDENT

'''
EXAMPLE = [
 ('Motion caption', CAPTION + 'NOTICE OF MOTION\n(Under Section 33 of the Judicature Act, Section 98 of the Civil Procedure Act Cap 282, and Order 52 rules 1 and 2 of the Civil Procedure Rules, S.I. 71-1)'),
 ('Orders sought', '''TAKE NOTICE that this Honourable Court shall be moved on the [DAY] day of [MONTH], [YEAR] at [TIME] o'clock in the forenoon or soon thereafter as Counsel for the Applicant may be heard, for orders that:

1. A Declaration that the Respondent, jointly and/or severally, has disobeyed and is in contempt of the interim injunction of this Honourable Court dated [ORDER DATE], issued in Miscellaneous Application No. [NUMBER] of [YEAR].

2. An Order that the Respondent forthwith complies strictly with the said Order of interim injunction and ceases from [PROHIBITED ACTS].

3. An Order directing the Respondent to appear personally before this Honourable Court to show cause why he should not be punished for contempt of court.

4. That this Honourable Court be pleased to impose such lawful sanction as it considers appropriate, including committal to civil prison and/or a fine, in accordance with the law.

5. The Respondent and his servants, assigns, agents or any other person acting under him be ordered to cease any continuing acts of disobedience and restore compliance with the interim order, to the extent lawfully and practically possible.

6. Costs of this application be provided for.'''),
 ('Grounds', '''TAKE FURTHER NOTICE that this application is supported by the affidavit of AAAA, the applicant herein which shall be read and relied upon at the hearing, but briefly the grounds are that:

a) This Honourable Court issued a lawful and subsisting interim order of injunction on [ORDER DATE], issued in Miscellaneous Application No. [NUMBER] of [YEAR].

b) The Respondent and his Counsel were duly served with the ruling containing the Order by ECCMIS notification on [SERVICE DATE] and therefore had actual knowledge of its terms.

c) The interim order of injunction clearly restrained the Respondent, his agents, servants, workmen and persons acting under/through him from [PROHIBITED ACTS].

d) Despite knowledge of the order and ability to comply, the Respondent deliberately continued [PROHIBITED ACTS].

e) The disobedience is continuing and threatens the authority of this Court and the preservation of [SUBJECT OF THE ORDER].

f) It is in the interests of justice that the Respondent be compelled to obey the order and answer for any established contempt.

DATED at [PLACE] this [DAY] day of [MONTH], [YEAR].

____________________________
[FIRM] Advocates
COUNSEL FOR THE APPLICANT

Drawn & Filed by:
[FIRM] Advocates, [address withheld]'''),
 ('Affidavit caption', CAPTION + 'AFFIDAVIT IN SUPPORT'),
 ('Affidavit in support', '''I, AAAA, adult Ugandan of c/o [FIRM] Advocates, [address withheld], do hereby make oath and state as follows:

1. THAT I am the Applicant in the above matter, competent to swear this affidavit and conversant with the facts herein, save where stated otherwise.

2. THAT I instituted Civil Suit No. [NUMBER] of [YEAR] and Miscellaneous Application No. [NUMBER] of [YEAR] for an interim injunction, seeking protection of my interests and occupation in [SUBJECT OF THE ORDER].

3. THAT on [ORDER DATE] this Honourable Court delivered a ruling (via ECCMIS) by which it issued an interim injunction/order in Miscellaneous Application No. [NUMBER] of [YEAR] restraining the Respondent, his agents or assigns from [PROHIBITED ACTS]. A copy of the ruling is attached marked "A1".

4. THAT the Respondent through his lawyers had actual knowledge of the order and its terms because it was issued on ECCMIS to which they are linked.

5. THAT the order expressly restrained the Respondent and persons acting through him from [PROHIBITED ACTS].

6. THAT notwithstanding the interim order, the Respondent personally and/or through his agents, servants, workmen or persons acting under his authority, has [DESCRIPTION OF THE ACTS OF DISOBEDIENCE].

7. THAT I know that the Respondent is capable of complying with the order by refraining from the prohibited acts, but he knowingly failed and/or refused to do so.

8. THAT the disobedience has caused and continues to cause damage, and threatens to defeat the purpose of the order and the fair determination of the suit.

9. THAT I bring this application to secure obedience to the Court's subsisting order and uphold the authority of this Honourable Court.

10. THAT I pray that the Respondent be cited to show cause, be compelled to comply with the order, and be dealt with according to law if contempt is proved.

11. THAT whatever is stated herein is true to the best of my knowledge and belief, save where stated otherwise.'''),
 ('Jurat', '''SWORN at [PLACE] by the said
AAAA
this [DAY] day of [MONTH], [YEAR].

____________________________
DEPONENT

BEFORE ME:
____________________________
COMMISSIONER FOR OATHS

Drawn & Filed by:
[FIRM] Advocates, [address withheld]''')]
