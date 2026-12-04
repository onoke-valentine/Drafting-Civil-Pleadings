"""Written submissions in support of an application for substituted service and extension of time for service."""

CAPTION_TEMPLATE = '''THE REPUBLIC OF UGANDA
IN {{court}}
MISCELLANEOUS APPLICATION NO. {{application number}}
(ARISING FROM {{underlying suit number}})

{{applicant}} .................................. APPLICANT
VERSUS
{{respondent}} .................................. RESPONDENT

'''
SECTIONS = [
 ('Caption', CAPTION_TEMPLATE + 'APPLICANT\u2019S WRITTEN SUBMISSIONS\n(Under {{procedural basis}})', 'Verify the court, division, application number, the underlying suit number and the procedural basis.'),
 ('Introduction', '''This application was filed by chamber summons under {{procedural provisions}}, seeking orders that: {{orders sought}}.

The application is supported by the affidavit of {{deponent}}, the Applicant herein, sworn on {{date of affidavit}}, a copy of which is on record.''', 'State the application, the provisions invoked and the two or three orders sought, mirroring the chamber summons exactly.'),
 ('Background', '''{{background chronology: issue of summons, instruction of the process server, attempts at service, refusal or obstruction by the respondent, lapse of the twenty-one days, advice of the trial court and filing of the application}}.''', 'Reproduce only the chronology actually deponed, with dates and the process server\u2019s attempts particularised.'),
 ('Issues for determination', '''The issues for determination are:

1. Whether the application raises grounds warranting extension of time within which to serve summons in {{underlying suit number}}.
2. Whether the Applicant has proved grounds for an order to serve the summons by substituted service.
3. What remedies are available to the parties?''', 'Frame the issues to mirror the orders sought.'),
 ('The law and submissions on extension of time', '''Service of summons under Order 5 rule 1(1) of the Civil Procedure Rules is to be effected within twenty-one days of issue; time may be extended on application made within fifteen days after expiry, showing sufficient reason. An applicant who fails to serve within the twenty-one days does not ipso facto lose the right to serve, provided the court permits for reasons stated in writing. {{case law on extension of time and its application to the facts}}.

On the evidence, {{evidence for extension}}. The Applicant has therefore proved sufficient reason for the extension of time.''', 'Apply the extension-of-time law strictly: the application must be within fifteen days after expiry of the twenty-one days, and reasons must be sufficient and stated in writing.'),
 ('The law and submissions on substituted service', '''Substituted service is resorted to when personal service is not possible or practicable. Order 5 rule 18 of the Civil Procedure Rules empowers the court to order substituted service where summons cannot be served in the ordinary way, by affixing a copy at a conspicuous place in the court house and at a conspicuous part of the last known place of abode or business of the defendant, or in such other manner as the court thinks fit; substituted service ordered by the court is as effectual as personal service, and the court shall fix a time for appearance as the case may require. Personal service is required only whenever practicable. {{case law on substituted service and its application to the facts}}.

On the evidence, {{evidence for substituted service}}. The Applicant has therefore met the requirements for an order of substituted service by {{proposed mode of substituted service}}.''', 'Apply Order 5 rules 10, 18 and 32; cite decided cases verified against current law; particularise the attempts and resistance by the respondent.'),
 ('Remedies', '''Having argued as above, we pray on behalf of the Applicant for orders that: {{remedies sought}}.

DATED at {{place and date}}.

____________________________
COUNSEL FOR THE APPLICANT

DRAWN AND FILED BY:
{{filing details}}''', 'Pray for fresh summons, extension of time, and substituted service (or such other mode as the court thinks fit), and for costs.')]

