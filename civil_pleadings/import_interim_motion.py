"""Ex parte notice of motion and affidavit for interim import-clearance relief."""

CAPTION_TEMPLATE = '''THE REPUBLIC OF UGANDA
IN {{court}}
IN THE MATTER OF {{judicial review matter}}
MISCELLANEOUS APPLICATION NO. {{application number}}
(Arising from {{temporary injunction application}})
(Arising from {{main cause}})

{{applicant}} ............................ APPLICANT
VERSUS
{{respondents}} .......................... RESPONDENTS

'''
SECTIONS = [
 ('Motion caption', CAPTION_TEMPLATE + 'NOTICE OF MOTION (EX PARTE)\n(Under {{procedural basis}})', 'Verify the court, parties, nested proceedings, procedural form and ex parte entitlement.'),
 ('Hearing and relief', 'TAKE NOTICE that this Honourable Court shall be moved on {{hearing date and time}} or soon thereafter as counsel for the Applicant may be heard for orders that:\n\n(a) {{interim relief sought}}.\n(b) {{costs}}.', 'Identify the decision, prohibited conduct, persons bound and duration; verify that relief is available against each respondent.'),
 ('Grounds', 'TAKE FURTHER NOTICE that the application is supported by {{supporting affidavit}}, which shall be read and relied on, and briefly the grounds are:\n\n1. {{pending temporary injunction application}}.\n2. {{special circumstances and urgency}}.\n3. {{risk of being unheard}}.\n4. {{effect on pending proceedings}}.\n5. {{interest of justice}}.', 'State supported grounds and explain why interim relief and any ex parte hearing are sought.'),
 ('Date and issue', 'DATED at {{place and date}}.\n\n____________________________\nCOUNSEL FOR THE APPLICANT\n\nGIVEN under my hand and seal of this Honourable Court this {{issue date}}.\n\n____________________________\n{{court officer}}\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Verify the court’s issue, notice and service procedure.'),
 ('Affidavit caption', CAPTION_TEMPLATE + 'AFFIDAVIT IN SUPPORT', 'Match parties, court and related proceedings to the motion.'),
 ('Affidavit', 'I, {{deponent}} of {{deponent address}}, do solemnly swear and state as follows:\n\n1. THAT {{capacity and knowledge}}.\n\n2. THAT {{company and permit}}. {{permit annexure}}.\n\n3. THAT {{respondents and roles}}.\n\n4. THAT {{pending application and hearing}}.\n\n5. THAT {{directive and challenge}}.\n\n6. THAT {{risk and urgency}}.\n\n7. THAT {{effect on pending proceedings}}.\n\n8. THAT {{advice and disclosed source}}.\n\n9. THAT {{purpose and truth statement}}.', 'Use facts within knowledge and identify information, advice and belief by source. Verify the permit, directive, actual annexures and pending proceedings.'),
 ('Jurat', 'SWORN / AFFIRMED by {{deponent}}\nat {{jurat place and date}}\n\n____________________________\nDEPONENT\n\nBEFORE ME:\n____________________________\nCOMMISSIONER FOR OATHS\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Complete only on an actual oath or affirmation before an authorised officer.'),
 ('Evidence caption', CAPTION_TEMPLATE + 'SUMMARY OF EVIDENCE', 'Match the motion caption.'),
 ('Evidence and lists', '{{summary of evidence}}\n\nLIST OF WITNESSES\n\n{{witnesses}}\n\nLIST OF DOCUMENTS\n\n{{documents}}\n\nLIST OF AUTHORITIES\n\n{{authorities}}\n\nDATED at {{place and date}}.\n\n____________________________\nCOUNSEL FOR THE APPLICANT\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Identify the actual witnesses and available documents and verify current authorities.')]

