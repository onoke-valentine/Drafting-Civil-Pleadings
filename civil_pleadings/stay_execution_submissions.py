"""Written submissions in support of an application to stay execution pending appeal."""

CAPTION_TEMPLATE = '''THE REPUBLIC OF UGANDA
IN {{court}}
CIVIL APPLICATION NO. {{application number}}
(ARISING FROM {{prior application number}})
(ARISING FROM {{underlying suit number}})

{{applicants}} .................................. APPLICANTS
VERSUS
{{respondent}} .................................. RESPONDENT

'''
SECTIONS = [
 ('Caption', CAPTION_TEMPLATE + 'WRITTEN SUBMISSIONS IN SUPPORT OF THE APPLICATION FOR STAY OF EXECUTION\nPENDING DETERMINATION OF THE APPEAL\n({{procedural basis}})', 'Verify the court, the application, the prior application and the underlying suit.'),
 ('Representation', '''For the Applicants: {{applicants counsel}}
For the Respondent: {{respondent counsel}}
Filed under: {{filing basis and service}}

THE APPLICANTS SUBMIT AS FOLLOWS:''', 'State who appeared for which party and the basis of filing and service.'),
 ('Introduction', '''1. {{names and capacity of the applicants}} bring this application to stay execution of the orders and judgment in {{underlying suit number}} pending determination of {{appeal number}} before this Honourable Court.

2. The application is supported by the affidavit of {{deponent}}, sworn on {{date of affidavit}}, a copy of which is on record.

3. Briefly, the background is as follows. {{background chronology: suit, judgment, appeal steps, prior stay application, notice of sale}}.''', 'Reproduce only the chronology actually on record; keep dates, file numbers and annexure references accurate.'),
 ('Issue for determination', '4. The single issue for determination by this Honourable Court is whether {{issue for determination}}.', 'State one clear issue mirroring the order sought.'),
 ('Order and procedural requirement for a pending appeal', '''5. Order 43 rule 4(3) of the Civil Procedure Rules, and rule 2(2) of the Judicature (Court of Appeal) Rules, presuppose that an application for stay of execution pending appeal is made after the appeal has been filed. {{pending appeal satisfied}}

6. In the matter of {{prior application and its dismissal}}, {{prior dismissal reason and why it does not bar this application}}.''', 'Show the appeal is properly on foot before this Court and address any prior dismissal on procedural grounds.'),
 ('Grounds for the grant of stay of execution', '''7. In P.K. Sengendo v Busulwa Lawrence & Another, Court of Appeal Civil Application No. 207 of 2014, the Court held that, generally, the courts will deny stay where what was sought to be executed is payment of a sum of money, reason being that money can always be returned; but where the subject matter is property capable of permanent alienation and therefore capable of rendering the appeal nugatory, for example transfer, the court will exercise its discretion in favour of the applicant so as to give benefit to the appeal to be attended to on its merits.

8. {{subject matter is capable of permanent alienation}}.

9. {{serious and imminent threat of execution}}.

10. {{appeal rendered nugatory if granted or refused}}.

11. {{substantial loss and the balance of convenience}}.

12. {{prospects of success of the appeal}}.''', 'Apply the Sengendo principles to the facts; stay discretion is exceptional and must be strictly shown, not merely asserted.'),
 ('Interests of justice', '13. {{interests of justice and length of delay}}.', 'Address the absence of unreasonable delay and any equitable considerations arising from the prior proceedings.'),
 ('Conclusion and prayer', '''14. For the reasons given above, the Applicants submit that they have made out a case for the grant of an order staying execution of the orders and judgment in {{underlying suit number}} pending the determination of {{appeal number}}.

WHEREFORE, the Applicants pray that this Honourable Court be pleased to grant the application staying execution of the orders and judgment in {{underlying suit number}} pending determination of the appeal, and that {{costs prayer}}.

DATED at {{place and date}}.

____________________________
COUNSEL FOR THE APPLICANTS

DRAWN AND FILED BY:
{{filing details}}''', 'Ensure the prayer mirrors the orders in the notice of motion.')]

