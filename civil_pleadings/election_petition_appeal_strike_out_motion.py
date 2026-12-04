"""Notice of motion, supporting affidavit and summary of evidence to strike out an election petition appeal for failure to take the essential steps in the proceedings."""

CAPTION_TEMPLATE = '''THE REPUBLIC OF UGANDA
IN {{court}}
ELECTION PETITION APPEAL CIVIL APPLICATION NO. {{application number}}
(ARISING FROM ELECTION PETITION APPEAL NO. {{appeal number}})
(ARISING FROM {{petition number}})

{{applicant}} ................................. APPLICANT
VERSUS
{{respondent}} ................................. RESPONDENT

'''
SECTIONS = [
 ('Motion caption', CAPTION_TEMPLATE + 'NOTICE OF MOTION\n(Under {{procedural basis}})', 'Check the court station, the appeal and the election petition from which it arises; confirm the rules invoked and whether a single justice or the full court must hear the application.'),
 ('Orders sought', 'TAKE NOTICE that this Honourable Court shall be moved on the {{hearing day}} of {{hearing month}}, {{year}} at {{hearing time}} o\'clock in the forenoon or afternoon or soon thereafter as the Applicant can be heard on an application for orders that:\n\n1. {{strike out order}}.\n2. {{costs order}}.', 'State the essential-steps failure with particularity; include a costs order; keep the orders within the application\'s scope.'),
 ('Grounds', 'TAKE FURTHER NOTICE that the grounds upon which this application is based are set out in the affidavit of {{deponent}}, the Applicant, attached hereto, which shall be read and relied upon at the hearing but briefly are that:\n\n(i) No valid oral notice of appeal was given by the Respondent upon delivery of the judgment of the lower court on {{judgment date}}.\n(ii) The Respondent accordingly filed a written notice of appeal on the {{notice date}}, which was signed and sealed by the lower court on the same day.\n(iii) The notice of appeal was not served on the Applicant or his lawyers within {{service period}} as required by law or at all.\n(iv) The Respondent filed the record of appeal in this Court outside the time prescribed by law.\n(v) The Respondent accordingly failed to take the essential steps in the proceedings within the prescribed time without sufficient or justifiable cause.\n(vi) The Applicant shall be prejudiced by having to defend an appeal that is incompetent within the law.\n(vii) The interests of justice demand that this application is allowed.', 'Set out the chronology with dates from the record; identify the specific rule for each step; annex documentary proof of each failure.'),
 ('Date and issue', 'DATED at {{place}} this {{day}} day of {{month}}, {{year}}.\n\n____________________________\n{{applicant counsel}}\nJOINT COUNSEL FOR THE APPLICANT\n\n{{co-counsel}}\nJOINT COUNSEL FOR THE APPLICANT\n\nLODGED in the Registry of this Honourable Court this {{lodge day}} day of {{month}}, {{year}}.\n\n____________________________\nREGISTRAR\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Confirm joint filing where instructed; verify the lodging note, the registrar\'s seal and each counsel\'s signature block.'),
 ('Summary of evidence', CAPTION_TEMPLATE + 'APPLICANT\'S SUMMARY OF EVIDENCE\n\nThe Applicant shall lead evidence at the hearing that no valid oral notice of appeal was given upon delivery of the judgment of the lower court, and that the written notice of appeal filed afterwards was not served on the Applicant within the prescribed time; and that the record of appeal was filed out of time.\n\nLIST OF WITNESSES\n1. The Applicant.\n2. Others with leave of the Court.\n\nLIST OF DOCUMENTS\n1. All annexures to the affidavit in support of the application.\n2. Others with leave of the Court.\n\nLIST OF AUTHORITIES\n1. The Constitution of the Republic of Uganda.\n2. The Judicature Act, Cap 13.\n3. The Parliamentary Elections Act, 2005, as amended.\n4. The Judicature (Court of Appeal Rules) Directions, S.I. 13-10.\n5. The Parliamentary Elections (Election Petitions) Rules, S.I. 141-2.\n\nDATED at {{place}} this {{day}} day of {{month}}, {{year}}.\n\n____________________________\n{{applicant counsel}}\nJOINT COUNSEL FOR THE APPLICANT', 'Match the summary to the affidavit paragraph by paragraph; keep the witness, document and authority lists accurate and modest.'),
 ('Affidavit caption', CAPTION_TEMPLATE + 'AFFIDAVIT IN SUPPORT OF THE NOTICE OF MOTION', 'Match the notice of motion exactly, including the appeal and petition numbers.'),
 ('Affidavit', 'I, {{deponent}} of {{deponent address}} AND C/o {{counsel addresses}}, do hereby solemnly take oath and state that:\n\n1. I am an adult Ugandan of sound mind and the Applicant herein. I swear this affidavit in that capacity.\n\n2. I was the {{petition role}} in {{petition number}} before the High Court and the {{appeal role}} in the appeal to this Court arising out of that petition.\n\n3. Judgment in the lower court was delivered on the {{judgment date}} by the Honourable Judge.\n\n4. Upon delivery of the judgment, the Respondent\'s counsel purported to give an oral notice of appeal against the decision of the lower court.\n\n5. I am advised by my lawyers, which advice I verily believe, that the purported oral notice of appeal did not comply with {{oral notice provision}}, among others.\n\n6. Realizing that no valid oral notice of appeal had been given in the lower court in accordance with the law, the Respondent accordingly filed a written notice of appeal on the {{notice date}}, which was signed and sealed by the Registrar of the High Court on the same day. A copy of the notice of appeal is annexed hereto as \"{{annexure B}}\".\n\n7. The notice of appeal was not served on me or my counsel within {{service period}} as required by law or at all to date.\n\n8. Furthermore, the Respondent filed the record of appeal in this Court outside the prescribed time without justifiable cause. The memorandum of appeal was filed in Court on the {{memorandum date}}. The {{record period}} within which the record of appeal ought to have been filed lapsed on the {{lapse date}}, yet the record was filed on the {{record date}} after the expiry of the time prescribed by law. Copies of the memorandum of appeal and the record of appeal are annexed hereto as \"{{annexure C}}\" and \"{{annexure D}}\".\n\n9. I am advised by my lawyers, which advice I verily believe, that the Respondent accordingly failed to take the essential steps in the proceedings within the prescribed time without sufficient or justifiable cause.\n\n10. I will be prejudiced by having to defend an appeal that is incompetent within the law.\n\n11. The interests of justice demand that this application is allowed.\n\n12. I swear this affidavit in support of my application for the orders sought therein.\n\n13. Whatever I have stated herein is true to the best of my knowledge save for the information and advice the sources whereof are stated herein.', 'Anchor every date to the record; separate personal knowledge from advice of counsel; annex the judgment, the notice of appeal, the memorandum and the record with filing particulars.'),
 ('Annexures', 'A. Extract of the record of the lower court showing delivery of judgment, the purported oral notice of appeal and the exchanges between counsel.\nB. The written notice of appeal, signed and sealed by the lower court.\nC. The memorandum of appeal and its filing particulars.\nD. The record of appeal and the receipts evidencing the date of filing.\n\nEach annexure must be marked, certified as a true copy where required, and referred to in the affidavit by letter.', 'Mark annexures consecutively; certify true copies; cross-reference every date in the affidavit to a lettered annexure.'),
 ('Jurat', 'SWORN this {{jurat day}} day of {{month}}, {{year}} at {{jurat place}} before me the said {{deponent}}.\n\n____________________________\nDEPONENT\n\nBEFORE ME:\n____________________________\nCOMMISSIONER FOR OATHS\n{{commissioner details}}\n\nDRAWN AND FILED BY:\n{{filing details}}\n\nJOINTLY PREPARED AND FILED BY:\n{{joint filing details}}', 'Complete only upon an actual oath or affirmation before an authorised officer; list every jointly instructing firm.')]

