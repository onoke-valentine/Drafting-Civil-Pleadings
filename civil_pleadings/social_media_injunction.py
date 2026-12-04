"""Notice of motion and supporting affidavit for an interim injunction restraining social-media publications."""

CAPTION_TEMPLATE = '''THE REPUBLIC OF UGANDA
IN {{court}}
MISCELLANEOUS APPLICATION NO. {{application number}}
(Arising from Miscellaneous Application No. {{related application number}})
(Arising from Civil Suit No. {{underlying suit number}})

{{applicant}} ............................ APPLICANT
VERSUS
{{respondent}} ........................... RESPONDENT

'''
SECTIONS = [
 ('Motion caption', CAPTION_TEMPLATE + 'NOTICE OF MOTION\n(Under {{procedural basis}})', 'Verify the court, related proceedings, parties and procedural basis.'),
 ('Orders sought', 'TAKE NOTICE that this Honourable Court shall be moved on {{hearing date and time}} or soon thereafter as counsel for the Applicant can be heard for orders that:\n\n1. {{interim injunction}}.\n2. Costs of this application be provided for.', 'Identify the publications and conduct restrained and the duration of the order.'),
 ('Grounds', 'This application is supported by the affidavit of {{deponent}}, the Applicant herein, and is based on the following grounds:\n\n1. {{main suit}}.\n2. {{related application}}.\n3. {{applicant status}}.\n4. {{respondent platform}}.\n5. {{impugned publications}}.\n6. {{dissemination}}.\n7. {{demand and continuation}}.\n8. {{continuing risk}}.\n9. {{serious questions}}.\n10. {{injury to reputation}}.\n11. {{cumulative injury}}.\n12. {{inadequacy of damages}}.\n13. {{preservation of subject matter}}.\n14. {{balance of convenience}}.\n15. {{interests of justice}}.', 'State supported grounds for the injunction, including the serious questions, risk of repetition, injury and balance of convenience.'),
 ('Date and issue', 'DATED at {{place and date}}.\n\n____________________________\nCOUNSEL FOR THE APPLICANT\n\nGIVEN under my hand and seal of this Honourable Court this {{issue date}}.\n\n____________________________\nDEPUTY REGISTRAR\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Verify issue, notice and service requirements.'),
 ('Affidavit caption', CAPTION_TEMPLATE + 'AFFIDAVIT IN SUPPORT OF THE APPLICATION', 'Match the motion and related proceedings.'),
 ('Affidavit', 'I, {{deponent}} of {{address}}, do hereby make oath and state as follows:\n\n1. THAT I am the Applicant in this application and the Plaintiff in Civil Suit No. {{underlying suit number}}, and I depone to matters within my knowledge as set out below.\n\n2. THAT {{filing and service}}. {{service annexure}}.\n\n3. THAT {{applicant status}}. {{status annexure}}.\n\n4. THAT {{related application}}. {{application annexure}}.\n\n5. THAT {{first publication}}. {{first publication annexure}}.\n\n6. THAT {{second publication}}. {{second publication annexure}}.\n\n7. THAT {{third publication}}.\n\n8. THAT {{description of applicant}}.\n\n9. THAT {{reply to allegation}}. {{reply annexure}}.\n\n10. THAT {{land allegation and decree}}. {{decree annexure}}.\n\n11. THAT {{land ruling}}. {{ruling annexure}}.\n\n12. THAT {{dissemination}}. {{dissemination annexure}}.\n\n13. THAT {{exposure to hatred}}.\n\n14. THAT {{damage to reputation}}.\n\n15. THAT {{continued description}}.\n\n16. THAT {{public dissemination}}. {{forensic annexure}}.\n\n17. THAT {{public opprobrium}}.\n\n18. THAT {{loss of instructions}}. {{instructions annexure}}.\n\n19. THAT {{demand and continuation}}.\n\n20. THAT {{continuing risk}}.\n\n21. THAT {{injury to reputation}}.\n\n22. THAT {{cumulative injury}}.\n\n23. THAT {{inadequacy of damages}}.\n\n24. THAT {{preservation of subject matter}}.\n\n25. THAT {{balance of convenience}}.\n\n26. THAT {{interests of justice}}.\n\n27. THAT {{serious questions}}.\n\n28. THAT {{truth and sources}}.', 'Verify the publications, their dates and reach, the demand, the serious questions and the injury; attach genuine transcripts, screenshots and orders.'),
 ('Jurat', 'SWORN at {{jurat place}} this {{jurat date}} by the said {{deponent}}.\n\n____________________________\nDEPONENT\n\nBEFORE ME:\n____________________________\nCOMMISSIONER FOR OATHS\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Complete only upon an actual oath before an authorised officer.')]

