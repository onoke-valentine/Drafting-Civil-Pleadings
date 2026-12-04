"""Judgment creditor’s written submissions in opposition to an application for stay of execution pending appeal."""

CAPTION_TEMPLATE = '''THE REPUBLIC OF UGANDA
IN THE {{court}} AT {{station}}
{{application kind}} NO. {{application number}} OF {{year}}
(ARISING FROM {{execution reference}})
(ARISING FROM {{appeal reference}})
(ARISING FROM {{suit reference}})

{{applicant}} ............................ APPLICANT
=VERSUS=
{{respondent}} ............................ RESPONDENT

'''
SECTIONS = [
 ('Caption', CAPTION_TEMPLATE + '''THE RESPONDENT'S SUBMISSIONS IN OPPOSITION TO THE APPLICATION FOR STAY OF EXECUTION PENDING APPEAL''', 'Verify the court, station, application number and the chain of references (execution application, appeal and underlying suit) exactly as they appear in the application and the record; the submissions must answer the actual application before the court.'),
 ('Introduction and position', '''Your Worship, these are the Respondent's submissions in opposition to the Applicant's application for a stay of execution of the decree in {{suit reference}} pending the hearing and disposal of {{appeal reference}}.

The Respondent opposes the application on the grounds contained in the affidavit in reply sworn on {{reply affidavit date}}, and briefly states that the application is incompetent, misconceived and an abuse of court process. Before submitting on the merits, the Respondent asks the court to note that the Applicant failed to comply with the mandatory procedural requirements governing appeals. The application should be dismissed with costs.''', 'State the position at the outset; refer only to material actually filed; do not overstate the record or misdescribe the application.'),
 ('The appeal was filed out of time', '''These submissions address first the threshold point that the appeal itself was not properly entered, and is therefore not a pending appeal for the purpose of a stay.

Section 79 of the Civil Procedure Act provides that, except as otherwise specifically provided in any other law, every appeal shall be entered within thirty days of the date of the decree or order of the court.

Order 43 rule 1 of the Civil Procedure Rules provides that every appeal to the High Court shall be preferred in the form of a memorandum signed by the appellant or his or her advocate and presented to the court or to such officer as it shall appoint for that purpose.

In Acaye Jenesio v Abeditho Ventherina, High Court Civil Appeal No. 0006 of 2017, it was held that a notice of appeal does not initiate an appeal from a Magistrates' Court to the High Court, and that an appellant who does not file a memorandum of appeal within the prescribed time has failed to appeal.

It is submitted that:

1. An appeal from a Magistrates' Court to the High Court is not initiated by a notice of appeal.

2. The memorandum of appeal in {{appeal reference}} was filed outside the thirty days prescribed by section 79 of the Civil Procedure Act.

3. The Applicant therefore cannot show a properly instituted pending appeal, and the application for a stay must fail at the threshold.''', 'Verify dates against the court file and the appeal record; compute the statutory period on the actual dates and any exclusion under section 79(2) of the Act; check the current standing of every citation before relying on it.'),
 ('Non-service of the record-request letter and appeal papers', '''Secondly, the letter requesting the record of proceedings and the memorandum of appeal were not served on the Respondent.

Order 49 rule 2 of the Civil Procedure Rules provides that all orders, notices and documents required by the Act to be given to or served on any person shall be served in the manner provided for the service of summons.

Order 5 rule 19(2) of the Civil Procedure Rules provides that service of summons shall be effected within twenty-one days from the date of issue, except that the time may be extended by the court on an application made within fifteen days after the expiration of the twenty-one days showing sufficient reason.

Section 79(2) of the Civil Procedure Act provides that, in computing the period of limitation prescribed by this section, the time taken by the court or the registrar in making a copy of the decree or order appealed against and of the proceedings upon which it is founded shall be excluded.

Order 43 rule 10 of the Civil Procedure Rules sets out the procedure once an appellant files a memorandum of appeal, and Order 43 rule 10(3) entitles a party to apply in writing to the court from whose decree the appeal is preferred specifying any paper of court of which copies are required to be made.

Order 43 rule 3 of the Civil Procedure Rules is synonymous with rule 83(2) of the Judicature (Court of Appeal) Rules, which provides that where an application for a copy of the proceedings is made within thirty days after the date of the decision against which it is desired to appeal, the time taken by the registrar to prepare and deliver the copy is excluded in computing the time within which to institute the appeal.

It is submitted that:

1. It is not mandatory for an appellant to ask the court to prepare a record of proceedings.

2. If an appellant chooses to write to the court requesting the record, the letter must also be served on the respondent for the appellant to take the benefit of the exclusion.

3. The Applicant never served the letter requesting the record on the Respondent within the time prescribed by law.

4. The request letter does not appear on the record management system, although the notice of appeal filed on the same date does appear on the system.

5. The Applicant cannot therefore take the benefit of any exclusion of time for the preparation of the record.''', 'Verify the service history on the file and the entries on the record management system; the exclusion for preparation time is available only to a party who complied with the request procedure and served it; do not assert non-service against a record that shows service.'),
 ('Stay conditions are not satisfied', '''WITHOUT PREJUDICE to the foregoing, and addressing the merits, the application does not satisfy the conditions for a stay of execution pending appeal.

Order 43 rule 1 of the Civil Procedure Rules provides that an appeal shall not operate as a stay of execution.

Order 43 rule 4(3) of the Civil Procedure Rules provides that no order for stay of execution shall be made unless the court is satisfied that:

(a) substantial loss may result to the party applying for the stay unless the order is made;

(b) the application has been made without unreasonable delay; and

(c) security has been given by the applicant for the due performance of the decree or order as may ultimately be binding on him or her.

In Umeme Limited v Rurihona Elisam, High Court Miscellaneous Application No. 70 of 2021, following Lawrence Musiitwa v Eunice Busingye, Supreme Court Civil Application No. 18 of 1990, the conditions for the grant of a stay of execution pending appeal were restated as including:

1. that the applicant has lodged an appeal which is pending hearing;

2. that the application was made without unreasonable delay;

3. that the applicant is prepared to give security for the due performance of the decree; and

4. that the power to grant or refuse a stay is discretionary.''', 'Verify the current text of the rules and the standing of the cited decisions; the conditions are conjunctive; if the decretal sum or security is to be paid into court as a condition of any stay, say so expressly rather than accept an open-ended stay.'),
 ('Balance of convenience and fruits of judgment', '''Applying those conditions to the present facts:

1. There is a purported pending appeal, but it has no likelihood of success, having been filed out of time and never served on the Respondent.

2. The Applicant is guilty of inordinate delay; the memorandum of appeal was filed outside the prescribed time, and the application was made long after judgment was delivered on {{judgment date}}.

3. The Applicant has not deposited, or shown willingness to deposit, security for costs for the appeal, and has not demonstrated any substantial loss beyond the ordinary consequences of execution.

4. The balance of convenience favours the Respondent, who has been held entitled to the decretal sum of UGX {{decretal sum}}/= and has waited {{delay period}} since suit to realise the fruits of the judgment.

5. The application, and the successive related applications brought by the Applicant, are designed to frustrate the Respondent from benefiting from the fruits of the judgment, which is an abuse of court process.

6. It is in the interests of justice that execution in {{execution reference}} proceeds.''', 'Tie each submission to a paragraph of the application, the affidavit in reply or an annexure; give the delay in dates; do not allege frustration without pointing to the applications relied on; state the decretal sum exactly as recorded in the decree.'),
 ('Prayer', '''The Respondent humbly prays that this Honourable Court be pleased to:

(a) find that an appeal from a Magistrates' Court to the High Court is initiated by the memorandum of appeal, and that the memorandum in {{appeal reference}} was filed outside the thirty days required by law;

(b) find that the application is incompetent, misconceived and an abuse of court process, and dismiss it with costs; and

(c) order that execution in {{execution reference}} proceeds.

We so pray.''', 'Match the prayers to the orders actually available on the application; do not pray for relief the court cannot grant on the materials before it; costs follow the event unless the court otherwise directs.'),
 ('Dated and signature', '''DATED at {{place}} this {{day}} day of {{month}}, {{year}}.

____________________________
COUNSEL FOR THE RESPONDENT

DRAWN AND FILED BY:
{{filing details}}''', 'Date on the day of filing; the signature block must match the advocate on the record; verify the address for service and the written instructions before filing.')]

