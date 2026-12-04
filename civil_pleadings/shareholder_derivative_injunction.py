"""Chamber summons and supporting affidavit for a temporary injunction in shareholder derivative proceedings."""

CAPTION_TEMPLATE = '''THE REPUBLIC OF UGANDA
IN {{court}}
MISCELLANEOUS APPLICATION NO. {{application number}}
(ARISING FROM MISCELLANEOUS CAUSE NO. {{related cause number}})

{{applicant}} .................................. APPLICANT
VERSUS
{{respondents}} ............................... RESPONDENTS

'''
SECTIONS = [
 ('Summons caption', CAPTION_TEMPLATE + 'CHAMBER SUMMONS\n(Under {{procedural basis}})', 'Verify the court, the related cause, the parties and the procedural basis and division.'),
 ('Orders sought', 'LET ALL PARTIES CONCERNED attend {{hearing date and time}} or soon thereafter as counsel for the Applicant may be heard, on an application for orders that:\n\n1. {{temporary injunction}}.\n2. {{alternative joint signatory}}.\n3. {{costs}}.', 'Identify the account and bank to be restrained, the alternative joint signatory order and the duration of the restraint.'),
 ('Grounds', 'TAKE NOTICE that this application is supported by the affidavit of {{deponent}}, a director and shareholder of the Applicant, which shall be read and relied upon at the hearing, but the grounds are briefly as follows:\n\n1. {{shareholder interest}}.\n2. {{majority control and sole account access}}.\n3. {{unauthorised withdrawals}}.\n4. {{escalating dissipation}}.\n5. {{diversion of funds}}.\n6. {{failure to account}}.\n7. {{derivative cause}}.\n8. {{render proceedings nugatory}}.\n9. {{irreparable injury}}.\n10. {{balance of convenience}}.\n11. {{jurisdiction}}.\n12. {{just and equitable}}.', 'State the shareholding and control, the unauthorised withdrawals, the derivative cause and the risk to the proceedings; do not exaggerate the account history.'),
 ('Date and issue', 'This Chamber Summons is taken out by {{filing details}}.\n\nDATED at {{place and date}}.\n\n____________________________\nCOUNSEL FOR THE APPLICANT\n\nGIVEN under my hand and the Seal of this Honourable Court this {{issue date}}.\n\n____________________________\nREGISTRAR\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Verify issue, notice and service requirements.'),
 ('Affidavit caption', CAPTION_TEMPLATE + 'AFFIDAVIT IN SUPPORT OF THE CHAMBER SUMMONS', 'Match the summons and related cause.'),
 ('Affidavit', 'I, {{deponent}} of {{address}}, do solemnly make oath and state as follows:\n\n1. THAT I am {{capacity and sound mind}}.\n\n2. THAT {{applicant incorporation}}. {{annexure}}.\n\n3. THAT {{share purchase}}. {{annexure}}.\n\n4. THAT {{member status and interest}}.\n\n5. THAT {{majority control}}. {{annexure}}.\n\n6. THAT {{sole account access}}.\n\n7. THAT {{unauthorised withdrawals}}. {{annexure}}.\n\n8. THAT {{escalating dissipation}}. Refer to {{bank statements annexure}}.\n\n9. THAT {{no authority and no consent}}.\n\n10. THAT {{diversion of funds}}.\n\n11. THAT {{fraud and breach of duty}}.\n\n12. THAT {{failure to account}}.\n\n13. THAT {{derivative cause}}. {{annexure}}.\n\n14. THAT {{advice serious and triable issues}}.\n\n15. THAT {{risk to pending and intended proceedings}}.\n\n16. THAT {{advice irreparable injury}}.\n\n17. THAT {{balance of convenience}}.\n\n18. THAT {{no prejudice and alternative order}}.\n\n19. THAT {{ready to abide by terms}}.\n\n20. THAT {{just and equitable}}.\n\n21. THAT {{swearing for injunction}}.\n\n22. THAT {{truth and sources}}.', 'Verify the shareholding, the account and statements, the withdrawals and their application, the derivative cause and the advice of counsel; attach genuine search statements, agreements and bank statements.'),
 ('Jurat', 'SWORN at {{jurat place}} this {{jurat date}} by the said {{deponent}}.\n\n____________________________\nDEPONENT\n\nBEFORE ME:\n____________________________\nCOMMISSIONER FOR OATHS\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Complete only upon an actual oath before an authorised officer.')]

