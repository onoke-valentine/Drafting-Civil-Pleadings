"""Notice of motion, supporting affidavit and summary of evidence for stay of execution pending appeal."""

CAPTION_TEMPLATE = '''THE REPUBLIC OF UGANDA
IN {{court}}
CIVIL APPLICATION NO. {{application number}}
(ARISING FROM CIVIL APPEAL NO. {{appeal number}})
(ARISING FROM {{underlying suit number}})

{{applicant}} .................................. APPLICANT
VERSUS
{{respondents}} .................................. RESPONDENTS

'''
SECTIONS = [
 ('Motion caption', CAPTION_TEMPLATE + 'NOTICE OF MOTION\n(Under {{procedural basis}})', 'Verify the court, the appeal, the underlying suit and the procedural basis.'),
 ('Orders sought', 'TAKE NOTICE that this Honourable Court shall be moved on {{hearing date and time}} or soon thereafter as counsel for the Applicant can be heard on an application for orders that:\n\n(a) {{stay of execution pending appeal}}.\n(b) {{costs}}.', 'Identify the judgment and decree to be stayed and the appeal pending; tie the stay to that appeal.'),
 ('Grounds', 'TAKE FURTHER NOTICE that the grounds of this application are set out in the affidavit of {{deponent}}, the Applicant herein, which shall be read and relied upon at the hearing, but briefly the grounds are that:\n\n(a) {{failure in the high court}}.\n(b) {{appeal steps taken}}.\n(c) {{imminent threat of execution}}.\n(d) {{made without unreasonable delay}}.\n(e) {{appeal rendered nugatory}}.\n(f) {{serious questions and likelihood of success}}.\n(g) {{status quo and justice}}.', 'State the procedural history, the threat of execution with particulars, the timing, the prospects of the appeal and the balance of convenience.'),
 ('Date and issue', 'DATED at {{place and date}}.\n\n____________________________\nCOUNSEL FOR THE APPLICANT\n\nLODGED in the Registry of this Court this {{issue date}}.\n\n____________________________\nREGISTRAR\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Verify issue, notice and service requirements.'),
 ('Affidavit caption', CAPTION_TEMPLATE + 'AFFIDAVIT IN SUPPORT OF APPLICATION', 'Match the motion, the appeal and the underlying suit.'),
 ('Affidavit', 'I, {{deponent}} care of {{service address}} do solemnly swear and state as follows:\n\n1. THAT {{capacity}}.\n\n2. THAT {{unsuccessful party}}. {{judgment annexure}}\n\n3. THAT {{notice of appeal and request}}. {{notice of appeal annexures}}\n\n4. THAT {{appeal pending}}. {{record of appeal annexures}}\n\n5. THAT {{threat of execution}}.\n\n6. THAT {{report of sale}}.\n\n7. THAT {{visit and photographs}}. {{photographs annexures}}\n\n8. THAT {{further visit and construction}}. {{construction annexures}}\n\n9. THAT {{notice to persons carrying out works}}.\n\n10. THAT {{response of persons carrying out works}}.\n\n11. THAT {{application without unreasonable delay}}.\n\n12. THAT {{appeal rendered nugatory}}.\n\n13. THAT {{appeal raises serious questions}}.\n\n14. THAT {{advice to stay execution}}.\n\n15. THAT {{advice that grounds warrant stay}}.\n\n16. THAT {{substantial loss}}.\n\n17. THAT {{interests of justice}}.\n\n18. THAT {{swears for stay}}.\n\n19. THAT {{truth and sources}}.', 'Verify the judgment, the appeal, the acts of execution complained of and the photographs; attach the judgment, the notice of appeal, the request for the record, the index to the record of appeal, the memorandum of appeal and the photographs.'),
 ('Jurat', 'SWORN by me the said {{deponent}} at {{jurat place}} this {{jurat date}}.\n\n____________________________\nDEPONENT\n\nBEFORE ME:\n____________________________\nCOMMISSIONER FOR OATHS\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Complete only upon an actual oath before an authorised officer.'),
 ('Summary of evidence', CAPTION_TEMPLATE + 'SUMMARY OF EVIDENCE\n\nThe Applicant shall adduce evidence to show that there is a serious and imminent threat of execution of the judgment and decree, that the appeal raises serious questions of law and fact with a high likelihood of success, and that the appeal would be rendered nugatory unless execution is stayed.\n\nWITNESSES\nEvidence by affidavit.\n\nLIST OF DOCUMENTS\nAs annexed to the affidavit, and any other documents with the leave of Court.\n\nLIST OF AUTHORITIES\n1. The Constitution of the Republic of Uganda, 1995.\n2. The Civil Procedure Act.\n3. The Civil Procedure Rules.\n4. The Judicature (Court of Appeal) Rules.\n5. Any other authorities as may be relied upon by leave of Court.\n\nDATED at {{place and date}}.\n\n____________________________\nCOUNSEL FOR THE APPLICANT', 'State the evidence, witnesses, documents and authorities relied upon.')]