CAPTION = '''THE REPUBLIC OF UGANDA
IN THE COURT OF APPEAL OF UGANDA AT KAMPALA
CIVIL APPLICATION NO. [NUMBER] OF 2026
(ARISING FROM HCMA NO. [NUMBER] OF 2026)
(ARISING FROM HIGH COURT CIVIL SUIT NO. [NUMBER] OF 2018)

1. AAAA
2. BBBB
3. CCCC
4. DDDD (Administrators of the estate of the late EEEE) ........... APPLICANTS
VERSUS
FFFF LIMITED .................................. RESPONDENT

'''
EXAMPLE = [
 ('Caption', CAPTION + 'WRITTEN SUBMISSIONS IN SUPPORT OF THE APPLICATION FOR STAY OF EXECUTION\nPENDING DETERMINATION OF THE APPEAL\n(Under Rules 2(2), 6(2)(b), 43(1) and 44(1) of the Judicature (Court of Appeal) Rules, S.I. 13-10)'),
 ('Representation', '''For the Applicants: MMMM Advocates
For the Respondent: NNNN Advocates
Filed under: Judicature (Court of Appeal) Rules, S.I. 13-10

THE APPLICANTS SUBMIT AS FOLLOWS:'''),
 ('Introduction', '''1. The Applicants, as administrators of the estate of the late EEEE, bring this application to stay execution of the orders and judgment in High Court Civil Suit No. [NUMBER] of 2018 pending determination of Civil Appeal No. [NUMBER] of 2026 before this Honourable Court.

2. The application is supported by the affidavit of AAAA, the 1st Applicant herein, sworn on the [day] of [month], 2026, a copy of which is on record.

3. Briefly, the background is as follows. The Applicants brought a suit in the High Court seeking, among other orders, declarations that the Respondent's intended sale of the mortgaged property of the estate was illegal and that they do not owe the Respondent the sums claimed. On the [day] of [month], 2026, judgment was delivered in favour of the Respondent. The Applicants filed a notice of appeal and thereafter a memorandum of appeal, and the appeal is pending in this Honourable Court. The Applicants filed an application for stay of execution in the High Court, which was dismissed on grounds that the notice of appeal was not signed, whereas it was signed and duly endorsed. The Respondent has since served the Applicants with a twenty-one (21) day notice of sale of the suit property.'''),
 ('Issue for determination', '4. The single issue for determination by this Honourable Court is whether the Applicants have made out a case for an order staying execution of the orders and judgment in High Court Civil Suit No. [NUMBER] of 2018 pending determination of Civil Appeal No. [NUMBER] of 2026.'),
 ('Order and procedural requirement for a pending appeal', '''5. Order 43 rule 4(3) of the Civil Procedure Rules, together with rule 2(2) of the Judicature (Court of Appeal) Rules, presupposes that an application for stay of execution pending appeal is made after the appeal has been filed. Here, the notice of appeal was filed in the High Court and the memorandum of appeal was filed in this Honourable Court as Civil Appeal No. [NUMBER] of 2026, which appeal is pending determination. The requirement is therefore satisfied.

6. As to the prior dismissal of the High Court application for stay, the trial court held that the notice of appeal on record was not endorsed and not signed. The notice of appeal was in fact signed and filed electronically on the [day] of [month], 2026, as deponed in the affidavit in support. Any lacuna in form has since been cured, and the procedural dismissal of the High Court application is not a bar to this Honourable Court exercising its discretion, which is invoked because the appeal is now properly on foot.'''),
 ('Grounds for the grant of stay of execution', '''7. In P.K. Sengendo v Busulwa Lawrence & Another, Court of Appeal Civil Application No. 207 of 2014, the Court held that, generally, the courts will deny stay where what was sought to be executed is payment of a sum of money, reason being that money can always be returned; but where the subject matter is property capable of permanent alienation and therefore capable of rendering the appeal nugatory, for example transfer, the court will exercise its discretion in favour of the applicant so as to give benefit to the appeal to be attended to on its merits.

8. The subject matter here is real property forming the family home of the estate, occupied by the Applicants, which the Respondent intends to sell under a notice of sale already served. The subject matter is therefore capable of permanent alienation and cannot be restored by a mere order of damages or an award of a sum of money.

9. The Respondent has already served a twenty-one (21) day notice of sale. The period stipulated is bound to elapse, leading to the sale of the suit property unless this Honourable Court intervenes. This is a serious and imminent threat of execution.

10. If the sale proceeds, the status quo would be altered permanently; the appeal would be rendered nugatory because it would become practically impossible to restore the Applicants to the suit land and home in which they grew up even if the appeal succeeds.

11. The loss of a family home, livelihood and sense of belonging cannot be atoned for by an award of damages. The balance of convenience favours maintaining the status quo pending determination of the appeal.

12. The Applicants do not owe the Respondent the sums claimed, and the intended sale is illegal for want of the procedures and the law on foreclosure, all as set out in the memorandum of appeal. The prospects of the appeal succeeding are therefore realistic and high, and the appeal is not frivolous.'''),
 ('Interests of justice', '13. The application has been brought without unreasonable delay, promptly after the dismissal of the High Court application and the service of the notice of sale. It is in the interest of justice that execution be stayed so that the appeal is heard and determined on its merits.'),
 ('Conclusion and prayer', '''14. For the reasons given above, the Applicants submit that they have made out a case for the grant of an order staying execution of the orders and judgment in High Court Civil Suit No. [NUMBER] of 2018 pending the determination of Civil Appeal No. [NUMBER] of 2026.

WHEREFORE, the Applicants pray that this Honourable Court be pleased to grant the application staying execution of the orders and judgment in High Court Civil Suit No. [NUMBER] of 2018 pending determination of the appeal, and that the costs of and incidental to this application be provided for.

DATED at [place] this [day] of [month], 2026.

____________________________
COUNSEL FOR THE APPLICANTS

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]''')]
