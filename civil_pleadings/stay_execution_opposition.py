"""Affidavit in opposition to an application for stay of execution pending appeal, with a counter-proposal to deposit the decretal sum or an unconditional bank guarantee as a condition of any stay."""

CAPTION_TEMPLATE = '''THE REPUBLIC OF UGANDA
IN {{court}}
CIVIL APPLICATION NO. {{application number}}
(ARISING FROM {{appeal number}})
(ARISING FROM {{underlying proceedings}})

{{applicant}} .................................. APPLICANT
VERSUS
{{respondent}} .................................. RESPONDENT

'''
SECTIONS = [
 ('Caption', CAPTION_TEMPLATE + 'RESPONDENT\u2019S AFFIDAVIT IN OPPOSITION', 'Verify the court, the application, the appeal and the underlying proceedings.'),
 ('Introduction', '''I, {{deponent}}, of c/o {{deponent advocates}}, do solemnly swear and state as follows:

1. That I am {{capacity}}, the Respondent in this application, and I swear this affidavit in that capacity. The matters I state are within my own knowledge, except where I state the source.

2. That with the help of my lawyers, {{deponent advocates}}, I have read and understood the Notice of Motion and the affidavit in support, and I reply in opposition to this application as follows.''', 'Identify the deponent and capacity; confirm the supporting affidavit and annexures were read.'),
 ('The decree under execution and how it arose', '''3. That the decree the Applicant wants stayed is the decree in {{decree reference}}. It requires the Applicant to {{what the decree requires}}.

4. That the Applicant and I had separate retainers which concerned separate matters: {{separate matters}}.

5. That on {{date of recovery}} the Applicant received a total of {{sums received}} from the debtors, in instalments, in settlement of my claim. He did not tell me that he had received any of the money, and he did not pay any of it to me.

6. That I withdrew my instructions and engaged {{new advocates}}; as at that time I did not know that the Applicant had received any money. My lawyers learnt of the settlement and the payments from the debtors' lawyers.

7. That on {{date of demand}} I asked the Applicant to hand over the money; he refused and said I owed him fees in several other matters. I lodged a complaint against him before the professional disciplinary committee.

8. That the disciplinary committee directed the Applicant to deposit the money in an escrow account; he did not do so, and {{sanction}}. On {{date of finding}} the committee found the Applicant guilty of professional misconduct, allowed him to keep {{taxed costs}}, ordered him to remit the balance of {{principal}} to me with interest at {{interest rate}} per annum from {{starting period}}, and to pay my costs of {{respondent's costs}} and the costs of {{regulator's costs}}.''', 'Set out the full sequence: retainers, receipt, non-disclosure, withdrawal, demand, complaint, sanction, finding; annex each of the committee orders and findings.'),
 ('The pending appeal and its limited subject matter', '''9. That the Applicant appealed to {{appellate court}} in {{first appeal number}}. On {{date of judgment}} a panel of judges dismissed the appeal with costs, upheld all the orders of the committee and directed that they take immediate effect. The only part of the money the Applicant may keep is the {{taxed costs}} for which he held a taxed bill.

10. That the Applicant did not appeal against the judgment and decree in {{first appeal number}}. That decree is not the subject of {{second appeal number}} or of any other appeal; the present appeal is against the decision in {{taxation appeal reference}} and its grounds concern {{appeal subject matter}} only.

11. That the Applicant's fees were taxed at {{taxed figure}}; on appeal, the High Court re-taxed them at {{re-taxed figure}}; the taxation is therefore resolved within statutory review unless this Court directs otherwise; the fee issue does not affect the decree under execution in respect of {{decree subject matter}}.

12. That {{no jurisdiction to interfere cross reference}}. Whatever the outcome of the appeal, it concerns only the amount of the Applicant's fees for {{work scope}}. It does not concern {{sum under execution}}.

13. That I answered or the Applicant answered or it is otherwise a matter of record that {{penury or means assertion}}; I deny that I am without means to refund; the Applicant states no fact and attaches no document in support of that claim. I am able to pay back any sum this Court may order me to refund.''', 'Show precisely which decree the appeal attacks and which it does not; quantify the taxed fees; rebut any assertion of the respondent\'s inability without concede impecuniosity; cite the record.'),
 ('Execution, sums due, delay and no security', '''14. That on {{date of execution application}} I applied to {{execution court}} in {{execution application number}} to execute {{decree parts}}. The sum due at that date was {{sum due at date}}, made up of principal {{principal}}, interest at {{interest rate}} per annum from {{starting period}}, costs of {{respondent's costs}}, the taxed costs of {{first taxed costs}} and {{second taxed costs}}.

15. That interest on the principal continues to accrue at {{annual accrual}} per year; by {{statement date}} the sum due is not less than {{current sum due}} and grows by {{monthly accrual}} every month.

16. That the Applicant has not paid me any part of the decree sum. He has kept my money since {{receipt period}} ,  more than {{years elapsed}} ,  and for more than {{years since order perfected}} since the court ordered the committee's orders take immediate effect.

17. That since then the Applicant has, one after the other, filed {{successive litigation list}}. None of them has disturbed the order to remit the money, and none has come with any payment to me.

18. That the appeal in {{second appeal number}} does not carry the decree under execution with it; the taxation figures are elsewhere established and the appeal addresses only {{appeal subject matter}}.

19. That the decree of {{taxation appeal reference}} is for {{taxed figure}}, it is less than {{proportion}} of the sum now due to me, and it is not money or property of the Applicant placed at the disposal of the Court.''', 'Compute sums with verified rates; track the history of applications; show persistent litigation without payment; state the relative size of the other decree without conceding it.'),
 ('No security offered; counter-proposal', '''20. That the Applicant has not deposited any money in court, or offered a bank guarantee or any other security, for the sums due under the decree.

21. That the position since {{starting period}} has been that the Applicant keeps my money; a stay would keep me out of money which {{disciplinary authority}}, {{reviewing court}} and {{final reviewing authority}} have all found to be mine.

22. That without prejudice to my opposition, if this Court is inclined to grant a stay, I pray that the Applicant be ordered to deposit in court the full decretal sum of {{current sum due}}, or an unconditional bank guarantee for that sum, within {{fixed time}}, failing which the stay should lapse.''', 'Offer a concrete, time-bound counter-proposal; attach evidence of financial position; insist on unconditional terms with lapse for default; do not bargain below the decretal sum.'),
 ('Opposition and truth', '''23. That I swear this affidavit in opposition to this application, and I pray that it be dismissed with costs.

24. That what I have stated in this affidavit is true and correct to the best of my knowledge, save for {{exceptions to knowledge}}, whose sources I have disclosed as arising on advice or from the court record.

SWORN at {{jurat place}} this {{jurat date}} by the said {{deponent}}.

____________________________
DEPONENT

BEFORE ME:
____________________________
COMMISSIONER FOR OATHS

DRAWN AND FILED BY:
{{filing details}}''', 'State the opposition, the prayer for dismissal with costs, the truth-and-sources clause, and complete the jurat before an authorised officer.')]