CAPTION = '''THE REPUBLIC OF UGANDA
IN THE COURT OF APPEAL OF UGANDA AT KAMPALA
CIVIL APPLICATION NO. [NUMBER] OF 2026
(ARISING FROM CIVIL APPEAL NO. [NUMBER] OF 2023)
(ARISING FROM HIGH COURT CIVIL SUIT NO. [NUMBER] OF 2007)

AAAA ........................................... APPLICANT
VERSUS
1. BBBB SUB-COUNTY LOCAL GOVERNMENT
2. CCCC
3. DDDD
4. EEEE
5. FFFF
6. GGGG
7. HHHH
8. IIII MINISTRIES .................................. RESPONDENTS

'''
EXAMPLE = [
 ('Motion caption', CAPTION + 'NOTICE OF MOTION\n(Under Rules 2(2), 6(2)(b), 43(1) and 44(1) of the Judicature (Court of Appeal) Rules, S.I. 13-10)'),
 ('Orders sought', '''TAKE NOTICE that this Honourable Court shall be moved on the [day] of [month], 2026 at [time] o'clock in the forenoon/afternoon or soon thereafter as counsel for the Applicant can be heard on an application for orders that:

(a) Execution of the judgment and decree of the High Court in Civil Suit No. [NUMBER] of 2007 be stayed pending the hearing and determination of Civil Appeal No. [NUMBER] of 2023, which is pending before this Honourable Court.
(b) The costs of and incidental to this application be provided for.'''),
 ('Grounds', '''TAKE FURTHER NOTICE that the grounds of this application are set out in the affidavit of AAAA, the Applicant herein, which shall be read and relied upon at the hearing, but briefly the grounds are that:

(a) The Applicant was the unsuccessful party in Civil Suit No. [NUMBER] of 2007, in which judgment was entered in favour of the Respondents.
(b) The Applicant, being dissatisfied with the judgment of the High Court in Civil Suit No. [NUMBER] of 2007, filed a notice of appeal and a letter requesting for the record of proceedings, and thereafter filed Civil Appeal No. [NUMBER] of 2023 in the Court of Appeal of Uganda against the said judgment, which appeal is pending determination.
(c) There is a serious and imminent threat of execution, as the Respondents have already started the process of execution by selling part of the suit land, and the erection of permanent structures on it is ongoing.
(d) This application has been brought without unreasonable delay.
(e) The Applicant's appeal will be rendered nugatory if this application is not granted.
(f) The appeal raises serious questions of law and fact and has a high likelihood of success.
(g) It is necessary to stay execution and maintain the status quo until the appeal is disposed of, and it is in the interest of justice that this application be allowed.'''),
 ('Date and issue', '''DATED at [place] this [day] of [month], 2026.

____________________________
COUNSEL FOR THE APPLICANT

LODGED in the Registry of this Court this [day] of [month], 2026.

____________________________
REGISTRAR

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]'''),
 ('Affidavit caption', CAPTION + 'AFFIDAVIT IN SUPPORT OF APPLICATION'),
 ('Affidavit', '''I, AAAA, care of MMMM Advocates, [address withheld] do solemnly swear and state as follows:

1. THAT I am an adult Ugandan of sound mind and the Applicant herein, I am conversant with the facts of this matter and I swear this affidavit in that capacity.

2. THAT I was the unsuccessful party in Civil Suit No. [NUMBER] of 2007, wherein judgment was entered in favour of the Respondents. (A copy of the judgment is attached and marked Annexure A.)

3. THAT, being dissatisfied with the judgment of the High Court in Civil Suit No. [NUMBER] of 2007, I filed a notice of appeal and a letter requesting for the record of proceedings. (Copies of the notice of appeal and the letter requesting for the record of proceedings are attached and marked Annexures B and C, respectively.)

4. THAT I thereafter filed Civil Appeal No. [NUMBER] of 2023 in this Honourable Court against the said judgment, and the appeal is still pending determination. (Copies of the index to the record of appeal and the memorandum of appeal are attached and marked Annexures D and E, respectively.)

5. THAT there is a serious and imminent threat of execution, as the Respondents have already started the process of execution by selling part of the suit land, and the erection of permanent structures on it is ongoing.

6. THAT on the [day] of [month], 2026, I received a call from a relative informing me that a plot of land forming part of the suit land had been sold by the 1st Respondent.

7. THAT I visited the said plot and found that building materials, namely sand, bricks and stones, had already been ferried onto it in preparation for construction works. (Photographs showing the same are attached and collectively marked Annexure F.)

8. THAT I visited the suit land again on the [day] of [month], 2026 and found that construction of a building had already started under the supervision of one Engineer [name withheld]. (Photographs showing the ongoing construction works on the suit land are attached and collectively marked Annexure G.)

9. THAT I informed Engineer [name withheld] and the persons carrying out the construction works that the land is the subject of litigation and that there is a pending appeal before this Honourable Court which is yet to determine the rights of the parties over it.

10. THAT they informed me that the 1st Respondent had already cleared them to begin construction works and that nothing was going to stop them.

11. THAT I have brought this application without unreasonable delay, immediately after learning of the sale of part of the suit land and the commencement of construction on it.

12. THAT my appeal will be rendered nugatory if this application is not granted.

13. THAT my appeal raises serious questions of law and fact, as set out in the memorandum of appeal, and has a high likelihood of success.

14. THAT I have been advised by my lawyers MMMM Advocates, which advice I verily believe to be true, that it is necessary to stay execution and maintain the status quo until the appeal is disposed of.

15. THAT I have been advised by my lawyers, which advice I verily believe to be true, that the above grounds warrant the grant of an order for stay of execution by this Honourable Court.

16. THAT I have been further advised by my lawyers, which advice I verily believe to be true, that I shall suffer substantial loss if this application is not granted, and that my appeal will be rendered nugatory.

17. THAT it is in the interest of justice that this application be allowed.

18. THAT I swear this affidavit in support of the application for stay of execution of the judgment and decree in Civil Suit No. [NUMBER] of 2007 pending the determination of Civil Appeal No. [NUMBER] of 2023 in this Honourable Court.

19. THAT whatever is stated herein-above is true and correct to the best of my knowledge and belief, save where the source of information has been disclosed.'''),
 ('Jurat', '''SWORN by me the said AAAA at [place] this [day] of [month], 2026.

____________________________
DEPONENT

BEFORE ME:
____________________________
COMMISSIONER FOR OATHS

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]'''),
 ('Summary of evidence', '''SUMMARY OF EVIDENCE

The Applicant shall adduce evidence to show that there is a serious and imminent threat of execution of the judgment and decree, that the appeal raises serious questions of law and fact with a high likelihood of success, and that the appeal would be rendered nugatory unless execution is stayed.

WITNESSES
1. Evidence by affidavit.
2. Any other witness with the leave of Court.

LIST OF DOCUMENTS
1. As annexed to the affidavit.
2. Any other documents with the leave of Court.

LIST OF AUTHORITIES
1. The Constitution of the Republic of Uganda, 1995.
2. The Civil Procedure Act.
3. The Civil Procedure Rules.
4. The Judicature (Court of Appeal) Rules.
5. Any other authorities as may be relied upon by leave of Court.

DATED at [place] this [day] of [month], 2026.

____________________________
COUNSEL FOR THE APPLICANT''')]