CAPTION = '''THE REPUBLIC OF UGANDA
IN THE HIGH COURT OF UGANDA AT KAMPALA
(CIVIL DIVISION)
MISCELLANEOUS APPLICATION NO. [NUMBER] OF 2026
(ARISING FROM CIVIL SUIT NO. [NUMBER] OF 2026)

AAAA ........................................... APPLICANT
VERSUS
BBBB ........................................... RESPONDENT

'''
EXAMPLE = [
 ('Caption', CAPTION + 'APPLICANT\u2019S WRITTEN SUBMISSIONS\n(Under Order 5 rules 1(2), 18 and 32 of the Civil Procedure Rules, S.I. 71-1)'),
 ('Introduction', '''This application was filed by chamber summons under Order 5 rules 1(2), 18 and 32 of the Civil Procedure Rules, S.I. 71-1, seeking orders that: (a) fresh summons be issued and the time within which to serve summons to file a defence in Civil Suit No. [NUMBER] of 2026 be extended; (b) summons be served on the Respondent by substituted service by way of affixing the summons at the court premises and in a local newspaper of wide circulation, or in such other manner as the court may order; and (c) each party bears its costs of the application.

The application is supported by the affidavit of AAAA, the Applicant herein, sworn on the [day] of [month], 2026, a copy of which is on record.'''),
 ('Background', '''The background is as follows. The Applicant filed Civil Suit No. [NUMBER] of 2026 against the Respondent, which is pending determination. This Honourable Court issued summons to file a defence to be served on the Respondent. On the [day] of [month], 2026 the court process server received a copy of the plaint and summons and was instructed to serve the same on the Respondent. The process server called the Respondent on the telephone number registered in the Respondent\u2019s own name to ascertain his physical address for purposes of effecting service. The Respondent sent the call to voicemail at first; on a later call he picked up, was informed of the summons, ended the call shortly thereafter and blocked the process server\u2019s line. The process server then sent a WhatsApp message introducing himself, stated the purpose, and sent a scanned copy of the summons, and asked for the Respondent\u2019s physical address for purposes of service; the Respondent did not reply. Subsequent efforts to trace the Respondent for purposes of service have all been futile, and the summons staled after expiry of the statutory twenty-one days. When the main suit came up for mention, the trial judge advised the Applicant to apply for substituted service and issuance of fresh summons. It is on that background that this application was filed.'''),
 ('Issues for determination', '''The issues for determination are:

1. Whether the application contains grounds warranting extension of time within which to serve summons in Civil Suit No. [NUMBER] of 2026 on the Respondent?
2. Whether the Applicant has proved grounds for an order to serve the summons on the Respondent by substituted service by way of affixing the summons at the court premises and in local newspapers of wide circulation?
3. What remedies are available to the parties?'''),
 ('The law and submissions on extension of time', '''Service of summons under Order 5 rule 1(1) of the Civil Procedure Rules is to be effected within twenty-one days from the date of issue; except that time may be extended on application to the court made within fifteen days after expiry of the twenty-one days showing sufficient reason for the extension. In Rashida Abdul Karim Hanali & Another v Suleiman Adrisi (Miscellaneous Civil Application No. 9 of 2017) [2017] UGHCLD 29, court stated that a plaintiff who fails to serve within the stipulated twenty-one days will not ipso facto lose the right to do so beyond that period, provided the court permits him or her to do so for reasons which it must state in writing. The requirement of a formal application showing sufficient reasons imposes a duty on the court to apply its mind to the reasons advanced for the failure.

In the instant case, the Applicant attempted to serve the Respondent within the statutory period but the Respondent frustrated every attempt by refusing to give his location, blocking the process server\u2019s telephone line and ignoring the WhatsApp message sent to him. The process server\u2019s attempts are evidenced in the affidavit in support. The Applicant has therefore proved existence of sufficient reason for the issuance of fresh summons and the extension of time within which to serve the same on the Respondent.'''),
 ('The law and submissions on substituted service', '''Substituted service is resorted to when personal service is not possible or practicable. Order 5 rule 18 of the Civil Procedure Rules, S.I. 71-1, provides that where the court is satisfied that for any reason the summons cannot be served in the ordinary way, it shall order the summons to be served by affixing a copy of it in some conspicuous place in the court house, and also upon some conspicuous part of the house in which the defendant is known to have last resided or carried on business or personally worked for gain, or in such other manner as the court thinks fit; that substituted service under an order of the court shall be as effectual as if made on the defendant personally; and that where the court makes an order for substituted service, it shall fix such time for appearance of the defendant as the case may require. Personal service is required only whenever it is practicable. In Bitamisi Namuddu v Rwabuganda Godfrey (Supreme Court Civil Appeal No. 016 of 2014), the Supreme Court, citing with approval Geoffrey Gatete & Another v William Kyobe (Supreme Court Civil Appeal No. 7 of 2005), stated that substituted service can be good service because it is lawful; and in Male Mabirizi v Attorney General (Miscellaneous Application No. 918 of 2021) court stated that personal service is only required whenever practicable.

In the instant case, personal service on the Respondent was frustrated by the Respondent himself: he refused to share his physical address, blocked the process server\u2019s telephone line, and did not respond to the WhatsApp message, although it was seen and the summons was sent to him electronically. All attempts to trace the Respondent physically have failed. In the circumstances, the Applicant prays that the court be pleased to grant an order for service of summons on the Respondent by substituted service by way of affixing the same at the court premises and in local newspapers of wide circulation.'''),
 ('Remedies', '''Having argued as above, we pray on behalf of the Applicant for orders that:

(a) Fresh summons be issued and the time within which to serve summons to file a defence in Civil Suit No. [NUMBER] of 2026 on the Respondent be extended.
(b) Summons to file a defence in Civil Suit No. [NUMBER] of 2026 be served on the Respondent by substituted service by way of affixing the summons at the court premises and in local newspapers of wide circulation, or in such other manner as the court may direct.
(c) Each party bears its costs of the application.

We so pray.

DATED at [place] this [day] of [month], 2026.

____________________________
COUNSEL FOR THE APPLICANT

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]''')]