CAPTION = '''THE REPUBLIC OF UGANDA
IN THE COURT OF APPEAL OF UGANDA AT KAMPALA
ELECTION PETITION APPEAL CIVIL APPLICATION NO. [NUMBER] OF 2026
(ARISING FROM ELECTION PETITION APPEAL NO. [NUMBER] OF 2021)
(ARISING FROM HIGH COURT ELECTION PETITION NO. [NUMBER] OF 2021)

AAAA ........................................... APPLICANT
VERSUS
BBBB ........................................... RESPONDENT

'''
EXAMPLE = [
 ('Motion caption', CAPTION + 'NOTICE OF MOTION\n(Under Rules 2(2), 43(1), (2) and (3), 44(1), 76(3), 78(1) and 82 of the Judicature (Court of Appeal Rules) Directions, S.I. 13-10; Rules 29 and 31 of the Parliamentary Elections (Election Petitions) Rules, S.I. 141-2; and all other enabling law)'),
 ('Orders sought', '''TAKE NOTICE that this Honourable Court shall be moved on the [day] of [month], 2026 at [time] o'clock in the forenoon or afternoon or soon thereafter as the Applicant can be heard on an application for orders that:

1. The Respondent's Appeal be struck out for failing to take essential steps in the proceedings within the prescribed time without any justifiable cause.
2. Costs of the application be provided for.'''),
 ('Grounds', '''TAKE FURTHER NOTICE that the grounds upon which the application is based are set out in the affidavit of the Applicant attached hereto which shall be read and relied on at the hearing but briefly, they are that: -

(i) No valid oral notice of appeal was given by the Respondent upon delivery of the judgment of the lower Court on the [day] of [month], 2021.
(ii) The Respondent accordingly, filed a written notice of appeal on the [day] of [month], 2021 which was signed and sealed by the lower Court on the same day.
(iii) The notice of appeal was not served on the Applicant and/or his lawyers within seven (7) days as required by law or at all.
(iv) Furthermore, the Respondent filed the record of appeal in this Court outside the time prescribed by the law.
(v) The Respondent accordingly, failed to take essential steps in the proceedings within time without sufficient or justifiable cause.
(vi) The Applicant shall be prejudiced by having to defend an appeal that is incompetent within the law.
(vii) The interests of justice demand that this application is allowed.'''),
 ('Date and issue', '''DATED at Kampala this [day] of [month], 2022.

____________________________
[FIRM ONE] ADVOCATES
JOINT COUNSEL FOR THE APPLICANT

[FIRM TWO] ADVOCATES
JOINT COUNSEL FOR THE APPLICANT

LODGED in the Registry of this Honourable Court this [day] of [month], 2022.

____________________________
REGISTRAR

DRAWN AND FILED BY:
[FIRM ONE] Advocates, [address withheld], jointly with [FIRM TWO] Advocates, [address withheld]'''),
 ('Summary of evidence', CAPTION + '''APPLICANT'S SUMMARY OF EVIDENCE

The Applicant shall lead evidence at the hearing that no valid oral notice of appeal was given upon delivery of the judgment of the lower Court and the written notice of appeal filed afterwards was not served on the Applicant or his lawyers in time.

LIST OF WITNESSES

The Applicant

Others with leave of the Court

LIST OF DOCUMENTS

All annexures to the affidavit in support of the application

Others with leave of the Court

LIST OF AUTHORITIES

The Constitution of the Republic of Uganda

The Judicature Act, Cap 13

The Parliamentary Elections Act, 2005 as amended

The Judicature (Court of Appeal Rules) Directions

The Parliamentary Elections (Election Petitions) Rules

Case law

Others with leave of the Court

DATED at Kampala this [day] of [month], 2022.

____________________________
[FIRM ONE] ADVOCATES
JOINT COUNSEL FOR THE APPLICANT'''),
 ('Affidavit caption', CAPTION + 'AFFIDAVIT IN SUPPORT OF THE NOTICE OF MOTION'),
 ('Affidavit', '''I, AAAA, of C/o [FIRM ONE] Advocates and C/o [FIRM TWO] Advocates, do hereby solemnly take oath and state that:

1. I am an adult Ugandan of sound mind and the Applicant herein. I swear this affidavit in that capacity.

2. I was the 1st Respondent in the Election Petition before the High Court and the 1st Respondent in the appeal to this Court arising out of that petition.

3. Judgment in the lower Court was delivered by the Honourable Judge on the [day] of [month], 2021.

4. Upon delivery of the judgment, the Respondent's Counsel purported to give an oral notice of appeal against the decision of the High Court. A copy of the extract of the record is annexed hereto and marked as "A".

5. I am advised by my lawyers, which advice I verily believe, that the purported oral notice of appeal did not comply with the provisions of Rule 76(3) of the Judicature (Court of Appeal Rules) Directions, among others.

6. Realizing that indeed, no valid oral notice of appeal had been given in the lower Court in accordance with the law, the Respondent accordingly, filed a written notice of appeal on the [day] of [month], 2021 which was signed and sealed by the Registrar of the High Court on the same day. A copy of the notice of appeal is annexed hereto and marked as "B".

7. The notice of appeal was not served on me or my Counsel within seven (7) days as required by law or at all to date.

8. Furthermore, the Respondent filed the record of appeal in this Court outside the prescribed time without justifiable cause. The Memorandum of Appeal was filed in Court on the [day] of [month], 2021. The thirty (30) days within which to file the record of appeal lapsed on the [day] of [month], 2021 yet the record was filed on the [day] of [month], 2021 after the expiry of the time prescribed by the law. Copies of the Memorandum of Appeal and the record of appeal are annexed hereto and marked as "C" and "D".

9. I am advised by my lawyers, which advice I verily believe, that the Respondent accordingly, failed to take the essential steps in the proceedings in the prescribed time without sufficient or justifiable cause.

10. I will be prejudiced by having to defend an appeal that is incompetent within the law.

11. The interests of justice demand that the application is allowed.

12. I swear this affidavit in support of my application for the orders sought therein.

13. Whatever I have stated herein is true to the best of my knowledge save for the information and advice the sources whereof are stated herein.'''),
 ('Annexures', '''A. Extract of the record of the lower court showing delivery of judgment, the purported oral notice of appeal and the exchanges between counsel.
B. The written notice of appeal, signed and sealed by the lower court.
C. The memorandum of appeal and its filing particulars.
D. The record of appeal and the receipts evidencing the date of filing.'''),
 ('Jurat', '''SWORN this [day] day of [month], 2022 at Kampala before me by the said AAAA.

____________________________
DEPONENT

BEFORE ME:
____________________________
COMMISSIONER FOR OATHS
[COMMISSIONER FOR OATHS AND ADVOCATE, CONTACT WITHHELD]

DRAWN AND FILED BY:
[FIRM ONE] Advocates, [address withheld]

JOINTLY DRAWN AND FILED BY:
1. [FIRM ONE] Advocates, [address withheld]
2. [FIRM TWO] Advocates, [address withheld]''')]
