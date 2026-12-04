"""Notice of motion and supporting affidavit for leave to appeal against a ruling."""

CAPTION_TEMPLATE = '''THE REPUBLIC OF UGANDA
IN {{court}}
MISCELLANEOUS APPLICATION NO. {{application number}}
(ARISING OUT OF MISCELLANEOUS APPLICATION NO. {{original application number}})
(ARISING OUT OF CIVIL SUIT NO. {{underlying suit number}})

{{applicant}} ............................ APPLICANT
VERSUS
{{respondent}} ........................... RESPONDENT

'''
SECTIONS = [
 ('Motion caption', CAPTION_TEMPLATE + 'NOTICE OF MOTION\n(Brought under {{procedural basis}})', 'Verify the court, related proceedings, applicant capacity and procedural basis.'),
 ('Orders sought', 'TAKE NOTICE that this Honourable Court shall be moved on {{hearing date and time}} or as soon thereafter when counsel for the Applicant shall be heard in an application for orders that:\n\n(a) {{leave to appeal}}.\n(b) Costs of this application be provided for.', 'Identify the ruling, the court that made it and the orders appealed against.'),
 ('Grounds', 'TAKE FURTHER NOTICE that the facts and grounds upon which this application is premised are contained in the affidavit in support sworn by {{deponent}}, but briefly they are:\n\n1. {{original application}}.\n2. {{parties and representative suit}}.\n3. {{consent judgment}}.\n4. {{entitlement}}.\n5. {{refusal to pay}}.\n6. {{respondent changed position}}.\n7. {{ruling and amount}}.\n8. {{death of original applicant}}.\n9. {{letters of administration}}.\n10. {{substitution}}.\n11. {{dissatisfaction and proposed grounds}}.\n12. {{ends of justice}}.\n13. {{notice of appeal and record}}.\n14. {{no automatic right of appeal}}.\n15. {{interest of justice}}.', 'State supported grounds and the proposed grounds of appeal briefly and accurately.'),
 ('Date and issue', 'DATED at {{place and date}}.\n\n____________________________\nCOUNSEL FOR THE APPLICANT\n\nGIVEN under my hand and seal of this Honourable Court this {{issue date}}.\n\n____________________________\nDEPUTY REGISTRAR\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Verify issue, notice and service requirements.'),
 ('Affidavit caption', CAPTION_TEMPLATE + 'AFFIDAVIT IN SUPPORT OF NOTICE OF MOTION', 'Match the motion and related proceedings.'),
 ('Affidavit', 'I, {{deponent}} of {{address}}, do hereby swear and state as follows:\n\n1. That I am {{capacity}}.\n\n2. That {{original application}}.\n\n3. That {{parties and representative suit}}.\n\n4. That I was informed by {{source of information}}, which information I verily believe to be true, that {{consent judgment}}.\n\n5. That {{entitlement}}.\n\n6. That {{death and letters of administration}}.\n\n7. That {{refusal to pay}}.\n\n8. That {{respondent changed position}}.\n\n9. That {{ruling and amount}}.\n\n10. That {{dissatisfaction and grounds}}.\n\n11. That {{ends of justice}}.\n\n12. That {{notice of appeal}}.\n\n13. That {{no automatic right of appeal}}.\n\n14. That {{interest of justice}}.\n\n15. That {{truth and sources}}.', 'Verify chronology, amounts and case numbers; identify information and its source, and attach genuine documents.'),
 ('Jurat', 'SWORN at {{jurat place}} this {{jurat date}} by the said {{deponent}}.\n\n____________________________\nDEPONENT\n\nBEFORE ME:\n____________________________\nCOMMISSIONER FOR OATHS\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Complete only upon an actual oath before an authorised officer.')]

