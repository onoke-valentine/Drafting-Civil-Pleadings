"""Applicants' written submissions in an application to halt collection of rent from estate properties and for a court-managed escrow account pending determination of an appeal."""

CAPTION_TEMPLATE = '''THE REPUBLIC OF UGANDA
IN {{court}}
CIVIL APPLICATION NO. {{application number}}
(ARISING FROM {{appeal number}})
(ARISING FROM {{suit number}})

{{applicants}} .................................. APPLICANTS
VERSUS
{{respondents}} .................................. RESPONDENTS

'''
SECTIONS = [
 ('Caption', CAPTION_TEMPLATE + 'APPLICANTS\u2019 WRITTEN SUBMISSIONS', 'Verify the court, the application, the appeal and the suit number.'),
 ('Introduction', '''1.1 These written submissions are filed on behalf of the Applicants. The Applicants brought this application seeking orders that: (a) the Respondents be halted from collecting rent from the properties of the late {{deceased}}; (b) an escrow account be opened and managed by this Court, where all rent or proceeds from the properties shall be deposited; (c) the costs of this application be provided for.

1.2 The application is supported by affidavit(s) of {{supporting deponent}}, filed in this matter. The Respondents swore an affidavit in reply opposing the application.

1.3 {{party description and relationship to the deceased}}''', 'Identify the deponent and relationship; confirm the orders sought verbatim against the motion.'),
 ('Background', '''2.1 The background is as follows. {{background chronology: death intestate, distribution (whether under customary or religious law), High Court proceedings, the appeal, parties' present positions on the properties}}.

2.2 The estate includes {{estate properties}}, all rentable properties generating monthly income.

2.3 {{distribution and dispute history}}''', 'Set out a full and accurate chronology; annex the death certificate, the distribution documents, the High Court judgment, and the appeal memorandum; do not concede distribution or title unless the record compels it.'),
 ('Issue 1', '''Issue 1: Whether the Respondents should be halted from collecting rent from the properties of the late {{deceased}}.

3.1 It is trite law that upon the death of a person intestate the property of the deceased is distributed to those entitled to benefit from the estate, which include surviving spouse(s), lineal descendants, customary heir(es) and dependant relatives.

3.2 Authority to distribute the estate of a deceased person is vested in the court, which grants letters of administration or probate to the persons chosen to administer the estate.

3.3 Section 23 of the Succession Act, Cap 162 (verify current numbering), provides for distribution of property on death intestate. In the case of Dr. Diana Kanzira v Herbert Natukunda Rwachwende, Court of Appeal Civil Appeal No. 81 of 2020 (verify), the Court affirmed the interests and rights of beneficiaries even before the court issues letters of administration. Verify the citation and the current status of this authority before filing.

3.4 {{applicants' beneficial entitlement to shares}}. It follows that the Applicants are beneficiaries of the estate entitled to their shares.

3.5 {{respondents' lack of entitlement and of administrator appointment}}. The Respondents are neither beneficiaries of the distribution nor appointed administrators of the estate.

3.6 {{analysis of irrecoverability}}: monthly income collected by the Respondents is shared only amongst themselves at the expense of the rightful beneficiaries; money spent cannot be retraced after the appeal; if this application is not granted, it will be impracticable to recover the monies taken and consumed.

3.7 It is imperative that this Court makes an order to halt the Respondents from collecting the rent pending final determination of the appeal in this Honourable Court.''', 'Connect the beneficiary rule to the facts; verify the citation; show concretely the irrecoverability risk and the beneficial entitlement; do not overstate the claim against the respondents if the facts show they have some basis.'),
 ('Issue 2', '''Issue 2: Whether an escrow account should be opened where the rent is deposited.

4.1 An escrow is an instrument which by its terms imports a legal obligation, and which is deposited by the grantor or promisor with a third party to be held by the depositary until the performance of a condition or the happening of a certain event, and thereafter delivered to the grantee or oblige. (Black's Law Dictionary, revised 4th Edition, p. 641; verify the definition edition before citing.)

4.2 An escrow account is opened in instances where the person entitled to receive payment reasonably apprehends that he or she may not be paid when the condition occurs; this also arises where people hold interests in estates or land in contention, and the account safeguards the income into the estate pending resolution.

4.3 In this case, the Applicants, as beneficiaries of the estate, hold interests in the proceeds from the properties. The necessity for such an account is exact: the appeal is pending; the Respondents collect while not being beneficiaries or administrators; and if the Applicants succeed, restitution would be practically impossible without an escrow.

4.4 Opening an escrow account managed by this Honourable Court would safeguard the beneficiaries' interests in the proceeds of the estate from dissipation, and it would be just and fair that all proceeds be deposited there to be released after determination of the appeal.

4.5 {{respondent's preliminary point (if any)}}: If a preliminary point of law is raised (e.g., a submission that the prayer should be repeated in the High Court before this Court, citing {{first instance court rule}}), the reply should be: {{reply to the preliminary point}}. The application is filed before this Court because {{reason this Court is seised}}.''', 'Define escrow precisely; tie the necessity to the facts; anticipate the respondent\'s preliminary point (including first-instance court rules); do not pre-empt findings on the appeal itself.'),
 ('Conclusion and prayer', '''5.1 For the reasons set out above, the Applicants pray that this Honourable Court grant the orders sought and: (a) order that the Respondents be halted from collecting rent from all the properties of the late {{deceased}}; (b) order that an escrow account be opened and managed by this Honourable Court, where all proceeds and rent from the properties shall henceforth be deposited; and (c) order that the costs of this application be provided for.

DATED at {{place and date}}.

____________________________
COUNSEL FOR THE APPLICANTS

DRAWN AND FILED BY:
{{filing details}}''', 'Keep the prayer faithful to the motion; date, sign and file through the authorised filing channel; serve as the Court directs.')]

