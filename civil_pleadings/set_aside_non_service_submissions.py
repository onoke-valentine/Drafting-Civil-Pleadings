"""Written submissions in support of an application to set aside an ex parte judgment for non-service."""

CAPTION_TEMPLATE = '''THE REPUBLIC OF UGANDA
IN {{court}}
MISCELLANEOUS APPLICATION NO. {{application number}}
(ARISING FROM {{underlying suit}})

{{applicant}} ............................ APPLICANT
VERSUS
{{respondent}} ........................... RESPONDENT

'''
SECTIONS = [
 ('Caption', CAPTION_TEMPLATE + 'APPLICANT\'S WRITTEN SUBMISSIONS', 'Verify the court, the application and the underlying suit; confirm the ex parte judgment and decree are the decree the submissions support setting aside.'),
 ('Introduction and relief', 'The Applicant brings this application to set aside the ex parte judgment and decree entered against the Applicant on {{ex parte date}} in {{underlying suit}}, brought under {{procedural basis}}, underpinned by the affidavit of {{deponent}}.\n\nThis application is premised on the following grounds:\n\n1. THAT the Applicant has sufficient cause to warrant setting aside of the judgment and decree in {{underlying suit}}.\n\n2. THAT on {{ex parte date}}, the Honourable Court entered default against the Applicant and proceeded ex parte against the Applicant and {{co-defendant}} for payment of {{sum}}.\n\n3. THAT the said suit was heard without the participation of the Applicant until judgment was entered.\n\n4. THAT the Applicant was never aware of any proceedings in {{underlying suit}} and was never served with any proceedings thereto, thus did not participate in the hearing of the said suit.\n\n5. THAT the failure of the Applicant to appear and defend himself/herself in {{underlying suit}} was not deliberate but was the result of the Respondent\'s refusal/neglect to effect service of court process upon him/her.', 'Confirm the ex parte date, the sum, the co-defendant(s) and the grounds actually supported by the affidavit in support.'),
 ('Issues', 'This application raises the following issues for adjudication by this Honourable Court:\n\n1. Whether this is an application fit for grant of an order setting aside the ex parte judgment entered in {{underlying suit}}?\n2. What remedies are available to the parties?', 'Keep the issues tied to the relief actually sought; add the fraud/forgery investigation issue only if it is pleaded and particularised.'),
 ('Background and the evidence', 'The Applicant in paragraph {{para number}} of the affidavit in support states that he/she was sued with {{co-defendant}} in {{underlying suit}}, and in paragraph {{para number}} states that he/she was never served with any court process or document in relation to {{underlying suit}} and that the same proceeded ex parte to judgment without his/her participation.\n\nIn paragraph {{para number}} of the affidavit in support he/she states that he/she only became aware of the existence of {{underlying suit}} on {{discovery date}}, when a friend sent to him/her a soft copy of the Notice to show cause why execution of the decree and orders in the aforementioned case should not issue vide {{execution application}}.\n\nIn paragraph {{para number}} of the affidavit in support he/she states that a default judgment was entered against him/her on the grounds that the Respondent had effected service of court process upon him/her through {{purported advocates}} and he/she failed to appear and defend the suit.\n\nIn paragraph {{para number}} of the affidavit in support and paragraph {{para number}} of the rejoinder he/she states that the court record shows that he/she was personally served with court process by {{alleged process server}}, who deponed an affidavit of service in which he/she purported to have effected service upon him/her by phone call on {{service date}}, whereas not.\n\nHe/she states in paragraph {{para number}} of the affidavit that he/she has never instructed {{purported advocates 1}} to represent him/her in {{underlying suit}}, and accordingly service upon him/her through the said law firm is invalid and not effective service.\n\nIn paragraph {{para number}} of the affidavit in support he/she states that the court record further indicates that {{purported advocates 2}} purported to represent him/her jointly with the second defendant without his/her instructions, through filing court documents including filing a written statement of defence and acknowledging receipt of court process in {{execution application}}.\n\nHe/she states in paragraph {{para number}} that he/she has never instructed {{purported advocates 2}} or {{purported advocates 1}} to represent him/her in {{underlying suit}}; consequently the purported service of court process upon them in absence of his/her authority was ineffective.\n\nHe/she also states in paragraph {{para number}} of the affidavit in support that the other Respondent and the said law firms, {{purported advocates 1}} and {{purported advocates 2}}, who purportedly acknowledged receipt of court process on his/her behalf, never informed him/her of the existence of {{underlying suit}} or {{execution application}}.\n\nHe/she further states in paragraph {{para number}} of the affidavit in support that he/she has since lodged complaints with the Head of {{division}} and the Law Council against {{purported advocates 1}} and {{purported advocates 2}} for purporting to represent him/her in the aforementioned case without his/her instructions.\n\nIn paragraphs {{para numbers}} he/she states that he/she has acted with utmost promptitude upon discovering the default judgment by instructing his/her lawyers to without delay file the instant application and that his/her application discloses triable issues.\n\nHe/she further pleads fraud and forgery which matter requires court to investigate (paragraphs {{para numbers}} of the rejoinder and the annexures thereto).', 'Map every averment to the affidavit paragraphs relied on; attach the alleged affidavit of service and the acknowledgments; attach the complaints to the professional regulators.'),
 ('The law - sufficient cause', 'The law is trite that where an ex parte order is entered, an affected party may apply to court to have the order set aside upon proof that he/she was prevented by sufficient cause from attending the hearing.\n\nSufficient cause was defined in the Supreme Court case of Captain Philip Ongom v Catherine Nyero Owota, Supreme Court Civil Application No. 14 of 2001, where the court set down the rules under which an ex parte decree may be set aside, namely:\n\n1. Where the defendant was not properly served with summons;\n2. Where the defendant was prevented by sufficient cause from appearing when the suit was called for hearing.\n\nCaptain Philip Ongom (supra) recognised that failure to duly serve a defendant or circumstances preventing the defendant from attending court constitute sufficient cause for setting aside an ex parte decree, such as illness of the party or mistake of counsel.\n\nSection {{section number}} of the Civil Procedure Act gives court inherent powers to make such decisions to prevent injustice or abuse. Section {{section number}} of the Judicature Act gives the High Court powers to grant legal remedies, issue injunctions, transfer or coordinate proceedings, and allows courts to grant all such remedies as any of the parties may appear to be entitled to in respect of legal or equitable claims, to avoid injustice.\n\nOrder 9 rule 27 of the Civil Procedure Rules allows an affected party to apply to set aside any order or judgment or decree issued against him/her in any proceedings that proceeded ex parte, on grounds that the summons were not properly served.\n\nOrder 9 rule 12 of the Civil Procedure Rules allows court to set aside an ex parte judgment upon proof of sufficient cause.\n\nOrder 5 of the Civil Procedure Rules sets out the procedure for service of summons; where service cannot be effected in an ordinary manner, one must obtain an order of court to serve the summons by substituted service.\n\nOrder 6 rule 7 of the Civil Procedure Rules provides that fraud must be pleaded with particulars; but where particulars are given in an affidavit, court must not strike out the pleading but allow amendment and proof.\n\nArticle 28 of the Constitution guarantees the right to a fair hearing.', 'Verify every provision and case citation; check the current Civil Procedure Rules, the Civil Procedure Act and the Judicature Act numbering; never cite authorities you have not read.'),
 ('Service - substituted service and invalid instructions', 'It is the Applicant\'s contention that he/she was never served with any summons or any court proceedings which would have made him/her aware of the proceedings, and the purported service by email was not effective since he/she did not receive that email and it was done without an order of court for substituted service.\n\nService of summons on any party must be done under the procedure set out in Order 5 of the Civil Procedure Rules; thus where service cannot be effected in an ordinary manner, one must obtain an order of court to serve the summons by substituted service.\n\nThus the purported service via email is deemed to be substituted service, which must be done upon obtaining a court order, which was not in this case. In addition, in paragraph {{para number}} of his/her affidavit in rejoinder, the Applicant denies receiving such service and that the purported email address does not belong to him/her, and that by the time of the purported service he/she was not even in the country.\n\nThe Applicant also contends that he/she never instructed any lawyers that purported to represent him/her, and he/she has never met them, thus there is no way he/she could be bound by their actions in allegedly representing him/her in the said suit.\n\nIn the circumstances, the purported affidavit of service sworn by {{alleged process server}} alleging service by phone call on {{service date}} is invalid: personal service by phone is not a recognised mode of personal service under Order 5 rule 1, and no order of court was obtained permitting service by phone or by email.', 'Attach the email actually relied on by the server; show it does not belong to the Applicant; show when and where the Applicant was abroad or unavailable; exhibit the court order (or its absence) for substituted service.'),
 ('Fraud and forgery investigation', 'The Applicant has pleaded fraud and forgery which matter requires court to investigate, as provided for under Order 6 rule 7 of the Civil Procedure Rules.\n\nThe particulars of fraud and forgery are: {{particulars of fraud}}.\n\nIn Kitende v Orient Bank, court held that court must investigate illegality and fraud suo motu.\n\nIn Kampala Bottlers Ltd v Damanico U Ltd, Supreme Court Civil Appeal No. 22 of 1992, court held that fraud is anathema; it vitiates everything it touches; no judgment, no decree, no sale can stand if obtained by fraud.\n\nThe court can only reach that position if it allows the application to set aside the said ex parte judgment, to pave way for investigation.\n\nIn Mithia v Ladak [1960] EA 1054, it was held that it is not open for the court to consider the merits of the case when considering an application to set aside an ex parte judgment; the court should confine itself to the question of sufficient cause and service.', 'Particularise the fraud precisely (who, what, when, where, how); verify the authorities; do not invite the court into the merits of the suit at the set-aside stage except insofar as necessary to show serious fraud.'),
 ('Discussion and remedies', 'It is the Applicant\'s contention that he/she was never served with any summons or court proceedings and that the purported service by email was not effective since he/she did not receive that email and it was done without an order of court for substituted service.\n\nThe Applicant also contends that he/she never instructed any lawyers that purported to represent him/her, and he/she has never met them.\n\nIt is also the Applicant\'s contention that he/she was prevented by sufficient cause from attending the proceedings because he/she was not aware of the suit and that he/she has a very strong defence to the said claim, but because of the court\'s failure to serve him/her with proceedings he/she was not aware of the suit.\n\nThe proceedings in absence of the Applicant, without proper service or a reasonable opportunity to participate in the proceedings, occasioned a denial of the right to a fair hearing guaranteed under Article 28 of the Constitution.\n\nSince the Applicant has proved that he/she was prevented by sufficient cause from taking part in the proceedings (he/she was not served with any proceedings), and the transaction that gave birth to this court case is tainted with fraud and forgery, it is only just and equitable that this court exercises its discretion judiciously and sets aside the ex parte decree and judgment entered in {{underlying suit}} and reinstates the said suit for hearing on its merits.\n\nWe so pray.', 'Keep the conclusion aligned to the issues; do not drift into the merits; if fraud is pleaded, ask for investigation expressly; confirm the prayer matches the notice of motion.'),
 ('Signature block', 'DATED at {{place}} this {{date}}.\n\n____________________________\n{{counsel}}\nCOUNSEL FOR THE APPLICANT\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Verify the filing details and that counsel is authorised to sign.')]

