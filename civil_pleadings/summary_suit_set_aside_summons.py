"""Amended chamber summons to set aside an ex parte judgment in a summary suit and grant leave to appear and defend."""

CAPTION_TEMPLATE = '''THE REPUBLIC OF UGANDA
IN THE {{court}} AT {{station}}
MISCELLANEOUS APPLICATION NO. {{application number}}
(ARISING FROM CIVIL SUIT NO. {{underlying suit number}})

{{applicant}} .................................. APPLICANT
VERSUS
{{respondent}} .................................. RESPONDENT

'''
SECTIONS = [
 ('Caption', CAPTION_TEMPLATE + 'AMENDED CHAMBER SUMMONS\n(Under Article 28 and 126(2)(e) of the Constitution of the Republic of Uganda as amended, Section 98 of the Civil Procedure Act Cap 282, Section 37 of the Judicature Act Cap 16, and Order 9 rules 12 and 27, Order 36 rule 11 and Order 52 rules 1, 2 and 3 of the Civil Procedure Rules, S.I. 71-1)', 'Verify the application number, the underlying summary suit and the procedural basis cited against the current Civil Procedure Rules; confirm the summons is described as amended where it replaces an earlier summons.'),
 ('Orders sought', 'LET ALL PARTIES CONCERNED ATTEND court on the {{return day}} day of {{month}}, {{year}} at {{time}} o\'clock in the fore/afternoon or soon thereafter as counsel for the Applicant can be heard to move Court for orders that:\n\ni) The EX PARTE Judgment and Decree in respect of Civil Suit No. {{underlying suit number}}, {{respondent}} versus {{applicant}}, be set aside.\n\nii) The Applicant be granted an unconditional leave to appear and defend Civil Suit No. {{underlying suit number}}, {{respondent}} versus {{applicant}}, on the merits.\n\niii) Proceedings in respect of {{pending execution or taxation application}} pending before this Honourable Court be stayed pending determination of this application.\n\niv) Service of summons, if any be declared to have been improper and ineffective.\n\nv) Any other orders that this Honourable Court shall deem fit and appropriate in the interest of justice.\n\nvi) And costs of this application be awarded to the Applicant.', 'Tailor the six orders to the case: set aside the ex parte judgment and decree; unconditional or conditional leave to appear and defend; stay of execution or taxation; declaration of improper service; further or other orders; costs. Remove any order not sought.'),
 ('Grounds notice', 'TAKE FURTHER NOTICE that the grounds upon which this application is based are contained in the affidavit of {{deponent}}, the Applicant herein, which shall be read and relied upon at the hearing, briefly being that: the Applicant was never personally served with summons / the service relied on was improper and ineffective; the judgment and decree under challenge were entered ex parte without proof of proper service; the Applicant has a plausible defence on the merits ({{defence in brief}}) which deserves to be heard; and the Applicant is ready and willing to prosecute the defence without delay.', 'Cross-check the affidavit in support paragraph by paragraph; identify the precise service failure and the defence on the merits; do not allege bad faith without particulars.'),
 ('Drawn and filed by', 'DATED at {{place}} this {{day}} day of {{month}}, {{year}}.\n\n____________________________\nCOUNSEL FOR THE APPLICANT\n\nGIVEN under my hand and seal of this Honourable Court this {{issue date}}.\n\n____________________________\nREGISTRAR\n\nDRAWN & FILED BY:\n{{filing details}}', 'Complete the issue block only when the court fixes the return day; the summons must be served in time for the Applicant at the return day; file the amended summons and serve on the respondent.')]

CAPTION = '''THE REPUBLIC OF UGANDA
IN THE CHIEF MAGISTRATE'S COURT OF [STATION] AT [PLACE]
MISCELLANEOUS APPLICATION NO. [NUMBER] OF [YEAR]
(ARISING FROM CIVIL SUIT NO. [NUMBER] OF [YEAR])

AAAA .................................. APPLICANT
VERSUS
BBBB .................................. RESPONDENT

'''
EXAMPLE = [
 ('Caption', CAPTION + 'AMENDED CHAMBER SUMMONS\n(Under Article 28 and 126(2)(e) of the Constitution of the Republic of Uganda as amended, Section 98 of the Civil Procedure Act Cap 282, Section 37 of the Judicature Act Cap 16, and Order 9 rules 12 and 27, Order 36 rule 11 and Order 52 rules 1, 2 and 3 of the Civil Procedure Rules, S.I. 71-1)'),
 ('Orders sought', '''LET ALL PARTIES CONCERNED ATTEND court on the [DAY] day of [MONTH], [YEAR] at [TIME] o'clock in the fore/afternoon or soon thereafter as counsel for the Applicant can be heard to move Court for orders that:

i) The EX PARTE Judgment and Decree in respect of Civil Suit No. [NUMBER] of [YEAR], BBBB versus AAAA, be set aside.

ii) The Applicant be granted an unconditional leave to appear and defend Civil Suit No. [NUMBER] of [YEAR], BBBB versus AAAA, on the merits.

iii) Proceedings in respect of [PENDING TAXATION OR EXECUTION APPLICATION] pending before this Honourable Court be stayed pending determination of this application.

iv) Service of summons, if any be declared to have been improper and ineffective.

v) Any other orders that this Honourable Court shall deem fit and appropriate in the interest of justice.

vi) And costs of this application be awarded to the Applicant.'''),
 ('Grounds notice', 'TAKE FURTHER NOTICE that the grounds upon which this application is based are contained in the affidavit of AAAA, the Applicant herein, which shall be read and relied upon at the hearing, briefly being that: the Applicant was never served with summons; the service relied on was improper and ineffective; the judgment and decree under challenge were entered ex parte without proof of proper service; the Applicant has a plausible defence on the merits [DEFENCE IN BRIEF] which deserves to be heard; and the Applicant is ready and willing to prosecute the defence without delay.'),
 ('Drawn and filed by', '''DATED at [PLACE] this [DAY] day of [MONTH], [YEAR].

____________________________
[FIRM] Advocates
COUNSEL FOR THE APPLICANT

GIVEN under my hand and seal of this Honourable Court this [ISSUE DATE].

____________________________
REGISTRAR

DRAWN & FILED BY:
[FIRM] Advocates, [address withheld]''')]