CAPTION = '''THE REPUBLIC OF UGANDA
IN THE HIGH COURT OF UGANDA AT [COURT STATION]
(CIVIL DIVISION)
MISCELLANEOUS APPLICATION NO. [NUMBER] OF 2022
(ARISING OUT OF MISCELLANEOUS APPLICATION NO. [NUMBER] OF 2003)
(ARISING OUT OF CIVIL SUIT NO. 1010 OF 1996)

BBBB, as administrator of the estate of the late AAAA ........ APPLICANT
VERSUS
THE ATTORNEY GENERAL ........................... RESPONDENT

'''
EXAMPLE = [
 ('Motion caption', CAPTION + 'NOTICE OF MOTION\n(Brought under section 76 of the Civil Procedure Act, Cap 77, and Order [number] rules 1(1), (2), (3) and (4) of the Civil Procedure Rules, S.I. 71-1, as amended)'),
 ('Orders sought', '''TAKE NOTICE that this Honourable Court shall be moved on the [day] of [month], 2022 at [time] o'clock in the fore/afternoon or as soon thereafter when counsel for the Applicant shall be heard in an application for orders that:

(a) Leave be granted to the Applicant to appeal against the ruling and orders of the Judge of the High Court at [court station] (Civil Division) delivered on 28 February 2022 in Miscellaneous Application No. [number] of 2003, arising from Civil Suit No. 1010 of 1996.
(b) Costs of this application be provided for.'''),
 ('Grounds', '''TAKE FURTHER NOTICE that the facts and grounds upon which this application is premised are contained in the affidavit in support sworn by BBBB, the Applicant herein, but briefly they are:

1. The original Applicant, now deceased, filed Miscellaneous Application No. [number] of 2003 seeking an order of mandamus to issue against the Respondent and costs of that application.
2. The Applicant was, together with another plaintiff, a plaintiff in representative Civil Suit No. 1010 of 1996 against the Attorney General.
3. By consent of the parties, judgment was entered in favour of the Plaintiffs under which the Government, through the Ministry of Public Service, was to pay their retirement benefits arising out of employment with the defunct East African Community, plus costs of the suit.
4. Under the consent judgment the Applicant, as a pensionable former employee of the defunct East African Community, was entitled to pension arrears effective 1 July 1997 to the date of payment and thereafter monthly pensions, paid under the Pension Act of the East African Community, Cap 11, and the Pensions Act 281, as amended by Decree 6/1978.
5. Notwithstanding that the Applicant had furnished all relevant personal records to the Commissioner for Pensions, the latter refused to pay on the basis that he had worked beyond retirement age and had already been paid all that was due.
6. During the trial the Respondent changed position and admitted that something was due, but not as much as the Applicant had calculated and expected.
7. The Court agreed with the Respondent and ordered it to pay the Applicant UGX [amount to be verified].
8. The Applicant passed away before the hearing of his application had been concluded.
9. His son BBBB and a daughter were granted letters of administration of the deceased Applicant's estate in High Court Administration Cause No. 608 of 2007.
10. BBBB applied to Court to take over the prosecution of the application as administrator of the estate, which application was granted.
11. BBBB is dissatisfied and aggrieved by part of the ruling and intends to appeal against it on grounds which prima facie merit serious judicial consideration:
(a) The late AAAA joined the then East African Common Services Organisation as a trainee in 1940 and proceeded to Nairobi for training.
(b) In 1943 he formally joined the East African Posts and Telecommunications Corporation.
(c) By the early 1990s he was a pensionable employee, where the retirement age was 60 years under the Pension Act of 1947.
(d) In the early 1960s the retirement age was revised to 55 years by Statutory Instrument No. 44 of [year to be verified], but employees who had joined the service before then retained their full retirement age expectations of 60 years.
(e) That revised law was not to be applied retrospectively.
(f) In 1977 the East African Community collapsed and, by decree, Uganda Posts and Telecommunication was established as caretaker administrator; Ugandan employees were absorbed on the same terms as before.
(g) During the years of the East African Posts and Telecommunications Corporation and the caretaker administration, pension provisions were channelled to Crown Agents in the United Kingdom.
(h) In 1977 the late AAAA retired from the caretaker administration.
(i) In 1984 the former partner states of the East African Community signed a Mediation Agreement to share the assets and liabilities of the defunct Community, including accrued pensions from the Crown Agents.
(j) It was agreed that interest at 7% would be payable when the pensionable amounts were divided.
(k) It was also agreed that salaries used to calculate the payable amounts would be based on hard currency equivalents at the time of collapse, with pension converted at the time of payment after applying the 7% interest.
(l) In 1996, based on that Mediation Agreement, the pensioners went to court, which resulted in the consent judgment.
12. The grant of leave to appeal is necessary for attaining the ends of justice.
13. The Applicant has filed a Notice of Appeal and applied for a typed and certified record of proceedings, indicating an intention to appeal against part of the ruling to the Court of Appeal of Uganda.
14. The Applicant does not have an automatic right of appeal against the ruling and orders made in Miscellaneous Application No. [number] of 2003 and can only appeal with leave of this Honourable Court.
15. It is in the interest of justice and fairness that this application is allowed.'''),
 ('Date and issue', '''DATED at [place] this [day] of [month], 2022.

____________________________
COUNSEL FOR THE APPLICANT

GIVEN under my hand and seal of this Honourable Court this [day] of [month], 2022.

____________________________
DEPUTY REGISTRAR

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]'''),
 ('Affidavit caption', CAPTION + 'AFFIDAVIT IN SUPPORT OF NOTICE OF MOTION'),
 ('Affidavit', '''I, BBBB, of c/o MMMM Advocates, [address withheld], do hereby swear and state as follows:

1. That I am a male adult Ugandan of sound mind, the Applicant herein as administrator of the estate of the late AAAA, and swear this affidavit in that capacity.

2. That the initial Applicant, now deceased, filed Miscellaneous Application No. [number] of 2003 seeking an order of mandamus to issue against the Respondent and costs of that application.

3. That the Applicant was, together with another plaintiff, a plaintiff in representative Civil Suit No. 1010 of 1996 against the Attorney General.

4. That I was informed by the late Applicant, who was my father, which information I verily believe to be true, that by consent of the parties judgment was entered in favour of the Plaintiffs under which the Government, through the Ministry of Public Service, was to pay their retirement benefits arising out of employment with the defunct East African Community, plus costs of the suit.

5. That under the consent judgment the Applicant, as a pensionable former employee of the defunct East African Community, was entitled to pension arrears effective 1 July 1997 to the date of payment and thereafter monthly pensions, paid under the Pension Act of the East African Community, Cap 11, and the Pensions Act 281, as amended by Decree 6/1978.

6. That during the hearing of the application for mandamus the Applicant passed away, and my sister and I obtained letters of administration of his estate in High Court Administration Cause No. 608 of 2007.

7. That the late Applicant also informed me, which information I verily believe to be true, that notwithstanding that he had furnished all relevant personal records to the Commissioner for Pensions, the latter refused to pay on the basis that he had worked beyond retirement age and had already been paid all that was due.

8. That during the trial the Respondent changed position and admitted that some money was due, but not as much as the Applicant had calculated and expected.

9. That I perused the ruling in Miscellaneous Application No. [number] of 2003 and observed that the Court agreed with the Respondent and ordered it to pay the Applicant UGX [amount to be verified] plus costs of the application.

10. That, as administrator of the estate and as someone who worked closely with the late AAAA in pursuing his payment, I am dissatisfied and aggrieved by part of the ruling and intend to appeal against it and the order made thereunder on the grounds set out in the notice of motion, which prima facie merit serious judicial consideration.

11. That the grant of leave to appeal is necessary for attaining the ends of justice.

12. That I have since filed a Notice of Appeal and applied for a typed and certified record of proceedings, indicating an intention to appeal against part of the ruling to the Court of Appeal of Uganda.

13. That the Applicant does not have an automatic right of appeal against the ruling and orders made in Miscellaneous Application No. [number] of 2003 and can only appeal with leave of this Honourable Court.

14. That it is in the interest of justice and fairness that this application is allowed.

15. That whatever is stated herein is true to the best of my knowledge and belief, save for the information in paragraphs 4, 5 and 7, whose sources are disclosed.'''),
 ('Jurat', '''SWORN at [place] this [day] of [month], 2022 by the said BBBB.

____________________________
DEPONENT

BEFORE ME:
____________________________
COMMISSIONER FOR OATHS

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]''')]