CAPTION = '''THE REPUBLIC OF UGANDA
IN THE COURT OF APPEAL OF UGANDA AT KAMPALA
CIVIL APPLICATION NO. [NUMBER] OF 2026
(ARISING FROM CIVIL APPEAL NO. [NUMBER] OF 2024)
(ARISING FROM HIGH COURT CIVIL APPEAL NO. [NUMBER] OF 2018)

AAAA .................................. APPLICANT
VERSUS
BBBB .................................. RESPONDENT

'''
EXAMPLE = [
 ('Caption', CAPTION + 'RESPONDENT\u2019S AFFIDAVIT IN OPPOSITION'),
 ('Introduction', '''I, BBBB, of c/o MMMM Advocates, [address withheld], do solemnly swear and state as follows:

1. That I am the Respondent in this application, and I swear this affidavit in that capacity. The matters I state are within my own knowledge, except where I state the source.

2. That with the help of my lawyers, MMMM Advocates, I have read and understood the Notice of Motion and the affidavit of AAAA, and I reply in opposition to this application as follows.'''),
 ('The decree under execution and how it arose', '''3. That the decree the Applicant wants stayed is the decree in High Court Civil Appeal No. [NUMBER] of 2018. It requires him to hand over to me money he collected on my behalf in 2014 and 2015 and kept. The appeal he relies on, Civil Appeal No. [NUMBER] of 2024, is about his fees in a different suit altogether.

4. That in or about November 2013, I instructed the Applicant to recover the sums I had paid to third parties for land, together with interest, damages and costs. He filed the recovery suit for that purpose.

5. That between May 2014 and February 2015 the Applicant received a total of UGX [principal sums], in instalments, in settlement of my claim. He did not tell me that he had received any of the money, and he did not pay any of it to me.

6. That in or about February 2015, dissatisfied with the way the Applicant was handling the suit, I withdrew my instructions and engaged other firm(s). At that time I did not know that the Applicant had received any money; my lawyers learnt of the settlement and the payments from the defendants' lawyers.

7. That I asked the Applicant to hand over the money; he replied and refused, saying that I owed him fees in several other matters. I then lodged a complaint against him before the professional disciplinary committee.

8. That while the complaint was pending, the disciplinary committee directed the Applicant to deposit the money in the committee's escrow account; he did not do so, and his practising certificate was suspended. On the [day] of [month], 2018 the committee found the Applicant guilty of professional misconduct, allowed him to keep UGX [taxed cost share], being his taxed costs under a certificate of taxation, and ordered him to remit the balance of UGX [principal] to me with interest at [[rate]]% per annum from [month year], to pay me costs of UGX [respondent's costs], and to pay the committee's costs of UGX [regulator's costs].'''),
 ('The pending appeal and its limited subject matter', '''9. That the Applicant appealed in Civil Appeal No. [NUMBER] of 2018. On the [day] of [month], 2020 a panel of three judges dismissed the appeal with costs, upheld all the orders of the committee and directed that they take immediate effect. The only part of the money the Applicant could hold was the taxed sum, for which he held a taxed bill.

10. That the Applicant did not appeal against the judgment and decree in Civil Appeal No. [NUMBER] of 2018. That decree is not the subject of Civil Appeal No. [NUMBER] of 2024 or of any other appeal.

11. That my position is that the Applicant's fees were taxed at UGX [taxed figure]; on appeal, the High Court re-taxed the instruction fee at UGX [re-taxed figure]. The fees for the earlier suit have therefore been taxed twice and stand at UGX [certified figure], unless this Court decides otherwise in the pending appeal.

12. That the three grounds of the appeal in Civil Appeal No. [NUMBER] of 2024 concern the instruction fee in the earlier suit and the costs of the taxation appeal; they do not challenge the committee's decision, the judgment and decree in Civil Appeal No. [NUMBER] of 2018, or the costs awarded in the earlier applications. Whatever the outcome of the appeal, it concerns only the Applicant's fees for work in the earlier suit; it does not concern the sums he collected for me in the recovery suit.

13. That I deny, and the Applicant states no fact and attaches no document in support, that I am without means to refund any sum; I am a businessperson and I am able to pay back any sum this Court may order me to refund.'''),
 ('Execution, sums due, delay and no security', '''14. That on the [day] of [month], 2024 I applied to the High Court in Execution Miscellaneous Application No. [NUMBER] of 2024 to execute the decree in Civil Appeal No. [NUMBER] of 2018 and the costs in the earlier applications. The sum due at that date was UGX [sum due then], made up of the principal, interest at [rate]% per annum from [month year], my costs, the taxed costs of Civil Appeal No. [NUMBER] of 2018 and the taxed costs of the earlier applications.

15. That interest on the principal continues to accrue at UGX [annual accrual] per year, and by the [day] of [month], 2026 the sum due is not less than UGX [current sum]; it grows by about UGX [monthly accrual] every month.

16. That the Applicant has not paid me any part of the decretal sum; he has kept my money since [month year], which is more than [number of] years, and for more than [number of] years since the court ordered the committee's orders take immediate effect.

17. That since then the Applicant has filed, one after the other, [successive litigation list]. None of them has disturbed the order to remit my money, and none has come with any payment to me.

18. That the decree of the taxation appeal is for UGX [taxed figure], a sum the Applicant says I owe him; it is not money or property of the Applicant placed at the disposal of the Court, and it is less than [[percentage]]% of the sum now due to me.

19. That the position since [month year] has been that the Applicant keeps my money. A stay would keep me out of money which the disciplinary committee, the High Court and the Constitutional Court have all found to be mine.'''),
 ('No security offered; counter-proposal', '''20. That the Applicant has not deposited any money in court, or offered a bank guarantee or any other security, for the sums due under the decree.

21. That without prejudice to my opposition, if this Court is inclined to grant a stay, I pray that the Applicant be ordered to deposit in court the full decretal sum of UGX [current sum], or an unconditional bank guarantee for that sum, within [number of] days, failing which the stay should lapse.'''),
 ('Opposition and truth', '''22. That I swear this affidavit in opposition to this application, and I pray that it be dismissed with costs.

23. That what I have stated in this affidavit is true and correct to the best of my knowledge, save for paragraph [[number]], which is based on information from my lawyers which I believe to be true, and the matters taken from court records, whose sources I have disclosed.

SWORN at [place] this [day] of [month], 2026 by the said BBBB.

____________________________
DEPONENT

BEFORE ME:
____________________________
COMMISSIONER FOR OATHS

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]''')]