CAPTION = '''THE REPUBLIC OF UGANDA
IN THE HIGH COURT OF UGANDA AT [COURT STATION]
(CIVIL DIVISION)
MISCELLANEOUS APPLICATION NO. [NUMBER] OF 2026
(Arising from Miscellaneous Application No. 154 of 2026)
(Arising from Civil Suit No. 287 of 2026)

XXXX ..................................... APPLICANT
VERSUS
YYYY t/a [online account name withheld] ...... RESPONDENT

'''
EXAMPLE = [
 ('Motion caption', CAPTION + 'NOTICE OF MOTION\n(Under section 98 of the Civil Procedure Act, Cap 282, Order 52 of the Civil Procedure Rules, S.I. 71-1, section 37 of the Judicature Act, Cap 16, and all other enabling provisions of the law)'),
 ('Orders sought', '''TAKE NOTICE that this Honourable Court shall be moved on the [day] of [month], 2026 at [time] o'clock in the fore/afternoon or soon thereafter as counsel for the Applicant can be heard for orders that:

1. An interim injunction be issued restraining the Respondent, his agents, servants, employees, representatives and/or any person acting under his authority or direction from publishing, posting, uploading, broadcasting, disseminating, circulating, sharing, republishing or causing to be published or shared, on TikTok or any other social-media platform, the statements, allegations, videos, comments, messages or other content complained of in the main suit pending the hearing and final determination of Miscellaneous Application No. 154 of 2026.
2. Costs of this application be provided for.'''),
 ('Grounds', '''This application is supported by the affidavit of XXXX, the Applicant herein, and is based on the following grounds:

1. The Applicant has instituted Civil Suit No. 287 of 2026 against the Respondent seeking, among other reliefs, declarations for defamation and economic loss, damages, removal of the impugned publications, a public apology and a permanent injunction.
2. The Applicant has instituted a temporary injunction vide Miscellaneous Application No. 154 of 2026 before this Honourable Court.
3. The Applicant is an Advocate of the Courts of Uganda and a businessman whose professional practice, business dealings and commercial relationships depend substantially upon his reputation, integrity, honesty and public confidence.
4. The Respondent operates and/or controls a TikTok account through which he has published and continues to publish statements, videos, comments and other content concerning the Applicant.
5. In the publications complained of in the main suit, the Respondent has, inter alia, portrayed and/or referred to the Applicant as a murderer, land grabber, aggravated robber, notorious criminal, forger, thief, dishonest person, impersonator and a person unworthy of trust and confidence.
6. The impugned publications have been disseminated to and viewed by members of the public, including the Applicant's clients, fellow professionals, business associates, family members, prospective business partners and other persons within and outside Uganda.
7. Despite demand and notice requiring the Respondent to cease the impugned publications, the Respondent has continued to make and post further videos and publications concerning the Applicant.
8. There is therefore a continuing and real risk that, unless restrained by this Honourable Court, the Respondent will continue and/or repeat the acts complained of while the substantive suit remains pending.
9. The Applicant's main suit discloses serious questions to be tried in the main suit with a likelihood of success.
10. The continued publication, republication and dissemination of the statements complained of continues to injure the Applicant's professional standing, reputation, goodwill and business relationships during the pendency of the main suit.
11. The nature of the alleged injury is continuing and potentially cumulative because further publication and dissemination through social-media platforms may expose the allegations to additional members of the public before the substantive dispute is finally determined.
12. Unless this Honourable Court intervenes, the continued and repeated dissemination of the impugned material may occasion injury that may not adequately be remedied by an award of damages alone.
13. The temporary orders sought are intended to preserve the subject matter of the proceedings and prevent continuation and/or repetition of the specific injury complained of pending judicial determination of the parties' respective rights.
14. The balance of convenience favours preservation of the status quo by restraining continuation and repetition of the publications complained of in the suit until the substantive dispute has been heard and determined.
15. It is therefore just, equitable and in the interests of justice that this Honourable Court grants the interim and temporary injunctive reliefs sought.'''),
 ('Date and issue', '''DATED at [place] this [day] of [month], 2026.

____________________________
COUNSEL FOR THE APPLICANT

GIVEN under my hand and seal of this Honourable Court this [day] of [month], 2026.

____________________________
DEPUTY REGISTRAR

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]'''),
 ('Affidavit caption', CAPTION + 'AFFIDAVIT IN SUPPORT OF THE APPLICATION'),
 ('Affidavit', '''I, XXXX, a male adult Ugandan of sound mind, of c/o MMMM Advocates, [address withheld], do hereby make oath and state as follows:

1. THAT I am the Applicant in this application and the Plaintiff in Civil Suit No. 287 of 2026, and I depone to matters within my knowledge as set out below.

2. THAT on 25 August 2026 I filed Civil Suit No. 287 of 2026 before this Honourable Court against the Respondent and served the Respondent with the same. Copies of the plaint and the affidavit of service are Attached Hereto and Marked Annexure A Series.

3. THAT I am an Advocate of the Courts of Uganda and a businessman whose professional practice, business dealings and commercial relationships depend substantially upon my reputation, integrity, honesty and public confidence. Copies of my qualification as an Advocate are Attached Hereto and Marked Annexure B Series.

4. THAT I have instituted a temporary injunction vide Miscellaneous Application No. 154 of 2026 before this Honourable Court. A copy of the said application is Attached Hereto and Marked Annexure C.

5. THAT the Respondent has described me as someone who became rich by being a forger, thief and murderer, and that there are titles with administrators which I fraudulently acquired and whose signatures, including those of a former Minister of Lands, I forged. The Respondent further says that I stole property and shoes in a shop in Kampala, knelt down and was beaten for theft, and that I was taken to Luzira where I compensated the complainant and the case was withdrawn. A transcript of the video is Attached Hereto and Marked Annexure D.

6. THAT the Respondent describes me as one who does forgery, makes fake agreements, pretends to send money yet has not sent it, and connives with men with pangas to steal land. A transcript of the video is Attached Hereto and Marked Annexure E.

7. THAT the Respondent further describes me as a mentally disturbed person who distributed over 10 guns and went to Busukuma and killed people on the land.

8. THAT in the said publications, the Respondent falsely referred to and portrayed me as: (i) a murderer; (ii) a land grabber; (iii) an aggravated robber; (iv) a notorious criminal; (v) a forger; (vi) a thief; (vii) a dishonest person; (viii) a criminal; (ix) an impersonator; and (x) a person unworthy of trust and confidence.

9. THAT the photograph and the case the Respondent refers to, where he alleged that I was being beaten for having stolen property, is not true, because court established that I had no case to answer and accordingly dismissed the case. Copies of the ruling and court order are Attached Hereto and Marked Annexure F Series.

10. THAT furthermore, the allegation by the Respondent that I killed people in Busukuma is false. I have a court decree declaring the people on the land comprised in Block 1588, Plot 21, at Namulonge, Busukuma, Wakiso District, to be trespassers. The certificate of title, decree and survey report are Attached Hereto and Marked Annexure G Series.

11. THAT as regards the land at Mengo which the Respondent refers to, I have a court ruling in Miscellaneous Application No. 414 of 2026 noting that the Plaintiff is a bona fide purchaser for value and that the company in utilization of the same had its status quo maintained. A copy of the said ruling is Attached Hereto and Marked Annexure H.

12. THAT the publications were viewed, shared and circulated among members of the public, customers, business associates, family members and prospective business partners of the Plaintiff in Uganda and worldwide. A screenshot is Attached Hereto and Marked Annexure I Series.

13. THAT the Respondent's publications exposed me to hatred, ridicule, contempt and public opprobrium.

14. THAT as a result of the Respondent's defamatory publications, my business reputation was severely damaged.

15. THAT the Respondent has and continues to portray and/or refer to me as a murderer, land grabber, aggravated robber, notorious criminal, forger, thief, dishonest person, impersonator and a person unworthy of trust and confidence.

16. THAT the impugned publications have been disseminated to and viewed by members of the public, including my clients, fellow professionals, business associates, family members, prospective business partners and other persons within and outside Uganda. A forensic report and transcribed versions of the videos are Attached Hereto and Marked Annexure J Series, and the videos will be played at the trial.

17. THAT the publications have exposed me to hatred, ridicule, contempt and public opprobrium and have adversely affected my professional and business reputation.

18. THAT I was further shunned by right-thinking members of society, including professional lawyers, clients, business associates, family members and the general public at large. A screenshot of an email from a client withdrawing instructions from me is Attached Hereto and Marked Annexure K Series.

19. THAT despite a demand notice requiring the Respondent to cease the impugned publications, the Respondent has continued to make and post further videos and publications concerning me.

20. THAT there is therefore a continuing and real risk that, unless restrained by this Honourable Court, the Respondent will continue and/or repeat the acts complained of while the substantive suit remains pending.

21. THAT the continued publication, republication and dissemination of the defamatory statements by the Respondent continues to injure my professional standing, reputation, goodwill and business relationships during the pendency of the main suit.

22. THAT the nature of the alleged injury is continuing and potentially cumulative because further publication and dissemination through social-media platforms may expose the allegations to additional members of the public before the substantive dispute is finally determined.

23. THAT unless this Honourable Court intervenes, the continued and repeated dissemination of the impugned material may occasion injury that may not adequately be remedied by an award of damages alone.

24. THAT the temporary orders sought are intended to preserve the subject matter of the proceedings and prevent continuation and/or repetition of the specific injury complained of pending judicial determination of the parties' respective rights.

25. THAT the balance of convenience favours preservation of the status quo by restraining continuation and repetition of the publications complained of in the suit until the substantive dispute has been heard and determined.

26. THAT it is therefore just, equitable and in the interests of justice that this Honourable Court grants the interim and temporary injunctive reliefs sought.

27. THAT the Applicant's main suit discloses serious questions to be tried in the main suit with a likelihood of success.

28. THAT whatever is stated herein is true to the best of my knowledge and belief, save for the contents whose sources I have disclosed.'''),
 ('Jurat', '''SWORN at [place] this [day] of [month], 2026 by the said XXXX.

____________________________
DEPONENT

BEFORE ME:
____________________________
COMMISSIONER FOR OATHS

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]''')]
