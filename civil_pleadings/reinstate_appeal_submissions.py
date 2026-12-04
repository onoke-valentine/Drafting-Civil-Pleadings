"""Respondent's written submissions opposing an application to set aside the dismissal or strike-out of an appeal for non-appearance and to reinstate the appeal."""

CAPTION_TEMPLATE = '''THE REPUBLIC OF UGANDA
IN {{court}}
CIVIL APPLICATION NO. {{application number}}
(ARISING FROM {{appeal number}})

{{applicant}} .................................. APPLICANT
VERSUS
{{respondent}} .................................. RESPONDENT

'''
SECTIONS = [
 ('Caption', CAPTION_TEMPLATE + 'RESPONDENT\u2019S WRITTEN SUBMISSIONS', 'Verify the court, the application, the appeal number and the capacity in which the Respondent appears.'),
 ('Introduction', '''1.1 These submissions are filed by the Respondent in opposition to the application brought under {{procedural basis}} and Section 33 of the Judicature Act, seeking orders that the dismissal of {{appeal number}} for non-attendance be set aside and the appeal reinstated.

1.2 The application is supported by an affidavit of {{applicant deponent}} and {{additional applicant deponent}}. The Respondent deposed an affidavit in reply opposing the application, together with a copy of the affidavit of service effected on {{service details}}.''', 'Identify the procedural basis, both parties\' affidavits and the affidavit of service relied upon; do not plead grounds that are not in the affidavit in reply.'),
 ('Background', '''2.1 The background is as follows. {{background chronology: the appeal litigation history, the proceedings below, the hearing date, the service effected, the dismissal for non-attendance, and the procedural posture of this application}}.

2.2 {{appeal history}}.

2.3 {{service history}}.''', 'Reproduce only deponed facts; annex the affidavit of service, the hearing notice, the acknowledgment by counsel and any ECCMIS correspondence.'),
 ('Issue 1', '''Issue 1: Whether the applicant was prevented by sufficient cause from appearing in court when the appeal was called for hearing.

3.1 The burden lies on the applicant to show that he or she was prevented by sufficient cause from appearing when the appeal was called for hearing. Sufficient cause depends on the circumstances of each case and must relate to the inability or failure to take the particular step in time (the leading authority is Florence Nabatanzi v Noome Einsobedde, Supreme Court Civil Application No. 6 of 1987; verify its current standing and any local circuit authority).

3.2 Sufficient cause is a question of fact and of degree: inability or failure to take the very step in time is what counts, not a general explanation for the conduct of the matter as a whole.

3.3 Service of the hearing notice: {{service analysis}}. Order 3 rule 4 of the Civil Procedure Rules, S.I. 71-1, provides that any process served on the advocate of any party, or left at the office or ordinary residence of the advocate, shall be presumed to be duly communicated and made known to the party whom the advocate represents, and shall be as effectual for that purpose as if the process had been given to or served on the party in person.

3.4 The acknowledgement of the service by {{counsel on record}} in writing, endorsed on the hearing notice or evidenced by the annexed affidavit of service, is conclusive of effective service in the absence of a challenge on that basis.''', 'Apply the sufficient-cause test to the particular step (attendance), not to the case generally; attach the affidavit of service and the acknowledgement; test every claim of non-receipt against the record.'),
 ('Issue 2', '''Issue 2: Whether the applicant changed advocates, and if so, whether the change was notified to this Court and served on the Respondent.

4.1 Rule 24 of the Judicature (Court of Appeal) Rules, S.I. 13-10, provides that where a party to an application or appeal changes his or her advocate, he or she shall, as soon as practicable, lodge with the Registrar notice of the change and shall serve a copy on the other party.

4.2 No such notice was lodged with the Registrar and none was served on the Respondent or his counsel. {{evidence of no change of advocates}}.

4.3 Attendance holding brief by counsel does not confer instructions: instructions rest on the client's act, and a holding brief evidences only a chamber arrangement at a particular date. The record shows no notice of change of advocates, no instruction letter, and no proof of the new counsel acting in the appeal thereafter.

4.4 Even if the correct position were that the counsel in the room had instructions, that does not shift the burden on the applicant to show sufficient cause for non-attendance on the actual hearing date; the applicant must show inability for that date.

4.5 Electronic service: under the Judicature (Electronic Filing, Service and Virtual Proceedings) Rules, 2025 (S.I. 21 of 2025), service through the system is effective where the hearing notice was uploaded on the system addressed to the advocates on record, and {{personal service or acknowledgment}}.''', 'Concede nothing on notice of change of advocates without evidence; read Rule 24 alongside the affirming acceptance requirements; verify the current citation of the 2025 e-filing rules and their application to the appellate courts.'),
 ('Issue 3', '''Issue 3: Whether the application should be granted.

5.1 The applicant neither fixed the appeal for hearing, nor filed conferencing notes, nor filed written submissions over a long period; the Respondent did all those things. The appeal cannot be kept in abeyance without time or limit at the whim of a non-attending party.

5.2 Service was duly effected on the advocate on record, who had lodged the appeal, and the acknowledgement leaves no doubt that the hearing date was known. The applicant has offered no credible excuse for non-attendance on the hearing date.

5.3 The justice of the matter lies in the Respondent, having prosecuted his side to a dismissal for non-appearance, being entitled to the outcome of that dismissal; the application is speculative, vexatious and contrary to the administration of justice.

5.4 The applicant has failed to demonstrate sufficient cause within the meaning of the applicable rule, and the application ought to be dismissed with costs.''', 'Do not exaggerate the appellant\'s failures; tie each point to the record; resist ad hominem attacks on the applicant or counsel; show why dismissal (not adjournment) is the right order.'),
 ('Conclusion and prayer', '''6.1 For the reasons set out above, the Respondent prays that this Honourable Court dismisses the application with costs.

DATED at {{place and date}}.

____________________________
COUNSEL FOR THE RESPONDENT

DRAWN AND FILED BY:
{{filing details}}''', 'Pray for dismissal with costs; do not introduce new grounds; serve and file as directed by current practice.')]

