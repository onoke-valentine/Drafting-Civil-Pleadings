"""Written submissions in support of an application to substitute a deceased party in a pending appeal."""

CAPTION_TEMPLATE = '''THE REPUBLIC OF UGANDA
IN {{court}}
CIVIL APPLICATION NO. {{application number}}
(ARISING FROM {{prior application number}})
(ARISING FROM {{appeal number}})

{{applicants}} .................................. APPLICANTS
VERSUS
{{respondents}} .................................. RESPONDENTS

'''
SECTIONS = [
 ('Caption', CAPTION_TEMPLATE + 'APPLICANTS\u2019 WRITTEN SUBMISSIONS', 'Verify the court, the application, the prior application and the appeal numbers.'),
 ('Introduction', '''This application is brought by notice of motion under {{constitutional basis}}, {{statutory basis}} and {{rule basis}}, seeking orders that {{orders sought}}.

The application is supported by the affidavit of {{deponent}}, sworn on {{date of affidavit}}, and is accompanied by a summary of evidence. The Applicants are the legal representatives of the estate of {{deceased party}}, who died on {{date of death}}.''', 'State the provisions invoked and mirror the notice of motion exactly; identify who the deceased party was and the pending proceedings.'),
 ('Background', '''{{background chronology: the deceased party instituting the appeal or application, the death before hearing, the grant of letters of administration to the applicants, their attendance at court and the filing of this application}}.''', 'Reproduce only the chronology deponed; annex the grant of letters of administration and the death certificate.'),
 ('Issue 1', '''Whether the Applicants can be substituted as parties in place of the deceased.

{{non-abatement provision for appeals and applications}}.

{{definition of legal representative}}.

{{grant of letters of administration and interest shown}}.''', 'Apply the non-abatement provisions to both appeals and applications; show the grant and the demonstrated willingness to prosecute.'),
 ('Issue 2', '''Whether {{the nominee or legal representative sought to be substituted for the deceased respondent}} can be made a party in place of the deceased.

{{succession provision permitting a limited grant to a nominee where the representative is unable or unwilling to act}}.

{{the four conditions for a limited grant under the succession provision}}.

{{application of the conditions to the facts}}.''', 'Apply the limited-grant conditions to the facts; explain necessity, inability or unwillingness, and why the appointment serves the interest of justice.'),
 ('Conclusion and prayer', '''For the reasons set out above, the Applicants pray that {{prayer for substitution and consequential orders}}.

DATED at {{place and date}}.

____________________________
COUNSEL FOR THE APPLICANTS

DRAWN AND FILED BY:
{{filing details}}''', 'Pray for substitution in each of the pending proceedings and for costs.')]