CAPTION = '''THE REPUBLIC OF UGANDA
IN THE HIGH COURT OF UGANDA AT [COURT STATION]
(COMMERCIAL DIVISION)
MISCELLANEOUS APPLICATION NO. [NUMBER] OF 2026
(ARISING FROM MISCELLANEOUS CAUSE NO. 302 OF 2026)

AAAA INVESTMENT (U) LIMITED ............................ APPLICANT
VERSUS
1. DDDD ................................................... RESPONDENTS
2. ZZZZ LIMITED

'''
EXAMPLE = [
 ('Summons caption', CAPTION + 'CHAMBER SUMMONS\n(Under section 37 of the Judicature Act, Cap 16; sections 64 and 98 of the Civil Procedure Act, Cap 282; Order 41 rules 1, 2 and 9 of the Civil Procedure Rules, S.I. 71-1; and all other enabling laws)'),
 ('Orders sought', '''LET ALL PARTIES CONCERNED attend before this Honourable Court on the [day] of [month], 2026 at [time] o'clock in the forenoon or soon thereafter as counsel for the Applicant may be heard, on an application for orders that:

1. A temporary injunction issues restraining the 1st Respondent, whether by himself, his agents, servants, employees or any person acting under or through him, from withdrawing, transferring or otherwise transacting on or dealing with the monies on the 2nd Respondent's operations account No. [account number withheld] held with [bank withheld], pending the hearing and determination of Miscellaneous Cause No. 302 of 2026 and of any suit instituted pursuant to leave granted therein.
2. In the alternative, a representative nominated by the Applicant be appointed a joint signatory to the said account, and no withdrawal, transfer or other transaction be effected on the said account without the joint authorization of the 1st Respondent and the said representative, pending the hearing and determination of Miscellaneous Cause No. 302 of 2026 and of any suit instituted pursuant to leave granted therein.
3. The costs of this application be provided for.'''),
 ('Grounds', '''TAKE NOTICE that this application is supported by the affidavit of CCCC, a director and shareholder of the Applicant, which shall be read and relied upon at the hearing, but the grounds are briefly as follows:

1. The Applicant is a member and shareholder of the 2nd Respondent, having purchased 40% of its issued shares from the 1st Respondent on 28 April 2025, and accordingly has a legitimate and substantial interest in the protection of the property, assets and corporate interests of the 2nd Respondent.
2. The 1st Respondent is the majority shareholder and a director of the 2nd Respondent and, by virtue of that shareholding and office, exercises control over the affairs, funds, operations and assets of the 2nd Respondent, including sole access to and control over its operations account No. [account number withheld] held with [bank withheld].
3. On multiple occasions between the 8th day of June 2026 and the 10th day of September 2026, the 1st Respondent wrongfully, fraudulently and without the authority of any organ of the 2nd Respondent withdrew from the said account monies amounting to UGX 1,101,346,290.
4. Of the said sum, the 1st Respondent withdrew UGX 300,000,000 between the 5th day and the 10th day of September 2026 alone, which demonstrates that the dissipation of the 2nd Respondent's funds is continuing and escalating.
5. The monies so withdrawn were not applied to the legitimate business of the 2nd Respondent but were instead diverted to the personal benefit of the 1st Respondent, in gross breach of his fiduciary and statutory duties as a director, occasioning substantial financial loss to the 2nd Respondent.
6. The 1st Respondent has failed and/or refused to account for the said monies and has rebuffed the Applicant's efforts to resolve this matter amicably.
7. The Applicant has instituted Miscellaneous Cause No. 302 of 2026, pending before this Honourable Court, seeking leave to commence a derivative suit against the 1st Respondent in the name and on behalf of the 2nd Respondent, which raises serious and triable issues of law and fact, including fraud, misappropriation, unlawful dealing with company funds and breach of fiduciary duty.
8. The 1st Respondent retains sole access to and control over the said account and, unless restrained, shall continue to withdraw and dissipate the funds of the 2nd Respondent, thereby rendering Miscellaneous Cause No. 302 of 2026 and the intended derivative suit nugatory.
9. The Applicant and the 2nd Respondent shall suffer irreparable injury if the temporary injunction is not granted, since cash once withdrawn and dissipated is difficult, if not impossible, to trace and recover, and the operations, income and business of the 2nd Respondent, together with its ability to meet its obligations, shall be crippled in a manner that cannot be adequately atoned for by an award of damages.
10. The balance of convenience lies in favour of the Applicant, since leaving the 1st Respondent with sole access to and control over the account exposes the 2nd Respondent to further loss, whereas the 1st Respondent, who has no personal entitlement to the funds of the 2nd Respondent, shall suffer no prejudice if this application is allowed.
11. This Honourable Court has the jurisdiction to preserve the subject matter of the pending proceedings and to prevent the abuse of its process pending their determination.
12. It is just and equitable that this application be allowed.'''),
 ('Date and issue', '''This Chamber Summons is taken out by MMMM Advocates, [address withheld], Advocates for the Applicant.

DATED at [place] this [day] of [month], 2026.

____________________________
COUNSEL FOR THE APPLICANT

GIVEN under my hand and the Seal of this Honourable Court this [day] of [month], 2026.

____________________________
REGISTRAR

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]'''),
 ('Affidavit caption', CAPTION + 'AFFIDAVIT IN SUPPORT OF THE CHAMBER SUMMONS'),
 ('Affidavit', '''I, CCCC, a director and shareholder of the Applicant and a male adult Ugandan of sound mind, well conversant with the facts of this matter, of c/o MMMM Advocates, [address withheld], do solemnly make oath and state as follows:

1. I am a director and shareholder of the Applicant, well conversant with the facts of this matter, and I swear this affidavit in that capacity.

2. The Applicant is a company duly incorporated under the laws of Uganda. A copy of the Applicant's search statement is Attached Hereto and Marked Annexure A.

3. On the 28th day of April 2025, the Applicant purchased 40% of the issued shares in the 2nd Respondent from the 1st Respondent. A copy of the share purchase agreement is Attached Hereto and Marked Annexure B.

4. By virtue of the said purchase, the Applicant is a member and shareholder of the 2nd Respondent and has a legitimate and substantial interest in the protection of the property, assets and corporate interests of the 2nd Respondent.

5. The 1st Respondent is the majority shareholder and a director of the 2nd Respondent and, by virtue of that shareholding and office, has at all material times exercised control over the affairs, funds, operations and assets of the 2nd Respondent. A copy of the 2nd Respondent's search statement is Attached Hereto and Marked Annexure C.

6. At all material times, the 1st Respondent has had sole access to and control over the 2nd Respondent's operations account No. [account number withheld] held with [bank withheld] ("the Account").

7. On multiple occasions between the 8th day of June 2026 and the 10th day of September 2026, the 1st Respondent withdrew from the Account monies amounting to UGX 1,101,346,290. Copies of the relevant bank statements are attached hereto and jointly marked Annexure D.

8. Of the said sum, the 1st Respondent withdrew UGX 300,000,000 between the 5th day and the 10th day of September 2026 alone. Refer to Annexure D.

9. I know that the said withdrawals were fraudulent and were made without the authority of the Board of Directors, the members or any other organ of the 2nd Respondent. The Applicant, as the holder of 40% of the issued shares, was neither consulted on nor consented to any of the said withdrawals.

10. The monies so withdrawn were not applied to the legitimate business of the 2nd Respondent but were instead diverted to the personal benefit of the 1st Respondent.

11. The said conduct of the 1st Respondent constitutes a fraud on the 2nd Respondent and its minority shareholder, and a gross breach of the fiduciary and statutory duties which he owes to the 2nd Respondent as its director, and has occasioned substantial financial loss to the 2nd Respondent.

12. The 1st Respondent has failed and/or refused to account for the monies of the 2nd Respondent which he withdrew, transferred, diverted and/or otherwise dealt with, and has rebuffed the Applicant's several efforts to resolve this matter amicably.

13. The Applicant has instituted Miscellaneous Cause No. 302 of 2026, which is pending before this Honourable Court, seeking leave to commence a derivative suit against the 1st Respondent in the name and on behalf of the 2nd Respondent, with a view to recovering the said monies. A copy of the application is Attached Hereto and Marked Annexure E.

14. I am advised by the Applicant's lawyers, which advice I verily believe to be true, that the said application and the intended derivative suit raise serious and triable issues of law and fact, including fraud, misappropriation, unlawful dealing with company funds and breach of fiduciary duty.

15. The recent and escalating withdrawals demonstrate that, unless restrained, the 1st Respondent shall continue to withdraw and dissipate the funds of the 2nd Respondent, thereby rendering any order or judgment obtained in the pending and intended proceedings nugatory, and exposing the 2nd Respondent to continuing financial loss, disruption of its operations and inability to meet its existing obligations.

16. I am further advised by the Applicant's lawyers aforesaid, which advice I verily believe to be true, that cash once withdrawn and dissipated is difficult, if not impossible, to trace and recover, and that the injury which the Applicant and the 2nd Respondent stand to suffer cannot be adequately atoned for by an award of damages.

17. The balance of convenience lies in favour of the Applicant, since leaving the 1st Respondent with sole discretion over, access to and control of the account will enable him to make further withdrawals to the detriment of the 2nd Respondent and the Applicant.

18. On the contrary, the 1st Respondent, who has no personal entitlement to the funds of the 2nd Respondent, shall suffer no prejudice if this application is allowed, and the alternative order sought shall ensure that the legitimate operations of the 2nd Respondent continue uninterrupted.

19. The Applicant is ready and willing to abide by such terms and conditions as this Honourable Court may impose in granting the orders sought.

20. It is just, equitable and in the interests of justice that this Honourable Court grant the orders sought.

21. I swear this affidavit in support of the application for a temporary injunction.

22. Whatever is stated hereinabove is true and correct to the best of my knowledge, save for paragraphs 14 and 16, the information whereof is based on the advice of counsel, which I verily believe to be true.'''),
 ('Jurat', '''SWORN at [place] this [day] of [month], 2026 by the said CCCC.

____________________________
DEPONENT

BEFORE ME:
____________________________
COMMISSIONER FOR OATHS

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]''')]