CAPTION = '''THE REPUBLIC OF UGANDA
IN THE CHIEF MAGISTRATE'S COURT OF [STATION] AT [PLACE]
MISCELLANEOUS APPLICATION NO. [NUMBER] OF 20[YEAR]
(ARISING FROM EXECUTION MISC. APPLICATION NO. [NUMBER] OF 20[YEAR])
(ARISING FROM CIVIL APPEAL NO. [NUMBER] OF 20[YEAR])
(ARISING FROM CIVIL SUIT NO. [NUMBER] OF 20[YEAR])

AAAA .................................... APPLICANT
=VERSUS=
BBBB ................................... RESPONDENT

'''
EXAMPLE = [
 ('Caption', CAPTION + '''THE RESPONDENT'S SUBMISSIONS IN OPPOSITION TO THE APPLICATION FOR STAY OF EXECUTION PENDING APPEAL'''),
 ('Introduction and position', '''Your Worship, these are the Respondent's submissions in opposition to the Applicant's application for a stay of execution of the decree in CIVIL SUIT NO. [NUMBER] OF 20[YEAR] pending the hearing and disposal of CIVIL APPEAL NO. [NUMBER] OF 20[YEAR].

The Respondent opposes the application on the grounds contained in the affidavit in reply sworn on [day] [month] 20[year], and briefly states that the application is incompetent, misconceived and an abuse of court process. Before submitting on the merits, the Respondent asks the court to note that the Applicant failed to comply with the mandatory procedural requirements governing appeals. The application should be dismissed with costs.'''),
 ('The appeal was filed out of time', '''These submissions address first the threshold point that the appeal itself was not properly entered, and is therefore not a pending appeal for the purpose of a stay.

Section 79 of the Civil Procedure Act provides that, except as otherwise specifically provided in any other law, every appeal shall be entered within thirty days of the date of the decree or order of the court.

Order 43 rule 1 of the Civil Procedure Rules provides that every appeal to the High Court shall be preferred in the form of a memorandum signed by the appellant or his or her advocate and presented to the court or to such officer as it shall appoint for that purpose.

In Acaye Jenesio v Abeditho Ventherina, High Court Civil Appeal No. 0006 of 2017, it was held that a notice of appeal does not initiate an appeal from a Magistrates' Court to the High Court, and that an appellant who does not file a memorandum of appeal within the prescribed time has failed to appeal.

It is submitted that:

1. An appeal from a Magistrates' Court to the High Court is not initiated by a notice of appeal.

2. The memorandum of appeal in CIVIL APPEAL NO. [NUMBER] OF 20[YEAR] was filed outside the thirty days prescribed by section 79 of the Civil Procedure Act.

3. The Applicant therefore cannot show a properly instituted pending appeal, and the application for a stay must fail at the threshold.'''),
 ('Non-service of the record-request letter and appeal papers', '''Secondly, the letter requesting the record of proceedings and the memorandum of appeal were not served on the Respondent.

Order 49 rule 2 of the Civil Procedure Rules provides that all orders, notices and documents required by the Act to be given to or served on any person shall be served in the manner provided for the service of summons.

Order 5 rule 19(2) of the Civil Procedure Rules provides that service of summons shall be effected within twenty-one days from the date of issue, except that the time may be extended by the court on an application made within fifteen days after the expiration of the twenty-one days showing sufficient reason.

Section 79(2) of the Civil Procedure Act provides that, in computing the period of limitation prescribed by this section, the time taken by the court or the registrar in making a copy of the decree or order appealed against and of the proceedings upon which it is founded shall be excluded.

Order 43 rule 10 of the Civil Procedure Rules sets out the procedure once an appellant files a memorandum of appeal, and Order 43 rule 10(3) entitles a party to apply in writing to the court from whose decree the appeal is preferred specifying any paper of court of which copies are required to be made.

Order 43 rule 3 of the Civil Procedure Rules is synonymous with rule 83(2) of the Judicature (Court of Appeal) Rules, which provides that where an application for a copy of the proceedings is made within thirty days after the date of the decision against which it is desired to appeal, the time taken by the registrar to prepare and deliver the copy is excluded in computing the time within which to institute the appeal.

It is submitted that:

1. It is not mandatory for an appellant to ask the court to prepare a record of proceedings.

2. If an appellant chooses to write to the court requesting the record, the letter must also be served on the respondent for the appellant to take the benefit of the exclusion.

3. The Applicant never served the letter requesting the record on the Respondent within the time prescribed by law.

4. The request letter does not appear on the record management system, although the notice of appeal filed on the same date does appear on the system.

5. The Applicant cannot therefore take the benefit of any exclusion of time for the preparation of the record.'''),
 ('Stay conditions are not satisfied', '''WITHOUT PREJUDICE to the foregoing, and addressing the merits, the application does not satisfy the conditions for a stay of execution pending appeal.

Order 43 rule 1 of the Civil Procedure Rules provides that an appeal shall not operate as a stay of execution.

Order 43 rule 4(3) of the Civil Procedure Rules provides that no order for stay of execution shall be made unless the court is satisfied that:

(a) substantial loss may result to the party applying for the stay unless the order is made;

(b) the application has been made without unreasonable delay; and

(c) security has been given by the applicant for the due performance of the decree or order as may ultimately be binding on him or her.

In Umeme Limited v Rurihona Elisam, High Court Miscellaneous Application No. 70 of 2021, following Lawrence Musiitwa v Eunice Busingye, Supreme Court Civil Application No. 18 of 1990, the conditions for the grant of a stay of execution pending appeal were restated as including:

1. that the applicant has lodged an appeal which is pending hearing;

2. that the application was made without unreasonable delay;

3. that the applicant is prepared to give security for the due performance of the decree; and

4. that the power to grant or refuse a stay is discretionary.'''),
 ('Balance of convenience and fruits of judgment', '''Applying those conditions to the present facts:

1. There is a purported pending appeal, but it has no likelihood of success, having been filed out of time and never served on the Respondent.

2. The Applicant is guilty of inordinate delay; the memorandum of appeal was filed outside the prescribed time, and the application was made long after judgment was delivered on [day] [month] 20[year].

3. The Applicant has not deposited, or shown willingness to deposit, security for costs for the appeal, and has not demonstrated any substantial loss beyond the ordinary consequences of execution.

4. The balance of convenience favours the Respondent, who has been held entitled to the decretal sum of UGX [amount]/= and has waited [period] since suit to realise the fruits of the judgment.

5. The application, and the successive related applications brought by the Applicant, are designed to frustrate the Respondent from benefiting from the fruits of the judgment, which is an abuse of court process.

6. It is in the interests of justice that execution in EXECUTION MISC. APPLICATION NO. [NUMBER] OF 20[YEAR] proceeds.'''),
 ('Prayer', '''The Respondent humbly prays that this Honourable Court be pleased to:

(a) find that an appeal from a Magistrates' Court to the High Court is initiated by the memorandum of appeal, and that the memorandum in CIVIL APPEAL NO. [NUMBER] OF 20[YEAR] was filed outside the thirty days required by law;

(b) find that the application is incompetent, misconceived and an abuse of court process, and dismiss it with costs; and

(c) order that execution in EXECUTION MISC. APPLICATION NO. [NUMBER] OF 20[YEAR] proceeds.

We so pray.'''),
 ('Dated and signature', '''DATED at [PLACE] this [day] day of [month], 20[year].

____________________________
COUNSEL FOR THE RESPONDENT

DRAWN AND FILED BY:
[FIRM] Advocates, [address withheld]''')]
