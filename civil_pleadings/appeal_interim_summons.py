"""Ex parte summons and supporting affidavit for interim stay pending appeal."""

CAPTION_TEMPLATE = '''THE REPUBLIC OF UGANDA
IN {{court}}
MISCELLANEOUS APPLICATION NO. {{application number}}
(Arising from {{substantive stay application}})
(Arising from {{underlying suit}})

{{applicant}} ............................ APPLICANT / JUDGMENT DEBTOR
VERSUS
{{respondent}} ........................... RESPONDENT / JUDGMENT CREDITOR

'''
SECTIONS = [
 ('Summons caption', CAPTION_TEMPLATE + 'CHAMBER SUMMONS (EX PARTE)\n(Under {{procedural basis}})', 'Verify jurisdiction, current procedure and whether an ex parte application is justified.'),
 ('Hearing and orders', 'LET ALL PARTIES concerned attend {{judicial officer}} in chambers on {{hearing date and time}} or soon thereafter as counsel for the Applicant may be heard on an application for orders that:\n\n1. {{interim stay and duration}}.\n2. {{costs}}.', 'Identify the decree, substantive stay application and the duration of interim relief; verify notice and service requirements.'),
 ('Grounds and issue', 'TAKE NOTICE that the grounds are set out in {{supporting affidavit}}, which shall be read and relied on at the hearing, but briefly are:\n\n1. {{judgment and awards}}.\n2. {{notice of appeal and service}}.\n3. {{request for proceedings and service}}.\n4. {{execution threat and substantial loss}}.\n5. {{pending substantive stay and urgency}}.\n\nGIVEN under my hand and seal this {{issue date}}.\n\n____________________________\n{{court officer}}\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Set out the chronology and supported urgency, including material facts relevant to any ex parte hearing.'),
 ('Evidence caption', CAPTION_TEMPLATE + 'SUMMARY OF EVIDENCE', 'Match the application caption.'),
 ('Evidence and lists', '{{summary of evidence}}\n\nLIST OF WITNESSES\n\n{{witnesses}}\n\nLIST OF DOCUMENTS\n\n{{documents}}\n\nLIST OF AUTHORITIES\n\n{{authorities}}\n\nDATED at {{place and date}}.\n\n____________________________\nCOUNSEL FOR THE APPLICANT\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Identify actual witnesses and documents and verify authorities.'),
 ('Affidavit caption', CAPTION_TEMPLATE + 'AFFIDAVIT IN SUPPORT OF CHAMBER SUMMONS', 'Match the summons and the related proceedings.'),
 ('Affidavit', 'I, {{deponent}} of {{address}}, do solemnly make oath and state:\n\n1. THAT {{capacity and authority}}.\n\n2. THAT {{judgment and appeal steps}}. {{appeal notice and proceedings request annexures}}.\n\n3. THAT {{demand and decree}}. {{demand and decree annexures}}.\n\n4. THAT {{threat and substantial loss}}.\n\n5. THAT {{timing and security}}.\n\n6. THAT {{legal advice and source}}.\n\n7. THAT {{pending substantive application and purpose}}.\n\n8. THAT {{truth and sources}}.', 'Verify dates, service, amounts, security, threatened execution, sources of information and genuine annexure marks.'),
 ('Jurat', 'SWORN / AFFIRMED by {{deponent}} at {{jurat place and date}}.\n\n____________________________\nDEPONENT\n\nBEFORE ME:\n____________________________\nCOMMISSIONER FOR OATHS\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Complete only when actually sworn or affirmed before an authorised officer.')]

