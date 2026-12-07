"""Judgment creditor's affidavit in reply opposing a stay of execution at the execution stage."""

CAPTION_TEMPLATE = '''THE REPUBLIC OF UGANDA
IN {{court}}
CIVIL MISC. APPLICATION NO. {{application number}}
(ARISING FROM {{execution application}})
(ALL ARISING FROM {{underlying suit}})

{{applicant}} .......................... APPLICANT
VERSUS
{{respondent}} .......................... RESPONDENT

'''
SECTIONS = [
 ('Caption', CAPTION_TEMPLATE + 'AFFIDAVIT IN REPLY', 'Verify the court, the application number, the execution application and the underlying suit from which all arise; confirm how the Respondent (judgment creditor) is named and described.'),
 ('Introduction', 'I, {{deponent}}, of c/o {{respondent advocates}}, do solemnly swear and state as follows:\n\n1. That I am {{deponent capacity}} of the Respondent, and I swear this affidavit in that capacity.\n\n2. That with the help of the Respondent\'s {{legal officer title}}, {{legal officer}}, I have read and understood the Applicant\'s Application with its affidavit in support, and I reply as follows.', 'Identify the deponent and capacity; name the legal officer whose assistance was used; confirm the application and supporting affidavit were read before replying.'),
 ('Preliminary objection and general denial', '3. That I have been informed by the said Respondent\'s {{legal officer title}}, {{legal officer}}, whose information I verily believe to be true, that the Applicant\'s application is frivolous and vexatious, it lacks merit, and at the hearing the Respondent shall raise a preliminary objection to that effect.\n\n4. That the contents of Paragraph 1 of the affidavit supporting the application are noted.\n\n5. That in specific reply to Paragraphs {{replied paragraphs 1}} of the Applicant\'s affidavit in support of the Application, I have been informed by the Respondent\'s {{legal officer title}}, {{legal officer}}, whose information I verily believe to be true, that the said application is meritless.\n\n6. That in specific reply to Paragraph {{replied paragraph 2}} of the Applicant\'s affidavit in support of his application, I have been informed by the Respondent\'s {{legal officer title}}, {{legal officer}}, whose information I verily believe to be true, that there is no likelihood of success on the part of the Applicant in the said application whatsoever.', 'State the preliminary objection expressly; answer every paragraph of the supporting affidavit paragraph by paragraph; attribute information from others to its source and state the deponent\'s belief.'),
 ('Service and the decree under execution', '7. That the contents of Paragraphs {{replied paragraphs 3}} of the affidavit supporting the application are noted and the Respondent is entitled to recover its moneys.\n\n8. That in specific reply to Paragraph {{replied paragraph 4}} of the affidavit supporting the application, I have been informed by the Respondent\'s {{legal officer title}}, {{legal officer}}, whose information I verily believe to be true, that the Applicant was duly and effectively served with summons, the basis upon which Court entered a decree against him.\n\n9. That contents of Paragraphs {{replied paragraphs 5}} of the affidavit supporting the application are noted.', 'Attack the premise of the application: show service, the decree entered on that basis and the entitlement to execute; attach proof of service and the decree where available.'),
 ('Guarantee and the underlying credit', '10. That in specific answer to Paragraph {{replied paragraph 6}} of the affidavit supporting the application, the Applicant guaranteed {{principal debtor}} (the 1st Defendant in {{underlying suit}}) while he was acquiring the {{facility description}} from the Respondent. Hereto attached is a copy of the {{facility documents}} marked "A".', 'Identify the principal debtor and the underlying facility; attach the guarantee and the loan documents; show the applicant\'s liability as guarantor.'),
 ('Abuse of process and motive', '11. That I have been informed by the Respondent\'s {{legal officer title}}, {{legal officer}}, whose information I verily believe to be true, that the instant application is a gross abuse of Court process instituted in bad faith to waste Court\'s time.\n\n12. That I have further been informed by the Respondent\'s {{legal officer title}}, {{legal officer}}, whose information I verily believe to be true, that the instant application was instituted in bad faith to prevent the Respondent from recovering its {{facility description}} from the Applicant, which adversely affects the Respondent\'s business and disrupts its service to the larger community.', 'State the bad-faith and abuse-of-process grounds with particulars (timing, conduct, effect on the judgment creditor); avoid bare conclusions.'),
 ('Prayers', '13. That it is in the interest of justice and fairness that this Honourable Court dismisses the instant application.\n\n14. That I pray this Honourable Court awards costs of the application to the Respondent.\n\n15. That it is in the interest of justice and fairness that this Honourable Court allows execution to proceed against the Applicant.\n\n16. That whatever I have stated herein is true and correct to the best of my knowledge and belief save for those paragraphs whose source of information has been disclosed herein.', 'Prayers must mirror the relief the judgment creditor needs: dismissal, costs and leave to execute; include the source-of-information saving clause.'),
 ('Summary of evidence', CAPTION_TEMPLATE + 'SUMMARY OF EVIDENCE\n\nAt the hearing, the Respondent shall lead evidence to prove that the instant application is frivolous and vexatious and that there are no grounds to warrant a stay of execution; that Court should dismiss the application and allow execution against the Applicant.\n\nLIST OF WITNESSES\n1. {{witness 1}}.\n2. Any other witness with leave of Court.\n\nLIST OF DOCUMENTS\n1. {{document 1}} (loan/facility documents).\n2. The decree.\n3. {{document 3}} (applicant\'s account statement).\n4. Any other document with leave of Court.\n\nLIST OF AUTHORITIES\n1. The Constitution of the Republic of Uganda.\n2. The Civil Procedure Act.\n3. The Evidence Act.\n4. The Contracts Act.\n5. The Civil Procedure Rules.\n6. The Mortgage Act.\n7. The Micro Finance Deposit-Taking Institutions (Registered Societies) Regulations.\n8. Case law (name each authority relied on, with its citation; verify currency and relevance before filing).\n9. Any other authorities with leave of Court.\n\nDATED at {{place}} this {{day}} day of {{month}}, {{year}}.\n\n____________________________\nCOUNSEL FOR THE RESPONDENT\n\nDRAWN & FILED BY:\n{{filing details}}', 'Keep the witness, document and authority lists accurate; the list must name each authority relied on with its citation - a bare "Case law" line is not a list of authorities; verify the current editions, rule numbering and the instruments applicable to the creditor (e.g. deposit-taking institutions) before filing.'),
 ('Jurat', 'SWORN at {{place}} this {{day}} day of {{month}}, {{year}}.\nBy the said {{deponent}}.\n\n____________________________\nDEPONENT\n\nBEFORE ME:\n____________________________\nCOMMISSIONER FOR OATHS\n\nDrawn & filed by:\n{{filing details}}', 'Complete only upon an actual oath or affirmation before an authorised officer.'),
 ('Annexures', 'A. The {{facility documents}} (facility agreement, guarantee and security documents), certified as true copies.\nB. The decree in {{underlying suit}}.\nC. The Applicant\'s loan account statement.\n\nEach annexure must be marked and referred to in the affidavit by letter.', 'Mark annexures consecutively; certify true copies where required; ensure the annexed decree matches the relief recited.')]