CAPTION = '''THE REPUBLIC OF UGANDA
IN THE COURT OF APPEAL OF UGANDA AT KAMPALA
CIVIL APPLICATION NO. [NUMBER] OF 2026
(ARISING FROM CIVIL APPEAL NO. [NUMBER] OF 2024)
(ARISING FROM HIGH COURT CIVIL SUIT NO. [NUMBER] OF 2020)

1. AAAA
2. BBBB
3. CCCC .................................. APPLICANTS
VERSUS
1. DDDD
2. EEEE
3. FFFF .................................. RESPONDENTS

'''
EXAMPLE = [
 ('Caption', CAPTION + 'APPLICANTS\u2019 WRITTEN SUBMISSIONS'),
 ('Introduction', '''1.1 These written submissions are filed on behalf of the Applicants. The Applicants brought this application seeking orders that: (a) the Respondents be halted from collecting the rent from the properties of the late GGGG; (b) an escrow account be opened and managed by this Honourable Court where all the rent or proceeds shall be deposited; (c) the costs of this application be provided for.

1.2 The application is supported by an affidavit of AAAA, sworn on the [day] of [month], 2026. The Respondents deposed an affidavit in reply opposing the application.

1.3 The 1st Applicant is the daughter of the late GGGG; the 2nd and 3rd Applicants are his widows. The Respondents have been purporting to be administrators of the estate, and the Applicants successfully challenged those assertions in the High Court. The appeal by the Respondents is now pending before this Honourable Court.'''),
 ('Background', '''2.1 The background is as follows. The parties' patriarch died intestate. After disputes about the administration and ownership of the estate properties, the Applicants instituted the High Court suit against the Respondents and others. Judgment was delivered in favour of the Applicants. The Respondents appealed to this Honourable Court, and the appeal is pending.

2.2 The estate includes rentable properties in [areas], all generating monthly income from rental shops and residential houses.

2.3 The Applicants aver that the Respondents, who are not beneficiaries of the distribution nor appointed administrators of the estate, are collecting rent and proceeds from these properties and sharing them amongst themselves at the expense of the rightful beneficiaries.'''),
 ('Issue 1', '''Issue 1: Whether the Respondents should be halted from collecting rent from the properties of the late GGGG.

3.1 It is trite law that upon the death of a person in intestacy the property of the deceased is distributed to those entitled to benefit from the estate. These include the surviving spouse or spouses, lineal descendants, customary heir or heirs and dependent relatives if they are present.

3.2 The authority to distribute the estate of a deceased person is vested in the courts, which grant letters of administration to individuals chosen to administer the estate of the deceased.

3.3 Section 23 of the Succession Act, Cap 162 (verify current numbering), provides for the distribution of property on death intestate. In Dr. Diana Kanzira v Herbert Natukunda Rwachwende, Court of Appeal Civil Appeal No. 81 of 2020 (to be verified), this Court affirmed the interests and rights of the beneficiaries even before the court issues letters of administration.

3.4 The 1st Applicant is the late GGGG's daughter, and the 2nd and 3rd Applicants are his widows. This expressly places them before this Court as beneficiaries of the estate entitled to their shares.

3.5 The Respondents are not beneficiaries of the distribution and not appointed administrators of the estate; they are collecting rent and proceeds from the properties, which are shared amongst themselves at the expense of the rightful beneficiaries.

3.6 If this Court does not grant this order, it would be practically impossible to recover all the monies taken and consumed by the Respondents at the end of the appeal; the Respondents have every incentive to resist any interim order and continue collecting.

3.7 It is imperative that this Court makes an order to halt the Respondents from further collecting the rent from all the properties pending final determination of the appeal in this Honourable Court.'''),
 ('Issue 2', '''Issue 2: Whether an escrow account should be opened where the rent is deposited.

4.1 An escrow has been defined in Black's Law Dictionary (revised 4th Edition, p. 641; verify edition) as a scroll, writing or deed delivered by the grantor, promisor or obligor into the hands of a third person to be held by the latter until the happening of a contingency or performance of a condition, and then by him delivered into the grantee, promise or oblige. Technically, an escrow is an instrument which by its terms imports a legal obligation, and which is deposited by the grantor or promisor with a third party to be kept by the depositary until the performance of a condition or the happening of a certain event, and then to be delivered to the grantee.

4.2 An escrow account is opened in instances where the person entitled to receive payment reasonably apprehends that he or she may not be paid subsequent to the completion or performance of a condition; this also arises where people hold interests in an estate or land in contention, and the account safeguards the income pending resolution.

4.3 In the instances of this application, the Applicants, as beneficiaries of the estate of the late GGGG, have interests in the proceeds from the properties of the late. All rentable properties in dispute generate monthly income; the Respondents collect that income; and the Applicants' share from each month income would be dissipated before the appeal is determined.

4.4 An escrow account, opened and managed by this Honourable Court, will safeguard the Applicants' interests in the proceeds of the estate. It is just and fair that all monies and rent be deposited in the escrow account until determination of the appeal.

4.5 The Respondents have raised a preliminary point of law, that the application should have been filed in the High Court first under the rule of this Court requiring that an application which may be made in either court be made first in the High Court (verify current rule). The reply is that the Applicants seek this Court's orders because this Court is seised of the appeal and the pending application directly concerns the preservation of the very estate proceeds in dispute; in any event, the Respondents do not have the administrator mandate, and the High Court has already made the appointment decision challenged on appeal which this Court has the full capacity to complement.'''),
 ('Conclusion and prayer', '''5.1 For the reasons set out above, the Applicants pray that this Honourable Court grant the orders sought and: (a) order that the Respondents be halted from collecting rent from all the properties of the late GGGG; (b) order that an escrow account be opened and managed by this Honourable Court where all proceeds or rent from the properties shall henceforth be deposited; and (c) order that the costs of this application be provided for.

DATED at [place] this [day] of [month], 2026.

____________________________
COUNSEL FOR THE APPLICANTS

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]''')]
