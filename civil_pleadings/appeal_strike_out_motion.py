"""Notice of motion, affidavit and summary of evidence to strike out a notice of appeal for failure to institute the appeal."""

CAPTION_TEMPLATE = '''THE REPUBLIC OF UGANDA
IN {{court}}
MISCELLANEOUS APPLICATION NO. {{application number}}
(ARISING FROM {{appeal number}})
(ARISING FROM {{underlying appeal number}})

{{applicant}} .................................. APPLICANT
VERSUS
{{respondent}} .................................. RESPONDENT

'''
SECTIONS = [
 ('Motion caption', CAPTION_TEMPLATE + 'NOTICE OF MOTION\n(Under {{procedural basis}})', 'Verify the court, the appeal, the underlying appeal and the procedural basis, including any provision for striking out or treating a notice of appeal as withdrawn.'),
 ('Orders sought', 'TAKE NOTICE that this Honourable Court shall be moved on {{hearing date and time}} or soon thereafter as counsel for the Applicant can be heard on an application for orders that:\n\n1. {{strike out notice of appeal}}.\n2. {{treat as withdrawn}}.\n3. {{costs}}.', 'Identify the notice of appeal and the appeal it gave rise to; state both the strike-out and the costs orders.'),
 ('Grounds', 'TAKE FURTHER NOTICE that the grounds upon which this application is premised are particularly contained in the affidavit of {{deponent}}, the Applicant herein, which shall be read and relied upon at the hearing, but briefly are that:\n\n1. {{judgment and orders in the applicant\u2019s favour}}.\n2. {{lodging of notice of appeal}}.\n3. {{filing in this court and creation of file}}.\n4. {{failure to request proceedings}}.\n5. {{expiry of time to request proceedings}}.\n6. {{failure to file record and memorandum of appeal}}.\n7. {{expiry of time for memorandum of appeal}}.\n8. {{inordinate delay}}.\n9. {{untenable notice of appeal}}.\n10. {{prejudice to the successful party}}.\n11. {{interest of justice}}.', 'Set out the chronology of the appeal steps not taken; connect the failures to the prescribed timelines and the prejudice to the successful party.'),
 ('Date and issue', 'DATED at {{place and date}}.\n\n____________________________\nCOUNSEL FOR THE APPLICANT\n\nLODGED in the Registry of this Court this {{issue date}}.\n\n____________________________\nREGISTRAR\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Verify issue, notice and service requirements and any joint filing.'),
 ('Summary of evidence', CAPTION_TEMPLATE + 'APPLICANT\u2019S SUMMARY OF EVIDENCE\n\nThe Applicant shall at the hearing of this application lead evidence to show that despite the Respondent lodging the Notice of Appeal, the Respondent has failed to take the requisite essential legal steps within the prescribed time to institute and prosecute the intended appeal, thus rendering the Notice of Appeal untenable and liable to be struck out.\n\nWITNESSES\n1. The Applicant.\n2. Any other with leave of court.\n\nLIST OF DOCUMENTS\n1. As attached to the affidavit in support.\n2. Any other with leave of court.\n\nLIST OF AUTHORITIES\n1. The Judicature Act.\n2. The Evidence Act.\n3. The Judicature (Court of Appeal) Rules.\n4. Any other authorities with leave of court.\n\nDATED at {{place and date}}.\n\n____________________________\nCOUNSEL FOR THE APPLICANT', 'Match the motion and the affidavit; keep lists accurate and modest.'),
 ('Affidavit caption', CAPTION_TEMPLATE + 'AFFIDAVIT IN SUPPORT OF THE APPLICATION TO STRIKE OUT THE NOTICE OF APPEAL', 'Match the motion, the appeal and the underlying appeal.'),
 ('Affidavit', 'I, {{deponent}} care of {{service address}} do solemnly swear and state as follows:\n\n1. THAT {{capacity}}.\n\n2. THAT {{judgment and orders}}.\n\n3. THAT {{lodging of notice of appeal}}. {{notice of appeal annexure}}\n\n4. THAT {{electronic filing and appeal file}}. {{evidence of filing}}\n\n5. THAT {{advice on service of request for proceedings}}.\n\n6. THAT {{failure to request proceedings}}.\n\n7. THAT {{advice on computation of time}}.\n\n8. THAT {{advice on valid institution of appeal}}.\n\n9. THAT {{failure to file memorandum and record of appeal}}.\n\n10. THAT {{neglect demonstrates lack of interest}}.\n\n11. THAT {{advice on filing via electronic system does not dispense with appeal steps}}.\n\n12. THAT {{no extension of time sought}}.\n\n13. THAT {{advice on failure within prescribed time}}.\n\n14. THAT {{continued existence prejudicial}}.\n\n15. THAT {{inordinate and unjustified delay}}.\n\n16. THAT {{notice of appeal liable to be treated as withdrawn}}.\n\n17. THAT {{court has power to strike out}}.\n\n18. THAT {{interest of finality}}.\n\n19. THAT {{swears for strike out}}.\n\n20. THAT {{truth and sources}}.', 'Verify the judgment, the appeal steps, the statutory timelines and the annexures; attach the notice of appeal and any correspondence; distinguish knowledge from advice of counsel.'),
 ('Jurat', 'SWORN / AFFIRMED by {{deponent}} at {{jurat place}} this {{jurat date}}.\n\n____________________________\nDEPONENT\n\nBEFORE ME:\n____________________________\nCOMMISSIONER FOR OATHS\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Complete only upon an actual oath or affirmation before an authorised officer.')]