CAPTION = '''THE REPUBLIC OF UGANDA
IN THE HIGH COURT OF UGANDA AT [COURT STATION]
COMMERCIAL DIVISION
MISCELLANEOUS APPLICATION NO. [NUMBER] OF 2026
(ARISING FROM HCT-CC-CIVIL SUIT NO. [NUMBER] OF 2023)

AAAA ..................................... APPLICANT
VERSUS
BBBB .................................... RESPONDENT

'''
EXAMPLE = [
 ('Caption', CAPTION + 'APPLICANT\'S WRITTEN SUBMISSIONS'),
 ('Introduction and relief', '''The Applicant brings this application to set aside the ex parte judgment and decree entered against him on [27 October] 2025 in High Court Civil Suit No. [NUMBER] of 2023, brought under Section 98 of the Civil Procedure Act, Cap. 282, Section 37 of the Judicature Act, Cap. 16, Order 9 rule 27 and Order 9 rule 12 of the Civil Procedure Rules, supported by the affidavit of AAAA.

This application is premised on the following grounds:

1. THAT the Applicant has sufficient cause to warrant setting aside of the judgment and decree in High Court Civil Suit No. [NUMBER] of 2023.

2. THAT on [27 October] 2025, the Honourable Court entered default against the Applicant and proceeded ex parte against the Applicant and a one CCCC for payment of Uganda Shillings [One Hundred Million, Eight Hundred and Fifty Thousand] (UGX [100,850,000]).

3. THAT the said suit was heard without the participation of the Applicant until judgment was entered.

4. THAT the Applicant was never aware of any proceedings in Civil Suit No. [NUMBER] of 2023 and was never served with any proceedings thereto, thus did not participate in the hearing of the said suit.

5. THAT the failure of the Applicant to appear and defend himself in Civil Suit No. [NUMBER] of 2023 was not deliberate but as a result of the Respondent's refusal/neglect to effect service of court process upon him.'''),
 ('Issues', '''This application raises the following issues for adjudication by this Honourable Court:

1. Whether this is an application fit for grant of an order to set aside the ex parte judgment entered in Civil Suit No. [NUMBER] of 2023?
2. What remedies are available to the parties?'''),
 ('Background and the evidence', '''The Applicant in paragraph 2 of the affidavit in support states that he was sued with a one CCCC in High Court Civil Suit No. [NUMBER] of 2023, and in paragraph 3 states that he was never served with any court process or document in relation to Civil Suit No. [NUMBER] of 2023 and that the same proceeded ex parte to judgment without his participation.

In paragraph 4 of his affidavit in support he states that he only became aware of the existence of Civil Suit No. [NUMBER] of 2023 on the [19] day of [October], 2026, when a friend sent to him a soft copy of the Notice to show cause why execution of the decree and orders in the aforementioned case should not issue vide EMA No. [NUMBER] of 2026.

In paragraph 7 of his affidavit in support he states that a default judgment was entered against him on the grounds that the Respondent had effected service of court process upon him through DDDD Advocates and he failed to appear and defend the suit.

In paragraph 8 of his affidavit in support and paragraph 10 of the rejoinder he states that the court record shows that he was personally served with court process by a one EEEE, a clerk at FFFF Advocates, who deponed an affidavit of service in which he purported to have effected service upon him by a phone call on the [3] day of [October], 2023, whereas not.

He states in paragraph 9 of his affidavit that he has never instructed DDDD Advocates to represent him in Civil Suit No. [NUMBER] of 2023, and accordingly service upon him through the said law firm is invalid and not effective service.

In paragraph 10 of his affidavit in support he states that the court record further indicates that GGGG Advocates purported to represent him jointly with the second defendant without his instructions, through filing court documents including filing a written statement of defence and acknowledging receipt of court process in EMA No. [NUMBER] of 2026.

He states in paragraph 11 that he has never instructed GGGG Advocates and DDDD Advocates to represent him in Civil Suit No. [NUMBER] of 2023; consequently the purported service of court process upon them in absence of his authority was ineffective.

He also states in paragraph 15 of his affidavit in support that the other Respondent and the said law firms, DDDD Advocates and GGGG Advocates, who purportedly acknowledged receipt of court process on his behalf never informed him of the existence of Civil Suit No. [NUMBER] of 2023 or EMA No. [NUMBER] of 2026.

He further states in paragraph 16 of his affidavit in support that he has since lodged complaints with the Head of High Court Commercial Division and the Law Council against GGGG Advocates and DDDD Advocates for purporting to represent him in the aforementioned case without his instructions.

In paragraphs 19, 20 and 21 he states that he has acted with utmost promptitude upon discovering the default judgment by instructing his lawyers to without delay file the instant application and that his application discloses triable issues.

In paragraphs 4, 7 and its annexures of the rejoinder, the Applicant pleads fraud and forgery which matter requires court to investigate.'''),
 ('The law - sufficient cause', '''The law is trite that where an ex parte order is entered, an affected party may apply to court to have the said order set aside upon proof that he was prevented by sufficient cause from attending the hearing.

Sufficient cause was defined in the Supreme Court case of Captain Philip Ongom v Catherine Nyero Owota, Supreme Court Civil Application No. 14 of 2001, where the court set down the rules under which an ex parte decree may be set aside, namely:

1. Where the defendant was not properly served with summons.
2. Where the defendant was prevented by sufficient cause from appearing when the suit was called for hearing.

In Captain Philip Ongom (supra), court recognised that failure to duly serve a defendant or circumstances preventing the defendant from attending court constitute sufficient cause for setting aside an ex parte decree, including illness of the party or mistake of counsel.

Section 98 of the Civil Procedure Act gives court inherent powers to make such decisions to prevent injustice or abuse. Section 37 of the Judicature Act gives the High Court powers to grant legal remedies, issue injunctions, transfer or coordinate proceedings and allows courts to grant all such remedies as any of the parties may appear to be entitled to in respect of legal or equitable claims, to avoid injustice.

Order 9 rule 27 of the Civil Procedure Rules allows the court to set aside an ex parte judgment on grounds that the summons were not properly served, and Order 9 rule 12 allows court to set aside an ex parte judgment upon proof of sufficient cause.

Order 5 of the Civil Procedure Rules sets out the procedure for service of summons; where service cannot be effected in an ordinary manner, one must obtain an order of court to serve the summons by substituted service.

Order 6 rule 7 of the Civil Procedure Rules provides that fraud must be pleaded with particulars; but if particulars are given in an affidavit, court must not strike out the pleading; it must allow the party to amend and prove.

Article 28 of the Constitution guarantees the right to a fair hearing.'''),
 ('Service - substituted service and invalid instructions', '''It is the Applicant's contention that he was never served with any summons or any court proceedings which would have made him aware of the proceedings and the purported service by email was not effective since he did not receive that email and it was done without an order of court for substituted service.

Service of summons on any party must be done under the procedure set out in Order 5 of the Civil Procedure Rules; thus where service cannot be effected in an ordinary manner, one must obtain an order of court to serve the summons by substituted service.

Thus the purported service via email is deemed to be substituted service, which must be done upon obtaining a court order, which was not in this case. In addition, in paragraph 5 of his affidavit in rejoinder, the Applicant denies receiving such service and that the purported email address does not belong to him and that by the time of the purported service he was not even in the country.

The Applicant also contends that he never instructed any lawyers that purported to represent him and he has never met them, thus there is no way he could be bound by their actions in allegedly representing him in the said suit.

Its also the Applicant's contention that he was presented by sufficient cause from attending the proceedings because he was not aware of the suit and that he has a very strong defence to the said claim, but because of the court's failure to serve him with proceedings he was not aware of the suit.'''),
 ('Fraud and forgery investigation', '''The Applicant has pleaded fraud and forgery which matter requires court to investigate, as provided for under Order 6 rule 7 of the Civil Procedure Rules.

The particulars of fraud and forgery are: the purported affidavit of service deponing to a phone-call service on [3 October] 2023; the acknowledgment of court process by advocates acting without instructions; the filing of a written statement of defence and acknowledgment of process in EMA No. [NUMBER] of 2026 by advocates without instructions; and the email address attributed to the Applicant which does not belong to him.

In Kitende v Orient Bank, court held that court must investigate illegality and fraud suo motu.

In Kampala Bottlers Ltd v Damanico U Ltd, Supreme Court Civil Appeal No. 22 of 1992, court held that fraud is anathema; it vitiates everything it touches; no judgment, no decree, no sale can stand if obtained by fraud. Court can only come to that position if it allows the application to set aside the said ex parte judgment to pave way for investigation.

In Mithia v Ladak [1960] EA 1054, it was held that it is not open for the court to consider the merits of the case when considering an application to set aside an ex parte judgment.'''),
 ('Discussion and remedies', '''It is the Applicant's contention that he was never served with any summons or any court proceedings which would have made him aware of the proceedings, and that the purported service by email was not effective since he did not receive that email and it was done without an order of court for substituted service.

The Applicant also contends that he never instructed any lawyers that purported to represent him and he has never met them, thus there is no way he could be bound by their actions.

It is also the Applicant's contention that he was prevented by sufficient cause from attending the proceedings, as he was not aware of the suit and that he has a very strong defence to the said claim, but because of the court's failure to serve him with proceedings he was not aware of the suit.

It is also our humble submission that the proceedings in absence of the Applicant, without proper service or a reasonable opportunity to participate in the proceedings, occasioned a denial of the right to a fair hearing guaranteed under Article 28 of the Constitution.

It is also our humble submission that the law provided the Respondent with an option for substituted service, which was never adhered to for the reasons we may never know. And the Applicant is now aware and is asking court for the opportunity to be heard; granting of this application will be the true meaning of justice and fair hearing.

It is our humble submission that since the Applicant has proved that he was prevented by sufficient cause from taking part in the proceedings since he was not served with any proceedings, and most of the transactions that gave birth to this court case are tainted with fraud and forgery, it is only just and equitable that this Honourable Court exercises its discretion judiciously and sets aside the ex parte decree and judgment entered in Civil Suit No. [NUMBER] of 2023 and reinstates the said suit for hearing on its merits.

We so pray.'''),
 ('Signature block', '''DATED at Kampala this [day] of [month], 2026.

____________________________
HHHH Advocates
COUNSEL FOR THE APPLICANT

DRAWN AND FILED BY:
HHHH Advocates, [address withheld]''')]
