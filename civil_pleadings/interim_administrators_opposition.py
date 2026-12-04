"""Affidavit in reply opposing an application for appointment of interim administrators pending appeal, proposing a restricted variation of a stay of execution."""

CAPTION_TEMPLATE = '''THE REPUBLIC OF UGANDA
IN {{court}}
CIVIL APPLICATION NO. {{application number}}
(ARISING FROM {{appeal number}})
(ARISING OUT OF {{suit number}})

{{applicants}} .................................. APPLICANTS
VERSUS
{{respondents}} .................................. RESPONDENT

'''
SECTIONS = [
 ('Caption', CAPTION_TEMPLATE + 'AFFIDAVIT IN REPLY', 'Verify the court, the application, the appeal and the suit numbers.'),
 ('Introduction', '''I, {{deponent}}, an adult of sound mind, resident of {{residence}}, do hereby solemnly affirm and state as follows:

1. That I am the Respondent in this application and a party to {{suit number}}. I am conversant with the facts of this matter and competent to swear this affidavit.

2. That I have read and understood the Notice of Motion and the affidavit in support sworn by {{supporting deponent}}. I oppose the application save to the extent expressly admitted herein.''', 'Identify the deponent, their representative interest and their relationship to the suit and estate.'),
 ('The subsisting judgment and administration structure', '''3. That {{prior suit and death}}.

4. That on {{date of judgment}}, this Honourable Court delivered judgment after hearing the parties and considering their evidence, finding that the Applicants had intermeddled with the estate and made substantive orders concerning the parties' rights and the administration of the estate, including granting letters of administration to {{court-appointed administrators}} jointly to represent the interests of the deceased's children.

5. That the Court also determined questions concerning estate properties and ordered {{land registry direction}}.

6. That the judgment has not been set aside, reviewed or varied in respect of the persons appointed to administer the estate.''', 'Reproduce only what actually happened; annex the judgment and the grant of letters of administration; do not paraphrase the judgment loosely.'),
 ('The stay and the relief sought', '''7. That the Applicants, being dissatisfied with the judgment, filed {{appeal number}} and obtained an order staying execution of the decree and attendant orders pending determination of the appeal.

8. That the stay order was obtained at the instance of the Applicants and has not of itself appointed any of the Applicants as administrators or substituted them for the persons appointed by the judgment.

9. That the present application seeks, among other things, the appointment of {{proposed interim appointees}} as interim administrators of the same estate, to the exclusion of {{court-appointed administrators}}.''', 'State precisely what the applicants obtained (a stay) and what they now seek (an appointment); annex the stay order and the notice of motion.'),
 ('Grounds of opposition', '''10. That the proposed interim appointment would create a different and competing administrative arrangement while the judgment appointing administrators remains unvaried.

11. That I am advised by my advocates, whose advice I verily believe to be true, that the subsisting judgment cannot properly be displaced through an interlocutory appointment of competing interim administrators without first addressing the existing judgment and the stay order.

12. That I am further advised that the appropriate course, if urgent estate functions are necessary pending appeal, is to seek a limited variation or clarification of the stay of execution, rather than to seek appointment of a fresh set of interim administrators, and that such variation would permit {{court-appointed administrators}} to discharge specifically defined interim or restricted duties under the Court's supervision.

13. That I do not oppose reasonable and verified expenditure for school fees, essential maintenance of the deceased's children, preservation of estate property and other necessary obligations pending determination of the appeal, but those legitimate needs do not require the appointment of the Applicants as interim administrators contrary to the subsisting judgment.''', 'Separate what is admitted (legitimate needs, verified expenditure) from what is opposed (competing appointments); identify the legal advice relied on.'),
 ('Proposed alternative safeguards', '''14. That {{court-appointed administrators}} can, upon appropriate variation of the stay and subject to directions, be permitted to receive rents and other undisputed income lawfully belonging to the estate.

15. That any rent or other income so collected should be paid directly into a designated estate bank account or escrow account, with clear signatory arrangements, documentary records and periodic statements availed to the Court and interested beneficiaries.

16. That withdrawals from that account should be limited to verified school fees, essential maintenance, preservation expenses and other payments expressly authorised by the Court, with receipts and accounts retained for inspection.

17. That where a proposed debtor disputes the existence, amount or ownership of an alleged debt, no collection order should be made against that person without proper verification and an opportunity to be heard, and that the Applicants have not furnished a complete and verified schedule establishing the amounts due, the basis of each debt and the estate's entitlement to payment.''', 'Offer a concrete, limited, supervised alternative; require verified schedules of debtors and receipts for all withdrawals; identify unverified claims with precision.'),
 ('Balancing and prayer', '''18. That the Applicants have not sufficiently demonstrated why {{court-appointed administrators}}, acting under restricted authority and safeguards, could not carry out the collection and payment functions pleaded in the application, and the supporting affidavit also fails to set out an adequate mechanism for accounting for the proposed interim administrators' receipts, expenditure and dealings with estate property.

19. That the Court's findings concerning intermeddling make it especially important that any temporary estate management be undertaken pursuant to the existing judgment and subject to strict accounting safeguards, and that appointing another group of interim administrators would create uncertainty for tenants, debtors, banks and beneficiaries as to who may lawfully give instructions and receive estate money.

20. That it would also risk further disputes and prejudice to the beneficiaries, whereas a restricted variation of the stay would preserve the existing court-ordered administration structure.

21. That the Applicants have not sought, in the present motion, a variation of the stay order authorising {{court-appointed administrators}} to undertake the limited functions now alleged to be urgent, and I am advised that the relief sought is inappropriate in light of the subsisting judgment and stay, and ought not to be granted.

22. That the application should accordingly be rejected with costs, without prejudice to a properly framed application to vary or clarify the stay so that {{court-appointed administrators}} may undertake restricted, accountable functions in the interests of the estate and its beneficiaries.

23. That I swear this affidavit in opposition to the application and pray that it be dismissed with costs.

24. That whatever is stated herein is true to the best of my knowledge and belief, save for matters stated on information or legal advice, the sources of which I have disclosed.

AFFIRMED at {{place and date}} by the said {{deponent}}.

____________________________
AFFIRMANT

BEFORE ME:
____________________________
COMMISSIONER FOR OATHS

DRAWN AND FILED BY:
{{filing details}}''', 'Keep the prayer consistent with what is opposed and what is admitted; offer the alternative route expressly; complete the jurat before an authorised officer.')]