CAPTION = '''THE REPUBLIC OF UGANDA
IN THE HIGH COURT OF UGANDA AT [COURT STATION]
IN THE MATTER OF AN APPLICATION FOR JUDICIAL REVIEW
MISCELLANEOUS APPLICATION NO. [NUMBER] OF 2022
(Arising from Miscellaneous Application No. [NUMBER] of 2022)
(Arising from Miscellaneous Cause No. [NUMBER] of 2022)

XXXX LIMITED ............................. APPLICANT
VERSUS
1. THE ATTORNEY GENERAL
2. UGANDA REVENUE AUTHORITY .............. RESPONDENTS

'''
EXAMPLE = [
 ('Motion caption', CAPTION + 'NOTICE OF MOTION (EX PARTE)\n(Under section 33 of the Judicature Act and Order 52 rules 1, 2 and 3 of the Civil Procedure Rules)'),
 ('Hearing and relief', '''TAKE NOTICE that this Honourable Court shall be moved on the [day] of [month], 2022 at [time] or soon thereafter as counsel for the Applicant can be heard for orders that:

(a) An interim order issue restraining the Respondents, their agents, servants or officials from implementing the 1st Respondent's agent's directive to the 2nd Respondent excluding the Applicant from the list of companies cleared under the Minister's letter dated 11 March 2022, for failure to submit bi-monthly returns when the Applicant is still within the stipulated time to do so.

(b) Costs of the application be provided for.'''),
 ('Grounds', '''TAKE FURTHER NOTICE that this application is supported by the affidavit of ZZZZ, which shall be read and relied upon at the hearing, and briefly the grounds are:

1. The Applicant has a substantive application for a temporary injunction.
2. There are special circumstances requiring an interim order.
3. The Applicant risks being condemned unheard if the Respondents implement the contested directive excluding it from the list of companies cleared by the Minister.
4. The main cause and the temporary injunction application are in danger of being rendered nugatory.
5. It is just, fair and equitable that the orders sought be granted.'''),
 ('Date and issue', '''DATED at [place] this [day] of [month], 2022.

____________________________
COUNSEL FOR THE APPLICANT

GIVEN under my hand and the seal of this Honourable Court this [day] of [month], 2022.

____________________________
DEPUTY REGISTRAR

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]'''),
 ('Affidavit caption', CAPTION + 'AFFIDAVIT IN SUPPORT'),
 ('Affidavit', '''I, ZZZZ, of c/o MMMM Advocates, [address withheld], do hereby swear and state as follows:

1. THAT I am an adult Ugandan of sound mind, the Managing Director of the Applicant company, well versed with the facts of this matter, and I swear this affidavit in that capacity.

2. THAT the Applicant is a limited liability company licensed to import milled rice from the United Republic of Tanzania without paying VAT of 18% until 30 June 2022.

3. THAT the 1st Respondent is the legal representative of the Government of Uganda and legal adviser of the Ministry of Trade, Industry and Co-operatives, which issues import permits.

4. THAT the 2nd Respondent is the government revenue collection agency responsible for enforcing, assessing, collecting and accounting for taxes imposed in Uganda.

5. THAT I have a substantive application pending hearing before this Honourable Court, fixed for hearing on [date].

6. THAT by letter dated 11 March 2022 the 1st Respondent's agent directed the 2nd Respondent to exclude the Applicant from the list of companies cleared by the Minister. The directive is challenged in Miscellaneous Cause No. [number] of 2022.

7. THAT the Applicant risks being condemned unheard should the 1st Respondent's agent force implementation of the impugned directive to the 2nd Respondent.

8. THAT if the interim order is not granted, the applications and the main cause commenced in this Honourable Court shall be rendered nugatory.

9. THAT it is just, fair and equitable that an interim order be granted pending hearing of the application for a temporary injunction.

10. THAT my lawyers, MMMM Advocates, have informed me, which information I believe to be true, that:

(a) The application for a temporary injunction and the main cause have a high likelihood of success.
(b) The Respondents will not be inconvenienced if the order sought is granted.
(c) If the order is not granted, the Applicant will suffer irreparable damage.
(d) It is in the interest of justice that the application be granted.

11. THAT I swear this affidavit in support of the application for an interim order.

12. THAT what is stated herein is true to the best of my knowledge and understanding save for the information in paragraph 10, whose source I have disclosed.'''),
 ('Jurat', '''SWORN by ZZZZ at [place]
this [day] of [month], 2022.

____________________________
DEPONENT

BEFORE ME:
____________________________
COMMISSIONER FOR OATHS

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]'''),
 ('Evidence caption', CAPTION + 'SUMMARY OF EVIDENCE'),
 ('Evidence and lists', '''The Applicant shall adduce evidence that the directive in the letter dated 11 March 2022 excludes it from the companies cleared by the Minister, that it challenges the directive in the main cause and risks being condemned unheard if the directive is implemented, and that it shall suffer irreparable loss and the main cause be rendered nugatory if this application is not granted.

LIST OF WITNESSES

1. [Witness name to be verified].
2. Others with leave of Court.

LIST OF DOCUMENTS

1. [Documents to be identified].
2. Others with leave of Court.

LIST OF AUTHORITIES

1. The Constitution of the Republic of Uganda, 1995.
2. The Judicature Act.
3. The Civil Procedure Act.
4. The Trade Licensing Act and applicable instruments.
5. The External Trade Act.
6. The Contracts Act, 2010.
7. Applicable East African Community customs instruments.
8. The Judicature (Judicial Review) Rules.
9. Case law and others with leave of Court.

DATED at [place] this [day] of [month], 2022.

____________________________
COUNSEL FOR THE APPLICANT

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]''')]