CAPTION = '''THE REPUBLIC OF UGANDA
IN THE COURT OF APPEAL OF UGANDA AT KAMPALA
CIVIL APPLICATION NO. [NUMBER] OF 2026
(ARISING FROM CIVIL APPEAL NO. [NUMBER] OF 2017)

AAAA .................................. APPLICANT
VERSUS
BBBB .................................. RESPONDENT

'''
EXAMPLE = [
 ('Caption', CAPTION + 'RESPONDENT\u2019S WRITTEN SUBMISSIONS'),
 ('Introduction', '''1.1 These submissions are filed by the Respondent in opposition to the application brought under Rules 2(2), 6, 42, 43 and 92 of the Judicature (Court of Appeal) Rules, S.I. 13-10, and Section 33 of the Judicature Act, seeking orders that: (a) the order of this Honourable Court dismissing Civil Appeal No. [NUMBER] of 2017 for non-attendance of the Appellant and his counsel on the [day] of [month], 2026 be set aside; (b) the appeal be reinstated and heard on its merits; and (c) the costs of this application be provided for.

1.2 The application is supported by an affidavit of the Applicant himself and an additional affidavit in support deponed by counsel. The Respondent deponed an affidavit in reply opposing the application, together with an affidavit of service effected on the Applicant's advocate on record, effected by the Court's process server.'''),
 ('Background', '''2.1 The background is as follows. The Applicant was the appellant in Civil Appeal No. [NUMBER] of 2017. The matter was dismissed for want of prosecution on the [day] of [month], 2026 during a regional circuit session, after lingering on the Court's books for years without any steps being taken by the Applicant, whereas the Respondent filed his conferencing notes and awaited hearing.

2.2 The Applicant never fixed the appeal for hearing, never filed conferencing notes and never filed written submissions; he never demonstrated any willingness to prosecute the appeal for [the number] years while the appeal was dormant. The Respondent attended court when the matter was listed and served the notice of hearing on the Applicant's advocate on record, who acknowledged receipt of the notice.

2.3 The Applicant alleges that he had engaged different advocates whose address was not noticed and that service on his advocate on record was of no effect. The Respondent's position is that there was never any change of advocates lodged with the Registrar or served on him, that service on the advocate on record was effective under order 3 rule 4 of the Civil Procedure Rules, and that the Applicant has shown no sufficient cause for non-attendance.'''),
 ('Issue 1', '''Issue 1: Whether the applicant was prevented by sufficient cause from appearing in court when the appeal was called for hearing.

3.1 The burden lies on the Applicant to show that he was prevented by sufficient cause from appearing when the appeal was called for hearing. Sufficient cause depends on the circumstances of each case and must relate to the inability or failure to take the particular step in time (see the leading authority of Florence Nabatanzi v Noome Einsobedde, Supreme Court Civil Application No. 6 of 1987; verify its current standing and any governing circuit authority).

3.2 The question is not whether the Applicant would have liked to attend; it is whether he was unable to, or was prevented from attending. Sufficient cause is not established by a generalized claim that his new advocates were ill or otherwise unavailable.

3.3 Order 3 rule 4 of the Civil Procedure Rules, S.I. 71-1, stipulates that any process served on the advocate of any party, or left at the office or ordinary residence of the advocate, shall be presumed to be duly communicated and made known to the party whom the advocate represents, and shall be as effectual for that purpose as if the process had been given to or served on the party in person.

3.4 Service of the hearing notice was effected on the Applicant's advocate on record, who lodged the appeal, and the acknowledgement of service is evidenced in the affidavit in reply and the annexed affidavit of service. Service having been effected and acknowledged, the Applicant is presumed to have known of the hearing date. Rule 18(1) of the Judicature (Court of Appeal) Rules, S.I. 13-10, provides that service of a document required by the Rules may be effected in the manner directed by the court, or, in default, personally on the person to be served or on any person entitled under rule 23 to appear on his or her behalf.'''),
 ('Issue 2', '''Issue 2: Whether the applicant changed advocates, and if so, whether the change was notified to this Court and served on the Respondent.

4.1 Rule 24 of the Judicature (Court of Appeal) Rules, S.I. 13-10, provides that where a party to an application or appeal changes his or her advocate, he or she shall, as soon as practicable, lodge with the Registrar notice of the change and shall serve a copy of the notice on the other party or each other party appearing in person or separately represented.

4.2 The Applicant alleges that he engaged new advocates to proceed with the appeal. However, there is no record of any change lodged with the Registrar of this Court, and none was served on the Respondent or his counsel. The allegation is unproven.

4.3 The additional affidavit in support, deponed by counsel, does not prove that instructions changed; counsel acknowledges having attended earlier applications holding brief for the advocates on record only, which is consistent with there being no change, and not inconsistent with the principle that instructions rest on the act of the client.

4.4 Under the Judicature (Electronic Filing, Service and Virtual Proceedings) Rules, 2025 (S.I. 21 of 2025), where the matter is filed through the system, service of summons, notices and court documents may be effected electronically through a registered e-mail address, telephone, instant messaging or other electronic communication service approved by the Chief Justice. The hearing notice was also sent to counsel on record through the system and received; the Applicant and his counsel ignored it.'''),
 ('Issue 3', '''Issue 3: Whether the application should be granted.

5.1 The Applicant never fixed the appeal, never filed conferencing notes and never filed written submissions for [the number] years while the appeal was redundant. The Respondent filed his conferencing notes and awaited hearing; he was served at every listing and attended court faithfully.

5.2 Service was effected on the advocate on record, who acknowledged receipt; the hearing date was known; the Applicant neither attended nor tendered any adequate excuse for non-attendance on the day.

5.3 To reinstate an appeal after effective service, acknowledgement of service, and years of inaction by the Applicant against a Respondent who has prosecuted the matter diligently, would defeat the orderly administration of justice and reward neglect.

5.4 The Applicant has failed to demonstrate sufficient cause within the meaning of the applicable rule, and the application ought to be dismissed with costs.'''),
 ('Conclusion and prayer', '''6.1 For the reasons set out above, the Respondent prays that this Honourable Court dismisses this application with costs.

DATED at [place] this [day] of [month], 2026.

____________________________
COUNSEL FOR THE RESPONDENT

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]''')]
