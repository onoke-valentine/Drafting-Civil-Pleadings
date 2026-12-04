"""Affidavit in opposition to the appointment of an administrator pendente lite, grounded on the absence of a competent appeal, the limited scope and strict neutrality requirement of the empowering succession provision and the applicant's lack of neutrality."""

CAPTION_TEMPLATE = '''THE REPUBLIC OF UGANDA
IN {{court}}
CIVIL APPLICATION NO. {{application number}}
(ARISING FROM {{appeal number}})
(ARISING FROM {{underlying proceedings}})

{{applicant}} .................................. APPLICANT
VERSUS
{{respondents}} .................................. RESPONDENTS

'''
SECTIONS = [
 ('Caption', CAPTION_TEMPLATE + 'AFFIDAVIT IN OPPOSITION', 'Verify the court, the application, the appeal and the underlying proceedings.'),
 ('Introduction', '''I, {{deponent}}, of c/o {{deponent advocates}}, do hereby solemnly swear and state as follows:

1. That I am the {{respondent capacity}}, one of the executors named in the Last Will and Testament of the late {{deceased}}, one of the Appellants in {{appeal number}} (filed on {{appeal filing date}} and pending before this Honourable Court), one of the Applicants in {{reference number}} and one of the Respondents in this application. I am therefore conversant with the facts and competent to swear this affidavit in reply on behalf of all the Respondents.

2. That I have read the Applicant's Motion and Affidavit in Support and swear this affidavit in reply opposing the application for appointment of an Administrator Pendente Lite.''', 'Identify the deponent\'s capacities on each of the pending matters; disclose conflicts; confirm full reading of the Motion and Supporting Affidavit.'),
 ('No competent appeal', '''3. That I am advised by my Advocates, whose advice I verily believe to be true, that: (a) the Applicant has not filed any appeal; she merely lodged a Notice of Appeal on {{notice date}} and applied for leave to appeal, which remains undetermined to date; (b) a Notice of Appeal does not constitute an appeal, and without leave, no competent appeal exists capable of triggering Rule 6(2)(b) of the Judicature (Court of Appeal) Rules or the succession provision (verify citations; Section 214 of the Succession Act, Cap 162); (c) the Applicant's stay application in the High Court (or the court below) has not been heard, and to date no appellate proceedings exist requiring protection; and (d) the Applicant's claim of a subsisting intended appeal is therefore false, misleading and legally untenable.

4. That the Respondents' Memorandum of Appeal in {{appeal number}} has been pending before this Court since {{appeal filing date}}. The Applicant's Motion seeks to pre-emptively seize control of the estate before this Court determines the Respondents' pending appeal.

5. That the Applicant has not filed any appeal; she merely lodged a Notice of Appeal and applied for leave to appeal, which remains undetermined; a Notice of Appeal does not constitute an appeal; without leave, no appeal exists to trigger the succession provision; her stay application has not been heard, and no appellate proceedings exist requiring protection, rendering the intended-appeal claim legally incorrect and misleading.''', 'Gather documentary proof: no memorandum of appeal, no record of appeal, undetermined leave application, nothing in the file triggering the succession provision; exhibit ECCMIS printouts if available.'),
 ('Scope and neutrality', '''6. That I am further advised by my Advocates, whose advice I verily believe to be true, that the succession provision (verify: Section 214 of the Succession Act, Cap 162) applies only to suits touching: (a) the validity of a will; (b) suits for obtaining or revoking probate; and (c) suits for obtaining or revoking letters of administration.

7. That I am further advised that the Applicant's intended appeal does not fall within any of these categories; the succession provision therefore does not apply; the directive invoked to appoint an administrator pendente lite was ultra vires; and the Applicant's attempt to rely on it is legally untenable.

8. That I am further advised by my Advocates, whose advice I verily believe to be true, that section 214 of the Succession Act requires strict neutrality; the Applicant is not neutral: (a) she is a party to the intended appeal; (b) she is actively litigating against the Respondents; (c) she is challenging the Respondents' authority; (d) she is seeking to overturn the High Court's ruling on the grant of stay of execution pending appeal in the court below, which was the basis for the Respondents' pending appeal before this Honourable Court; and (e) she is personally interested in taking control of the estate.

9. That the Applicant is therefore legally disqualified from appointment under the succession provision (verify: Section 214 of the Succession Act), because strict neutrality is a mandatory precondition.''', 'Map the applicant\'s interest against the neutrality precondition with filed colour prints; quote the Applicant\'s own motion for conflict annexed to it; dispose of every supposed ground of urgency with the record.'),
 ('Estate status and no danger', '''10. That I am advised by my Advocates, whose advice I verily believe to be true, that the Applicant has produced no evidence of mismanagement, waste, concealment, dissipation or danger to the estate.

11. That the estate remains stable: (a) rental income is deposited into the estate account held in {{bank}}; (b) the rental payment records are preserved; (c) tenants continue to pay rent; and (d) no statutory obligations have been neglected.

12. That I am further advised by my said Advocates, whose advice I verily believe to be true, that the High Court's safeguards under {{preservatory orders}} of the ruling of {{trial judge}} dated {{date of ruling}} remain intact and have not been breached by the Respondents.

13. That I am advised by my said Advocates, whose advice I verily believe to be true, that the mere fact that the estate property is valuable does not establish danger, and the Applicant's allegations are speculative, unsubstantiated and contradicted by the record.

14. That I am further advised by my said Advocates, whose advice I verily believe to be true, that the Applicant concealed her High Court application for leave to appeal ({{concealed application number}}) from the Respondents, who were never served; the said concealment demonstrates bad faith and a calculated attempt to prosecute parallel proceedings behind the Respondents' backs; and the failure to serve the Respondents was intended to obtain secret interim orders, mislead this Court regarding timelines, create a false narrative of compliance, prejudice the Respondents' pending appeal, and seize control of the estate without due process.''', 'Produce statements and bank records showing stability; attach the preservatory orders and show non-breach; attach the concealed application and service defects; rebut every assertion with file-true data.'),
 ('Effect of granting', '''15. That I am advised by my Advocates, whose advice I verily believe to be true, that the Applicant's application is a disguised attempt to obtain administrative control of the estate under the succession provision after her earlier installation as executor under an impugned court order dated {{date of impugned order}}, which was stayed on {{date of stay}} pending appeal, and against which the Respondents have appealed.

16. That I am further advised by my said Advocates, whose advice I verily believe to be true, that the Applicant's actions constitute a deliberate abuse of court process.

17. That I am further advised by my said Advocates, whose advice I verily believe to be true, that granting the Applicant's motion would: (a) undermine the appellate jurisdiction of this Court; (b) render the Respondents' appeal nugatory; (c) create a parallel administrative regime inconsistent with the High Court's preserved status quo; and (d) prejudice the Respondents' rights and the estate beneficiaries' consent order reflecting the testator's wishes.

18. That I am further advised by my said Advocates, whose advice I verily believe to be true, that the Applicant's motion is therefore premature, misconceived, and designed to defeat the appellate process of this Court in the Respondents' earlier filed appeal {{appeal number}}.

19. That the Respondents' Memorandum of Appeal has been pending before this Court since {{appeal filing date}}, and the Applicant's Motion seeks to pre-emptively seize control of the estate before this Court determines it.''', 'Highlight pre-emption of the appellate process; cite abuse of process authorities; show the cumulative effect of secret orders and parallel proceedings; keep arguments anchored to the file.'),
 ('Opposition and prayer', '''20. That the Respondents currently lack or hold authority over the estate {{according to the court's orders}}; that the 2009 consent order reflects the testator wishes; and that the Applicant cannot, under any guise, assume office before this Court determines the appeal.

21. That the Applicant's motion is premature, misconceived and designed to defeat the appellate process of this Court; the Applicant has shown no evidence of mismanagement, waste, concealment, dissipation or lack of transparency; the estate remains stable; and there is no danger demonstrated.

22. I therefore swear this affidavit in reply opposing the application and pray that it be dismissed with costs.

23. That whatever is stated herein is true to the best of my knowledge and belief, save for the paragraphs based on information or advice, the sources of which I have disclosed.

SWORN at {{jurat place}} this {{jurat date}} by the said {{deponent}}.

____________________________
DEPONENT

BEFORE ME:
____________________________
COMMISSIONER FOR OATHS

DRAWN AND FILED BY:
{{filing details}}''', 'Pray for dismissal with costs; distinguish authoritative positions on interim orders; truth-and-sources clause; complete jurat before an authorised officer.')]

