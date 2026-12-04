"""Affidavit in opposition to an application to recall or review an appellate judgment and admit newly discovered evidence."""

CAPTION_TEMPLATE = '''THE REPUBLIC OF UGANDA
IN {{court}}
CIVIL APPLICATION NO. {{application number}}
(ARISING FROM {{appeal number}})
(ARISING FROM {{suit number}})

{{applicant}} .................................. APPLICANT
VERSUS
{{respondent}} .................................. RESPONDENT

'''
SECTIONS = [
 ('Caption', CAPTION_TEMPLATE + 'AFFIDAVIT IN OPPOSITION', 'Verify the court, the application, the appeal and the suit.'),
 ('Introduction', '''I, {{deponent}}, of c/o {{deponent advocates}}, do solemnly swear and state as follows:

1. That I am {{capacity}}, duly authorised to swear this affidavit on the Respondent's behalf and conversant with the matters deponed to herein through involvement in its affairs, this litigation and access to its records.

2. That {{deponent advocates}} are counsel for the Respondent in this matter.

3. That I have read the Applicant's notice of motion and the supporting affidavit of {{applicant deponent}}, together with its annexures, and I swear this affidavit in opposition to the application.''', 'Identify the deponent and authorisation (board resolution or equivalent); set out counsel; confirm all annexures read.'),
 ('The concluded judgment', '''4. That on {{date of judgment}}, this Honourable Court delivered judgment in {{appeal number}}, arising from the judgment of {{trial judge and court}}.

5. That this Honourable Court ordered the Applicant to pay the Respondent {{decretal award}} together with interest at {{interest rate}} per annum from the date of judgment until payment in full, and {{half costs}}, and the proceedings remain concluded.

6. That the Applicant's contention that {{payment contention}} was raised, contested and expressly determined in the proceedings culminating in that judgment; the evidence and record annexed to the Applicant's own affidavit demonstrate that the Court examined the alleged payment and found that payment of the outstanding balance to the Respondent had not been established.''', 'Quote the decree and orders correctly; attach the judgment, the decree, the record; identify precisely what the Court determined.'),
 ('Same contention, now repackaged', '''7. That the present application advances the same payment contention. The Respondent disputes that the material now presented establishes a basis for reopening that determination, and maintains the position upheld in the judgment.

8. That the Applicant acknowledges that it relied upon {{exhibit letter}} during the appeal to establish the alleged payment; its supporting affidavit does not adequately distinguish the evidence said to be newly discovered from the material previously relied upon, discussed or sought to be introduced in those proceedings.

9. That insofar as {{subsequent correspondence}} is now relied upon to confirm the alleged payment, the supporting affidavit does not specify when each document first came to the Applicant's knowledge or possession, from whom it was obtained, or the particular steps previously taken to secure the underlying evidence.

10. That the Applicant's general references to the age of the transaction, {{political disruption or difficulty}}, changes in personnel and difficulties accessing records are not accompanied by a chronology identifying the searches undertaken, the persons responsible, the dates of requests or the responses received.''', 'Call out exactly what is new and what is not; demand a documented chain of discovery; attach the Applicant annexures for the reply to quote.'),
 ('Delay and laches', '''11. That annexures {{first tranche annexures}} bear the date {{date of tranche}}, shortly after delivery of the judgment; the supporting affidavit does not adequately explain when the Applicant became aware of those documents or account for the intervening period before bringing this application in {{application year}}.

12. That {{subsequent correspondence}} and {{instruction letter}} do not supply the missing account of the steps taken between judgment and institution of this application.

13. That the Respondent accordingly disputes the Applicant's assertions that the evidence could not previously have been obtained despite reasonable diligence, and that the present application was brought without undue delay.

14. That nothing in this affidavit constitutes an admission of the alleged payment or of the authenticity, accuracy or evidential effect of the documents now relied upon; the Respondent's opposition to reopening the judgment must not be construed as an admission of the Applicant's payment contention.''', 'Keep the no-admission clause prominent; do not concede ignorance or knowledge of the documents; build the timeline with annexure dates.'),
 ('Finality and court inherent jurisdiction', '''15. That I am advised by the Respondent's counsel, whose advice I verily believe to be true, that the Applicant must establish exceptional grounds for recalling or reviewing the concluded judgment, and that an application of this nature does not confer entitlement to have an unsuccessful defence heard afresh.

16. That I am further advised by the said counsel, whose advice I verily believe to be true, that the Applicant has not established those exceptional grounds, having failed adequately to explain the alleged discovery and previous unavailability of the material, or the prolonged delay in seeking relief.

17. That I am further advised by the said counsel, whose advice I verily believe to be true, that the Court's inherent jurisdiction must be exercised consistently with the principle of finality of litigation, and to prevent abuse of its process, including abuse occasioned by delay.

18. That the Respondent opposes the reopening of the adjudicated payment dispute and maintains its entitlement to the benefit of the judgment, subject to any subsisting orders of Court.''', 'Frame the Reply in terms of finality, provenance, discovery diligence and delay; tie the advice of counsel to each limb; avoid personal attacks on the management of the applicant.'),
 ('Opposition and prayer', '''19. That I accordingly swear this affidavit in opposition to the application and pray that it be dismissed with costs.

20. That the matters stated herein are true to the best of my knowledge, save where stated on information or advice, the sources of which have been disclosed.

SWORN at {{jurat place}} this {{jurat date}} by the said {{deponent}}.

____________________________
DEPONENT

BEFORE ME:
____________________________
COMMISSIONER FOR OATHS

DRAWN AND FILED BY:
{{filing details}}''', 'State opposition and the prayer for dismissal with costs; truth-and-sources clause; complete the jurat before an authorised officer.')]