CAPTION = '''THE REPUBLIC OF UGANDA
IN THE CHIEF MAGISTRATE'S COURT OF [COURT STATION]
CIVIL MISC. APPLICATION NO. [NUMBER] OF 2026
(ARISING FROM EXECUTION APPLICATION NO. [NUMBER] OF 2026)
(ALL ARISING FROM CIVIL SUIT NO. [NUMBER] OF 2019)

AAAA .................................. APPLICANT
VERSUS
BBBB SACCO LTD ...................... RESPONDENT

'''
EXAMPLE = [
 ('Caption', CAPTION + 'AFFIDAVIT IN REPLY'),
 ('Introduction', '''I DDDD of c/o M/S BBBB SACCO - Legal Department, do hereby solemnly swear and state as follows;

1. THAT I am a female adult Ugandan of sound mind, the Respondent's Manager at its [branch] Branch.

2. THAT with the help of the Respondent's Head of Legal, CCCC, I have read the Applicant's Application with its affidavit in support and I understood it and thus I reply as follows.'''),
 ('Preliminary objection and general denial', '''3. THAT I have been informed by the said Respondent's Head of Legal, CCCC, whose information I verily believe to be true, that the Applicant's application is frivolous and vexatious, it lacks merit, and at the hearing the Respondent shall raise a preliminary objection to that effect.

4. THAT the contents of Paragraph 1 of the affidavit supporting the Application are noted.

5. THAT in specific reply to Paragraphs 2 & 3 of the Applicant's affidavit in support of the Application, I have been informed by Respondent's Head of Legal, CCCC, whose information I verily believe to be true, that the two Applicant's applications are meritless.

6. THAT in specific reply to Paragraph 4 of the Applicant's affidavit in support of his application, I have been informed by the Respondent's Head of Legal, CCCC, whose information I verily believe to be true, that there is no any likelihood of success on the part of the Applicant in the above applications whatsoever.'''),
 ('Service and the decree under execution', '''7. THAT contents of Paragraphs 5 & 6 of the affidavit supporting the application are noted and the Respondent is entitled to recover its moneys.

8. THAT in specific reply to Paragraph 7 of the affidavit supporting the application, I have been informed by the Respondent's Head of Legal, CCCC, whose information I verily believe to be true, that the Applicant was duly and effectively served with summons, the basis upon which Court entered a decree against him.

9. THAT contents of Paragraph 8 of the affidavit supporting the application are noted.'''),
 ('Guarantee and the underlying credit', '''10. THAT in specific answer to Paragraph 9 of the affidavit supporting the application, the Applicant guaranteed EEEE (the 1st Defendant in Civil Suit No. [NUMBER] of 2019) while he was acquiring the loan from the Respondent. (Hereto attached is a copy of the loan documents marked "A").'''),
 ('Abuse of process and motive', '''11. THAT I have been informed by the Respondent's Head of Legal, CCCC, whose information I verily believe to be true, that the instant application is a gross abuse of Court process instituted in bad faith to waste Court's time.

12. THAT I have further been informed by the Respondent's Head of Legal, CCCC, whose information I verily believe to be true, that the instant application was instituted in bad faith to prevent Respondent from recovering its loan from the Applicant which adversely affects the Respondent's business and disrupting its service to the larger community.'''),
 ('Prayers', '''13. THAT it is in the interest of justice and fairness that this Honorable Court dismisses the instant application.

14. THAT I pray this Honorable Court awards costs of the application to the Respondent.

15. THAT it is in the interest of justice and fairness that this Honorable Court allows execution to proceed against the Applicant.'''),
 ('Summary of evidence', CAPTION + '''SUMMARY OF EVIDENCE

At the trial, the Respondent shall lead evidence to prove that the instant application is frivolous and vexatious and that there are no grounds to warrant stay execution. And that Court should dismiss the instant application and further okay execution against the Applicant.

LIST OF WITNESSES
1. DDDD.
2. Others witnesses with leave of Court.

LIST OF DOCUMENTS
Loan Documents.
Decree
Applicant's Loan Account Statement.
Others with leave of this Court.

LIST OF AUTHORITIES
1. The Constitution of the Republic of Uganda, 1995.
2. The Civil Procedure Act, Cap.282.
3. The Evidence Act, Cap.8.
4. The Contracts Act, Cap. 284.
5. The Civil Procedure Rules S.I.71-1 (as amended).
6. The Mortgage Act, Cap. 239.
7. The Micro Finance Deposit Taking Institutions (Registered Societies) Regulations, 2023.
8. Case law (as recorded in the filing; name the authorities actually relied on and verify each before filing)
9. Any other authorities with leave of Court.

Dated at [COURT STATION], this .... Day of ... 2026.

____________________________
(Counsel for the Respondent)

DRAWN & FILED BY:
BBBB SACCO - Legal Department'''),
 ('Jurat', '''SWORN at [COURT STATION], this .... day of ... 2026
By the said,

DDDD

____________________________
DEPONENT

BEFORE ME:
____________________________
COMMISSIONER FOR OATHS'''),
 ('Annexures', '''A. The loan documents (facility agreement, guarantee and security documents), certified as true copies.
B. The decree in Civil Suit No. [NUMBER] of 2019.
C. The Applicant's loan account statement.''')]