CAPTION = '''THE REPUBLIC OF UGANDA
IN THE HIGH COURT OF UGANDA AT [COURT STATION]
(CIVIL DIVISION)
MISCELLANEOUS APPLICATION NO. [NUMBER] OF 2022
(Arising from Miscellaneous Application No. [NUMBER] of 2022)
(Arising from Civil Suit No. [NUMBER] of 2014)

XXXX ENGINEERING LIMITED ................. APPLICANT / JUDGMENT DEBTOR
VERSUS
YYYY ..................................... RESPONDENT / JUDGMENT CREDITOR

'''
EXAMPLE = [
 ('Summons caption', CAPTION + 'CHAMBER SUMMONS (EX PARTE)\n(Under section 98 of the Civil Procedure Act and Order 43 rule 4(4) of the Civil Procedure Rules)'),
 ('Hearing and orders', '''LET ALL PARTIES concerned attend the Judge in chambers on the [day] of [month], 2022 at [time] or soon thereafter as counsel for the Applicant may be heard on an application for orders that:

1. Execution of the judgment or decree in Civil Suit No. [number] of 2014, or any order therein or arising therefrom, be stayed until disposal of the Applicant's application for stay of execution pending before this Court as Miscellaneous Application No. [number] of 2022.
2. Costs of this application be provided for.'''),
 ('Grounds and issue', '''TAKE NOTICE that the grounds of this application are set out in the affidavit of ZZZZ, which shall be read and relied on at the hearing, but briefly are:

1. On 11 April 2022 the Judge delivered judgment in the civil suit and made various orders and awards against the Applicant.
2. The Applicant was aggrieved and lodged a notice of appeal in the High Court on 20 April 2022, intending to appeal to the Court of Appeal against the decision.
3. On 22 April 2022 the Applicant applied for a typed record of proceedings to prepare the appeal documents. The notice of appeal and letter requesting proceedings were served on counsel for the Respondent on 22 April 2022.
4. Execution at this stage will render the application for stay nugatory. The Applicant believes that application has a high chance of success and that it will suffer substantial loss if it cannot recover money paid upon execution.
5. The application for stay was made within 17 days of judgment. Although the typed proceedings are yet to be availed, the Respondent has taken steps to recover the awards.
6. The substantive application for stay pending appeal has been filed but is yet to be disposed of.

GIVEN under my hand and the seal of this Honourable Court this [day] of [month], 2022.

____________________________
DEPUTY REGISTRAR

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]'''),
 ('Evidence caption', CAPTION + 'SUMMARY OF EVIDENCE'),
 ('Evidence and lists', '''The Applicant shall adduce evidence that judgment was entered for the Respondent on 11 April 2022, that the Applicant lodged a notice of appeal and requested a record of proceedings, and that the Respondent is demanding the decretal sums and threatening execution before the appeal documents can be finalised. If execution proceeds, the Applicant shall incur substantial loss because it will not recover its money in the event of a successful appeal. The application for stay was filed promptly; the Applicant is ready to furnish security as ordered by the Court. The substantive inter partes application for stay is yet to be heard and disposed of.

LIST OF WITNESSES

1. ZZZZ.

LIST OF DOCUMENTS

1. Documents attached to the affidavit of ZZZZ.
2. Others as may be provided.

LIST OF AUTHORITIES

1. The Civil Procedure Act and Civil Procedure Rules.
2. Lawrence Musiitwa Kyazze v Eunice Busingye, Supreme Court Civil Application No. 18 of 1990.
3. Kampala Bottlers Ltd v Uganda Bottlers Ltd, Supreme Court Civil Application No. 25 of 1995.
4. DFCU Bank Ltd v Ann Persis Nakate Lusejjere, Court of Appeal Civil Application No. 29 of 2003.
5. Tropical Commodities Suppliers Ltd and 2 Others v International Credit Bank Ltd (in liquidation), Miscellaneous Application No. 379 of 2003.
6. Others as may be provided.

DATED at [place] this [day] of [month], 2022.

____________________________
COUNSEL FOR THE APPLICANT

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]'''),
 ('Affidavit caption', CAPTION + 'AFFIDAVIT IN SUPPORT OF CHAMBER SUMMONS'),
 ('Affidavit', '''I, ZZZZ, of c/o MMMM Advocates, [address withheld], make oath and state as follows:

1. THAT I am an adult, the Senior Administrative Officer of the Applicant, duly authorised to swear this affidavit on its behalf.

2. THAT on 11 April 2022 the learned trial Judge delivered judgment in the civil suit and made various orders and awards against the Applicant, the Defendant in that suit.

3. THAT the Applicant was aggrieved and lodged a notice of appeal in the High Court on 20 April 2022, intending to appeal to the Court of Appeal against the whole decision.

4. THAT on 22 April 2022 the Applicant applied to Court for a typed record of proceedings to prepare the appeal documents.

5. THAT on 22 April 2022 counsel for the Respondent was served with the notice of appeal and the letter requesting proceedings. Photocopies are Attached Hereto and Marked Annexures AA and AB respectively.

6. THAT on 27 April 2022 counsel for the Respondent demanded payment of the decretal sums by a letter dated 26 April 2022, enclosing a decree. Photocopies are Attached Hereto and Marked Annexures AC and AD respectively.

7. THAT I believe that if the Respondent executes before the record of proceedings is ready or the appeal is filed, both the application for stay and the intended appeal shall be rendered nugatory.

8. THAT the Applicant shall incur substantial loss if execution is not stayed, as even if the Court of Appeal reverses the judgment, more than UGX 127,280,000 will be lost and the Respondent will be nowhere to be seen to refund it.

9. THAT the application for stay has been made within 17 days of judgment.

10. THAT the Applicant is ready and willing to furnish security for performance of the decree as the Court may impose.

11. THAT our lawyer, MMMM Advocates, has advised me, and I believe the advice to be true, that the intended appeal has high chances of success because the Applicant handled the expenses from the accident until after burial, the Supreme Court decided that only a modest figure is granted for loss of expectation of life, and the general damages and interest awarded were based on wrong legal principles.

12. THAT the Applicant filed a substantive application for stay of execution pending appeal as Miscellaneous Application No. [number] of 2022, which is yet to be disposed of.

13. THAT I make this affidavit in support of the application for an ex parte order to stay execution pending hearing and disposal of the substantive application.

14. THAT what I have stated is true to the best of my knowledge, save for paragraphs 2 to 5, 8 and 11, which are based on my lawyer's advice that I believe to be true.'''),
 ('Jurat', '''SWORN by ZZZZ at [place]
this [day] of [month], 2022.

____________________________
DEPONENT

BEFORE ME:
____________________________
COMMISSIONER FOR OATHS

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]''')]

# Present the supporting affidavit immediately after its summons.
_ORDER = ('Summons caption', 'Hearing and orders', 'Grounds and issue',
          'Affidavit caption', 'Affidavit', 'Jurat', 'Evidence caption', 'Evidence and lists')
SECTIONS.sort(key=lambda section: _ORDER.index(section[0]))
EXAMPLE.sort(key=lambda section: _ORDER.index(section[0]))