CAPTION = '''THE REPUBLIC OF UGANDA
IN THE COURT OF APPEAL OF UGANDA AT KAMPALA
CIVIL APPLICATION NO. [NUMBER] OF 2026
(ARISING FROM CIVIL APPEAL NO. [NUMBER] OF 2024)
(ARISING OUT OF HIGH COURT CIVIL SUIT NO. [NUMBER] OF 2022)

1. AAAA
2. BBBB
3. CCCC
4. DDDD
5. EEEE .................................. APPLICANTS
VERSUS
FFFF .................................. RESPONDENT

'''
EXAMPLE = [
 ('Caption', CAPTION + 'AFFIDAVIT IN REPLY'),
 ('Introduction', '''I, FFFF, an adult female Ugandan of sound mind, resident of [district], do hereby solemnly affirm and state as follows:

1. That I am the Respondent in this application and the Plaintiff in High Court Civil Suit No. [NUMBER] of 2022. I am conversant with the facts of this matter and competent to swear this affidavit.

2. That I have read and understood the Notice of Motion and the affidavit in support sworn by BBBB. I oppose the application save to the extent expressly admitted herein.'''),
 ('The subsisting judgment and administration structure', '''3. That the late party died intestate on the [day] of [month], 2021; the Applicants are among the persons claiming beneficial interests in the estate, save for the fifth and sixth Applicants, whom the Court declared not to be beneficiaries of the estate.

4. That following disputes over the administration and ownership of estate property, I instituted High Court Civil Suit No. [NUMBER] of 2022 against the Applicants and other parties. On the [day] of [month], 2024, the High Court delivered judgment after hearing the parties and considering their evidence. The Court found that the Applicants had intermeddled with the estate and made substantive orders concerning the parties' rights and the administration of the estate, including granting letters of administration of the estate to me jointly with two other administrators, to represent the interests of the deceased's children.

5. That the Court also determined questions concerning properties claimed as estate assets, including the land comprised in [certificate of title reference], and ordered the removal of the caveat and registration of the transfer in my favour.

6. That the judgment has not been set aside, reviewed or varied in respect of the persons appointed to administer the estate.'''),
 ('The stay and the relief sought', '''7. That the Applicants, being dissatisfied with the judgment, filed Civil Appeal No. [NUMBER] of 2024 and obtained an order staying execution of the decree and attendant orders pending determination of the appeal.

8. That the stay order was obtained at the instance of the Applicants. It has not in itself appointed any of the Applicants as administrators or substituted them for the persons appointed by the judgment.

9. That the present application seeks, among other things, the appointment of the first, second, third and sixth Applicants as interim administrators of the same estate, to my exclusion and to the exclusion of the administrators appointed by the High Court judgment.'''),
 ('Grounds of opposition', '''10. That the proposed interim appointment would exclude me and my co-administrators, notwithstanding the Court's express judgment appointing us, and would create a different and competing administrative arrangement while the judgment appointing administrators remains unvaried. Related to the above, we were added as defendants in a separate suit involving estate properties, a copy of the amended plaint in which is annexed hereto and marked "A".

11. That I am advised by my advocates, whose advice I verily believe to be true, that the subsisting judgment cannot properly be displaced through an interlocutory appointment of competing interim administrators without first addressing the existing judgment and the stay order.

12. That I am further advised by my advocates, whose advice I verily believe to be true, that the appropriate course, if urgent estate functions are necessary pending appeal, is to seek a limited variation or clarification of the stay of execution, rather than to seek appointment of a fresh set of interim administrators, and that such variation would permit the administrators appointed by the High Court, namely myself and my two co-administrators, to discharge specifically defined interim or restricted duties under the Court's supervision.

13. That I do not oppose reasonable and verified expenditure for school fees, essential maintenance of the deceased's children, preservation of estate property and other necessary obligations pending determination of the appeal. Those legitimate needs do not, however, require the appointment of the Applicants as interim administrators contrary to the subsisting judgment.'''),
 ('Proposed alternative safeguards', '''14. That the administrators appointed by the Court can, upon appropriate variation of the stay and subject to directions, be permitted to receive rents and other undisputed income lawfully belonging to the estate.

15. That any rent or other income so collected should be paid directly into a designated estate bank account or escrow account, with clear signatory arrangements, documentary records and periodic statements availed to the Court and interested beneficiaries.

16. That withdrawals from that account should be limited to verified school fees, essential maintenance, preservation expenses and other payments expressly authorised by the Court, with receipts and accounts retained for inspection.

17. That where a proposed debtor disputes the existence, amount or ownership of an alleged debt, no collection order should be made against that person without proper verification and an opportunity to be heard. That the Applicants have named various alleged debtors but have not furnished a complete and verified schedule establishing the amounts due, the basis of each debt and the estate's entitlement to payment, and not all of the named debtors are demonstrably liable to the estate.'''),
 ('Balancing and prayer', '''18. That the Applicants have not sufficiently demonstrated why the Court-appointed administrators, acting under restricted authority and safeguards, could not carry out the collection and payment functions pleaded in the application. The supporting affidavit also fails to set out an adequate mechanism for accounting for the proposed interim administrators' receipts, expenditure and dealings with estate property.

19. That the Court's findings concerning intermeddling make it especially important that any temporary estate management be undertaken pursuant to the existing judgment and subject to strict accounting safeguards. Appointing another group of interim administrators would create uncertainty for tenants, debtors, banks and beneficiaries as to who may lawfully give instructions and receive estate money.

20. That it would also risk further disputes and prejudice to the beneficiaries, whereas a restricted variation of the stay would preserve the existing court-ordered administration structure.

21. That the Applicants have not sought, in the present motion, a variation of the stay order authorising the administrators appointed by judgment to undertake the limited functions now alleged to be urgent. I am advised by my advocates, whose advice I verily believe to be true, that the relief sought in the present application is inappropriate in light of the subsisting judgment and stay, and ought not to be granted.

22. That the application should accordingly be rejected with costs. This does not prevent a properly framed application to vary or clarify the stay so that the Court-appointed administrators may undertake restricted, accountable functions in the interests of the estate and its beneficiaries.

23. That I swear this affidavit in opposition to the application and pray that it be dismissed with costs.

24. That whatever is stated herein is true to the best of my knowledge and belief, save for matters stated on information or legal advice, the sources of which I have disclosed.

AFFIRMED at [place] by the said FFFF this [day] of [month], 2026.

____________________________
AFFIRMANT

BEFORE ME:
____________________________
COMMISSIONER FOR OATHS

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]''')]