CAPTION = '''THE REPUBLIC OF UGANDA
IN THE COURT OF APPEAL OF UGANDA AT KAMPALA
CIVIL APPLICATION NO. [NUMBER] OF 2026
(ARISING FROM CIVIL APPEAL NO. [NUMBER] OF 2014)
(ARISING FROM HIGH COURT CIVIL SUIT NO. [NUMBER] OF 2011)

AAAA .................................. APPLICANT
VERSUS
BBBB .................................. RESPONDENT

'''
EXAMPLE = [
 ('Caption', CAPTION + 'AFFIDAVIT IN OPPOSITION'),
 ('Introduction', '''I, BBBB, of c/o MMMM Advocates, Kampala, do solemnly swear and state as follows:

1. That I am a director and member of the Respondent company, duly authorised to swear this affidavit on its behalf and conversant with the matters deponed to herein through my involvement in its affairs, this litigation and access to its records.

2. That MMMM Advocates are counsel for the Respondent in this matter.

3. That I have read the Applicant's notice of motion and the supporting affidavit of DDDD, together with its annexures, and I swear this affidavit in opposition to the application.'''),
 ('The concluded judgment', '''4. That on the [day] of [month], 2022 this Honourable Court delivered judgment in Civil Appeal No. [NUMBER] of 2016, arising from the judgment of the High Court in Civil Suit No. [NUMBER] of 2011.

5. That this Honourable Court ordered the Applicant to pay the Respondent USD [amount], together with interest at [[rate]]% per annum from the date of judgment until payment in full, and half the costs of the appeal and the proceedings in the court below.

6. That the Applicant's contention that the said USD [amount] had already been paid was raised, contested and expressly determined in the proceedings culminating in that judgment. The evidence and record annexed to the Applicant's own affidavit demonstrate that the Court examined the alleged payment and found that payment of the outstanding balance to the Respondent had not been established.'''),
 ('Same contention, now repackaged', '''7. That the present application advances the same payment contention. The Respondent disputes the suggestion that the material now presented establishes a basis for reopening that determination and maintains the position upheld in the judgment.

8. That the Applicant acknowledges that it relied upon Exhibit D2 during the appeal to establish the alleged payment; its supporting affidavit does not adequately distinguish the evidence said to have been newly discovered from the material previously relied upon, discussed or sought to be introduced in those proceedings.

9. That insofar as subsequent correspondence is now relied upon to confirm the alleged payment, the supporting affidavit does not specify when each document first came to the Applicant's knowledge or possession, from whom it was obtained, or the particular steps previously taken to secure the underlying evidence.

10. That the Applicant's general references to the age of the transaction, political disruption in a foreign jurisdiction affecting record access, changes in personnel and difficulties accessing records are not accompanied by a chronology identifying the searches undertaken, the persons responsible, the dates of requests or the responses received.'''),
 ('Delay and laches', '''11. That annexures C2 and C3 bear the date [month] 2022, shortly after delivery of the judgment; the supporting affidavit does not adequately explain when the Applicant became aware of those documents or account for the intervening period before bringing this application in 2026.

12. That the subsequent correspondence dated [month] 2025 and the instruction letter dated [month] 2026 do not supply the missing account of the steps taken between judgment and institution of this application.

13. That the Respondent accordingly disputes the Applicant's assertions that the evidence could not previously have been obtained despite reasonable diligence, and that the present application was brought without undue delay.

14. That nothing in this affidavit constitutes an admission of the alleged payment or of the authenticity, accuracy or evidential effect of the documents now relied upon; the Respondent's opposition to reopening the judgment must not be construed as an admission of the Applicant's payment contention.'''),
 ('Finality and court inherent jurisdiction', '''15. That I am advised by the Respondent's counsel, whose advice I verily believe to be true, that the Applicant must establish exceptional grounds for recalling or reviewing the concluded judgment, and that an application of this nature does not confer an entitlement to have an unsuccessful payment defence heard afresh.

16. That I am further advised by the said counsel, whose advice I verily believe to be true, that the Applicant has not established those exceptional grounds, having failed adequately to explain the alleged discovery and previous unavailability of the material, or the prolonged delay in seeking relief.

17. That I am further advised by the said counsel, whose advice I verily believe to be true, that the Court's inherent jurisdiction must be exercised consistently with the principle of finality of litigation, and to prevent abuse of its process, including abuse occasioned by delay.

18. That the Respondent opposes the reopening of the adjudicated payment dispute and maintains its entitlement to the benefit of the judgment, subject to any subsisting orders of Court.'''),
 ('Opposition and prayer', '''19. That I accordingly swear this affidavit in opposition to the application and pray that it be dismissed with costs.

20. That the matters stated herein are true to the best of my knowledge, save where stated on information or advice, the sources of which have been disclosed.

SWORN at [place] this [day] of [month], 2026 by the said BBBB.

____________________________
DEPONENT

BEFORE ME:
____________________________
COMMISSIONER FOR OATHS

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]''')]