CAPTION = '''THE REPUBLIC OF UGANDA
IN THE COURT OF APPEAL OF UGANDA AT KAMPALA
CIVIL APPLICATION NO. [NUMBER] OF 2026
(ARISING FROM CIVIL APPEAL NO. [NUMBER] OF 2026)
(ARISING FROM CIVIL APPLICATION NO. [NUMBER] OF 2026)
(ARISING FROM MISCELLANEOUS APPLICATION NO. [NUMBER] OF 2025)

AAAA .................................. APPLICANT
VERSUS
1. BBBB
2. CCCC
3. DDDD .................................. RESPONDENTS

'''
EXAMPLE = [
 ('Caption', CAPTION + 'AFFIDAVIT IN OPPOSITION'),
 ('Introduction', '''I, DDDD, of c/o MMMM Advocates, Kampala, do hereby solemnly swear and state as follows:

1. That I am the 3rd Respondent in this application, one of the executors named in the Last Will and Testament of the late EEEE, one of the Appellants in Civil Appeal No. [NUMBER] of 2026 (filed on the [day] of [month], 2026 and pending before this Honourable Court), one of the Applicants in Civil Reference No. [NUMBER] of 2026 (arising from Civil Application No. [NUMBER] of 2026, filed on the [day] of [month], 2026), and one of the Respondents in this application. I am therefore conversant with the facts and competent to swear this affidavit in reply on behalf of all the Respondents.

2. That I have read the Applicant's Motion and Affidavit in Support, and I swear this affidavit in reply opposing the application for appointment of an Administrator Pendente Lite.'''),
 ('No competent appeal', '''3. That I am advised by my Advocates, MMMM Advocates, whose advice I verily believe to be true, that: (a) the Applicant has not filed any appeal. She merely lodged a Notice of Appeal on the [day] of [month], 2026 and applied for leave to appeal, which remains undetermined to date; (b) a Notice of Appeal does not constitute an appeal, and without leave, no competent appeal exists capable of triggering Rule 6(2)(b) of the Judicature (Court of Appeal) Rules or Section 214 of the Succession Act, Cap 162 (verify citations); (c) the Applicant's stay application in the High Court has not been heard, and no appellate proceedings exist requiring protection; and (d) the Applicant's claim of a subsisting intended appeal is therefore false, misleading, and legally untenable.

4. That the Respondents' Memorandum of Appeal in Civil Appeal No. [NUMBER] of 2026 has been pending before this Court since the [day] of [month], 2026. The Applicant's Motion seeks to pre-emptively seize control of the estate before this Court determines the Respondents' appeal.

5. That the Applicant has not filed any appeal; she merely lodged a Notice of Appeal and applied for leave to appeal, which remains undetermined; a Notice of Appeal does not constitute an appeal; without leave, no appeal exists to trigger Section 214 of the Succession Act; her stay application has not been heard, and no appellate proceedings exist requiring protection, rendering the intended-appeal claim legally incorrect and misleading.'''),
 ('Scope and neutrality', '''6. That I am further advised by my Advocates, whose advice I verily believe to be true, that Section 214 of the Succession Act, Cap 162, applies only to: (a) suits touching the validity of a will; (b) suits for obtaining or revoking probate; and (c) suits for obtaining or revoking letters of administration.

7. That I am further advised that the Applicant's intended appeal does not fall within any of these categories; Section 214 of the Succession Act therefore does not apply; the directive to appoint an Administrator pendente lite was ultra vires; and the Applicant's attempt to rely on it is legally untenable.

8. That I am further advised by my Advocates, whose advice I verily believe to be true, that Section 214 of the Succession Act requires strict neutrality. The Applicant is not neutral: (a) she is a party to the intended appeal; (b) she is actively litigating against the Respondents; (c) she is challenging the Respondents' authority; (d) she is seeking to overturn the High Court's ruling on the grant of stay of execution pending appeal in the court below, which was the basis for the Respondents' pending appeal before this Honourable Court; and (e) she is personally interested in taking control of the estate.

9. That the Applicant is therefore legally disqualified from appointment under Section 214 of the Succession Act, because strict neutrality is a mandatory precondition to appointment.'''),
 ('Estate status and no danger', '''10. That I am advised by my Advocates, whose advice I verily believe to be true, that the Applicant has produced no evidence of mismanagement, waste, concealment, dissipation or danger to the estate.

11. That the estate remains stable: (a) rental income is deposited into the estate account held in [bank]; (b) the rental payment records are preserved; (c) tenants continue to pay rent; and (d) no statutory obligations have been neglected.

12. That I am further advised by my said Advocates, whose advice I verily believe to be true, that the High Court's safeguards under orders (iv) and (v) of the ruling of [trial judge] dated the [day] of [month], 2026 remain intact and have not been breached by the Respondents.

13. That I am advised by my said Advocates, whose advice I verily believe to be true, that the mere fact that the estate property is valuable does not establish danger, and the Applicant's allegations are speculative, unsubstantiated and contradicted by the record.

14. That I am further advised by my said Advocates, whose advice I verily believe to be true, that the Applicant concealed her High Court application for leave to appeal ([MA number]) from the Respondents, who were never served; the said concealment demonstrates bad faith and a calculated attempt to prosecute parallel proceedings behind the Respondents' backs; and the failure to serve the Respondents was intended to: (a) obtain secret interim orders; (b) mislead this Court regarding timelines; (c) create a false narrative of compliance; (d) prejudice the Respondents' pending appeal; and (e) seize control of the estate without due process.'''),
 ('Effect of granting', '''15. That I am advised by my Advocates, whose advice I verily believe to be true, that the Applicant's application is a disguised attempt to obtain administrative control of the estate under Section 214 of the Succession Act after her earlier installation as executor under an impugned court order dated the [day] of [month], [year], which was stayed on the [day] of [month], [year] pending appeal, and against which the Respondents have appealed.

16. That I am further advised by my said Advocates, whose advice I verily believe to be true, that the Applicant's actions constitute a deliberate abuse of court process.

17. That I am further advised by my said Advocates, whose advice I verily believe to be true, that granting the Applicant's motion would: (a) undermine the appellate jurisdiction of this Court; (b) render the Respondents' appeal nugatory; (c) create a parallel administrative regime inconsistent with the High Court's preserved status quo; and (d) prejudice the Respondents' rights and the estate beneficiaries' 2009 consent order reflecting the testator's wishes.

18. That I am further advised by my said Advocates, whose advice I verily believe to be true, that the Applicant's motion is therefore premature, misconceived and designed to defeat the appellate process of this Court in the Respondents' earlier filed appeal Civil Appeal No. [NUMBER] of 2026.

19. That the Respondents' Memorandum of Appeal has been pending before this Court since the [day] of [month], 2026, and the Applicant's Motion seeks to pre-emptively seize control of the estate before this Court determines it.'''),
 ('Opposition and prayer', '''20. That until this Court has heard and determined the Respondents' appeal, including a decision on whether the grant of probate will be renewed in their favour, the Respondents' authority over the estate remains (a) suspended or (b) confirmed according to this Court's orders; that the 2009 consent order reflects the testator's wishes; and that the Applicant cannot, under any guise, assume office before this Court determines the appeal.

21. That the Applicant's motion is premature, misconceived and designed to defeat the appellate process of this Court; the Applicant has shown no evidence of mismanagement, waste, concealment, dissipation or lack of transparency; the estate remains stable; and no danger has been demonstrated.

22. That I therefore swear this affidavit in reply opposing the application and pray that it be dismissed with costs.

23. That whatever is stated herein is true to the best of my knowledge and belief, save for the paragraphs based on information or advice, the sources of which I have disclosed hereunder.

SWORN at [place] this [day] of [month], 2026 by the said DDDD.

____________________________
DEPONENT

BEFORE ME:
____________________________
COMMISSIONER FOR OATHS

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]''')]