CAPTION = '''THE REPUBLIC OF UGANDA
IN THE COURT OF APPEAL OF UGANDA AT KAMPALA
CIVIL APPLICATION NO. [NUMBER] OF 2026
(ARISING FROM CIVIL APPLICATION NO. [NUMBER] OF 2023)
(ARISING FROM CIVIL APPEAL NO. [NUMBER] OF 2021)

1. AAAA
2. BBBB (Administrators of the estate of the late CCCC) ........... APPLICANTS
VERSUS
1. DDDD
2. EEEE .................................. RESPONDENTS

'''
EXAMPLE = [
 ('Caption', CAPTION + 'APPLICANTS\u2019 WRITTEN SUBMISSIONS'),
 ('Introduction', '''This application is brought by notice of motion under Article 126 of the Constitution of the Republic of Uganda, section 33 of the Judicature Act, section 176 and section 218 of the Succession Act, Order 24 rules 3(1), 5, 10 and 12 of the Civil Procedure Rules, and rule 52(2) and rule 97 of the Judicature (Court of Appeal) Rules, S.I. 13-10, seeking orders that: (i) the Applicants be substituted for the late CCCC as the appellants or applicants in the pending Civil Appeal No. [NUMBER] of 2020; (ii) GGGG, the nominee of the late HHHH, be substituted as the respondent in the said appeal; and (iii) costs be in the cause.

The application is supported by the affidavit of AAAA, sworn on the [day] of [month], 2026, and is accompanied by a summary of evidence. The Applicants are the joint administrators of the estate of the late CCCC, who died intestate on the [day] of [month], 2022.'''),
 ('Background', '''The background is as follows. Before her death, the deceased had instituted Civil Appeal No. [NUMBER] of 2019 in this Honourable Court against the decision of the High Court. The appeal raised substantial questions of law and fact. After the deceased died on the [day] of [month], 2022, both Civil Appeal No. [NUMBER] of 2020 and Civil Application No. [NUMBER] of 2023 were left incomplete. The Applicants obtained letters of administration to the estate of the deceased, and attended court when the application came up for hearing; it was brought to their attention that Respondent No. 3, who had an an interest in the matter, had died in November 2022. The Applicants thereafter filed this application to be made parties in place of the deceased.'''),
 ('Issue 1', '''Whether the Applicants can be substituted as parties in place of the deceased.

Rule 97 of the Judicature (Court of Appeal) Rules stipulates that an appeal shall not abate on the death of any appellant or respondent; but the court shall, on the application of any interested person, or of the court's own motion, cause the legal representative of the deceased to be made party in place of the deceased. Similarly, rule 52(2) provides that an application shall not abate on the death of the applicant or the respondent, and that the court shall, on the application of any interested person, cause the legal representative of the deceased to be made a party in place of the deceased.

Section 176 of the Succession Act provides that the executor or executrix or administrator or administratrix, as the case may be, of a deceased person is his or her legal representative for all purposes, and that all the property of the deceased person vests in him or her as such.

The Applicants hold a valid grant of letters of administration to the estate of the late CCCC, are conversant with the matters in dispute and have shown interest and willingness to prosecute the pending application and appeals, as deponed and as evidenced by their attendance in court. They are therefore her legal representatives for all purposes, including pursuing the pending application and appeals.'''),
 ('Issue 2', '''Whether GGGG can be made a party in place of Respondent No. 3.

Section 218 of the Succession Act provides that when it is necessary that the representative of a person deceased is made a party to a pending suit, and the executor or executrix or person entitled to administration is unable or unwilling to act, letters of administration may be granted to the nominee of a party in the suit, limited for the purpose of representing the deceased in the suit or in any other cause or suit commenced between the parties touching the matters at issue, and until a final decree is made and carried into complete execution.

In a recent Court of Appeal ruling (Civil Application No. 0569 of 2024), the Court held that an applicant who intends to rely on the succession provision must show that: (a) there is a pending suit; (b) it is necessary that a representative of the deceased be made a party to the pending suit; (c) the executor or person entitled to administration is unable or unwilling to act; and (d) letters of administration may be granted to the nominee of a party in the suit.

Applying those requirements here: Civil Appeal No. [NUMBER] of 2020 is pending; it is necessary that a representative of the late HHHH be made a party, because the outcome may prejudicially affect his estate and the position of the surviving respondents from whom he derived his interest; and GGGG is the nominee of the 1st and 2nd Respondents, the parties through whom the deceased derived his interest, and has agreed to represent the estate for the purposes of the appeal. It is in the interest of justice that the application be granted so that the appeal may be prosecuted to its logical conclusion.'''),
 ('Conclusion and prayer', '''For the reasons set out above, the Applicants pray that this Honourable Court grants this application and: (i) substitutes the Applicants for the late CCCC as the appellants or applicants in Civil Application No. [NUMBER] of 2023, Civil Appeal No. [NUMBER] of 2020 and Civil Appeal No. [NUMBER] of 2019; (ii) substitutes GGGG for Respondent No. 3 in the said appeals; and (iii) orders that costs be in the cause.

DATED at [place] this [day] of [month], 2026.

____________________________
COUNSEL FOR THE APPLICANTS

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]''')]