CAPTION = '''THE REPUBLIC OF UGANDA
IN THE COURT OF APPEAL OF UGANDA AT KAMPALA
MISCELLANEOUS APPLICATION NO. [NUMBER] OF 2026
(ARISING FROM CIVIL APPEAL NO. [NUMBER] OF 2025)
(ARISING FROM HIGH COURT CIVIL APPEAL NO. [NUMBER] OF 2022)

AAAA ........................................... APPLICANT
VERSUS
BBBB ........................................... RESPONDENT

'''
EXAMPLE = [
 ('Motion caption', CAPTION + 'NOTICE OF MOTION\n(Under Rules 82, 84(a), 43(1) and (2) and 2(2) of the Judicature (Court of Appeal) Rules, S.I. 13-10)'),
 ('Orders sought', '''TAKE NOTICE that this Honourable Court will be moved on the [day] of [month], 2026 at [time] o'clock in the forenoon or soon thereafter as Counsel for the Applicant can be heard on an application for orders that:

1. The notice of appeal filed in this Honourable Court by the Respondent against High Court Civil Appeal No. [NUMBER] of 2022 in Civil Appeal No. [NUMBER] of 2025 of this Honourable Court be struck out.
2. The Respondent be declared to have withdrawn his notice of appeal.
3. The costs of this application and of the appeal be granted to the Applicant.'''),
 ('Grounds', '''TAKE FURTHER NOTICE that the grounds upon which this application is premised are particularly contained in the affidavit in support of AAAA, the Applicant herein, which shall be read and relied upon at the hearing, but briefly are that:

1. On the [day] of [month], 2025, judgment and orders were delivered in the High Court in the Applicant\u2019s favour against which the Respondent indicated his intention to appeal.
2. On the [day] of [month], 2025, the Respondent lodged a notice of appeal in the High Court, indicating an intention to appeal against the said judgment and orders.
3. On the [day] of [month], 2025, the Respondent filed the said notice of appeal in this Honourable Court through the ECCMIS, upon which Civil Appeal No. [NUMBER] of 2025 was created.
4. The Respondent has to date neither filed in Court nor served upon the Applicant a letter requesting the certified court proceedings and judgment in the underlying High Court appeal.
5. The time to file in Court and to serve upon the Applicant the said letter, as prescribed by law, expired.
6. The Respondent has to date never filed in this Honourable Court nor served upon the Applicant the record of appeal and a memorandum of appeal.
7. The time for filing the memorandum of appeal, as prescribed by law, has expired.
8. The Respondent is guilty of inordinate delay in taking the essential legal steps necessary to prosecute the intended appeal.
9. The Respondent\u2019s failure to take the requisite essential legal steps within the prescribed time renders the notice of appeal untenable and/or incompetent and liable to be struck out.
10. The Respondent\u2019s conduct is prejudicial to the Applicant, the successful party, who is being deprived of enjoying the fruits of the judgment.
11. It is in the interest of justice that the Respondent\u2019s notice of appeal and/or Civil Appeal No. [NUMBER] of 2025 be struck out with costs to the Applicant.'''),
 ('Date and issue', '''DATED at [place] this [day] of [month], 2026.

____________________________
COUNSEL FOR THE APPLICANT

LODGED in the Registry of this Court this [day] of [month], 2026.

____________________________
REGISTRAR

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]'''),
 ('Summary of evidence', '''APPLICANT\u2019S SUMMARY OF EVIDENCE

The Applicant shall at the hearing of this application lead evidence to show that despite the Respondent lodging the Notice of Appeal, the Respondent has failed to take the requisite essential legal steps within the prescribed time to prosecute the intended appeal, thus rendering it untenable and liable to be struck out.

APPLICANT\u2019S LIST OF WITNESSES
1. The Applicant.
2. Any other with leave of court.

LIST OF DOCUMENTS
1. As attached to the affidavit in support.
2. Any other with leave of court.

LIST OF AUTHORITIES
1. The Judicature Act.
2. The Evidence Act.
3. The Judicature (Court of Appeal) Rules, S.I. 13-10.
4. Any other authorities with leave of court.

DATED at [place] this [day] of [month], 2026.

____________________________
COUNSEL FOR THE APPLICANT'''),
 ('Affidavit caption', CAPTION + 'AFFIDAVIT IN SUPPORT OF THE APPLICATION TO STRIKE OUT THE NOTICE OF APPEAL'),
 ('Affidavit', '''I, AAAA, care of MMMM Advocates, [address withheld], do affirm and state as follows:

1. THAT I am an adult Ugandan of sound mind, the Applicant herein, competent of the facts of this matter and to swear this affidavit in support of my application.

2. THAT on the [day] of [month], 2025, the High Court delivered judgment and orders in the underlying appeal in my favour.

3. THAT on the [day] of [month], 2025, the Respondent being dissatisfied with the judgment, lodged a notice of appeal in the High Court, indicating his intention to appeal against the decision. (A copy of the said notice of appeal is attached hereto and marked Annexure A.)

4. THAT subsequently, on the [day] of [month], 2025, the Respondent electronically filed the said notice of appeal in this Honourable Court through the ECCMIS, upon which Civil Appeal No. [NUMBER] of 2025 of this Honourable Court was created.

5. THAT I am advised by my lawyers, which advice I believe to be true, that as a party to the intended appeal I ought to have been served by the Respondent or his counsel with a copy of the letter to the Registrar requesting for the record of proceedings if the Respondent had an intention of relying on it.

6. THAT the Respondent neither served upon me nor my lawyers the said letter, nor did he file it in the High Court or on the ECCMIS of this Honourable Court, and I am further advised that the time for its filing and service prescribed by law expired.

7. THAT I am further advised by my lawyers, which advice I believe to be true, that the Respondent, by reason of the failure to file and serve the said letter, does not benefit from exclusion of the time of preparation of the court proceedings in the computation of time for filing the memorandum of appeal.

8. THAT I am advised by my lawyers that an appeal is validly instituted when a memorandum of appeal, a record of appeal, proof of payment of the prescribed fees and security for costs are formally lodged within the prescribed period from the date the notice of appeal is filed.

9. THAT notwithstanding the lodging and subsequent filing of the notice of appeal, the Respondent has to date failed to lodge a memorandum of appeal in respect of the intended appeal, and the period in which he was required to do so has since expired.

10. THAT neglect by the Respondent to take the requisite steps to institute the intended appeal demonstrates lack of interest in prosecuting the appeal.

11. THAT I am advised by my lawyers, which advice I verily believe to be true, that the mere creation of an electronic court file of the intended appeal upon uploading of a notice of appeal does not dispense with the requirement to take the subsequent essential steps, that is, filing the memorandum of appeal and record of appeal necessary to institute an appeal.

12. THAT the Respondent has never sought leave of this Honourable Court to extend the time within which to file a memorandum of appeal, nor am I aware of any existing order in that regard issued by this Court.

13. THAT I am further advised by my lawyers, which advice I verily believe to be true, that the Respondent consequently failed to take the essential steps necessary for the institution and prosecution of the intended appeal within the prescribed statutory time.

14. THAT the continued existence of the notice of appeal and/or Civil Appeal No. [NUMBER] of 2025 on the court record, where the Respondent has failed to take the requisite steps to institute the appeal, is prejudicial to me as the successful party in the matter before the High Court, as it has deprived me of enjoying the fruits of my judgment.

15. THAT the Respondent is guilty of inordinate and unjustified delay, and unless the notice of appeal is struck out, the Respondent will continue to keep my rights and the judgment of the High Court in a state of uncertainty.

16. THAT I am further advised by my lawyers that by reason of the Respondent\u2019s failure to institute the appeal within the prescribed period, the notice of appeal is liable to be treated as withdrawn.

17. THAT I am advised by my lawyers, which advice I verily believe to be true, that this Court has the power to strike out the notice of appeal for failure by the Respondent to take the essential steps to file and prosecute the intended appeal.

18. THAT it is just, fair and in the interest of finality of litigation that the Respondent\u2019s notice of appeal is struck out and that this Honourable Court makes such consequential orders as may be deemed fit.

19. THAT I swear this affidavit in support of my application seeking orders that the notice of appeal lodged by the Respondent in Civil Appeal No. [NUMBER] of 2025 be struck out.

20. THAT whatever is stated hereinabove is true and correct to the best of my knowledge and belief, save where otherwise stated to be based on information and/or legal advice, which information and advice I verily believe to be true.'''),
 ('Jurat', '''SWORN / AFFIRMED by me the said AAAA at [place] this [day] of [month], 2026.

____________________________
DEPONENT

BEFORE ME:
____________________________
COMMISSIONER FOR OATHS

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]''')]
