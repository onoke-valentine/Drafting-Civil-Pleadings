"""Notice of motion and supporting affidavit for stay pending revision."""

CAPTION_TEMPLATE = '''THE REPUBLIC OF UGANDA
IN {{court}}
MISCELLANEOUS APPLICATION NO. {{application number}}
(Arising from {{revision cause}})
(Arising from {{lower court and claim}})

{{applicant}} ............................ APPLICANT
VERSUS
{{respondent}} ........................... RESPONDENT

'''
SECTIONS = [
 ('Motion caption', CAPTION_TEMPLATE + 'NOTICE OF MOTION\n(Under {{procedural basis}})', 'Verify jurisdiction, procedural basis and all case numbers.'),
 ('Hearing and relief', 'TAKE NOTICE that this Honourable Court shall be moved on {{hearing date and time}} or soon thereafter as counsel for the Applicant can be heard for orders that:\n\n1. {{stay order and duration}}.\n2. {{costs}}.', 'Identify the judgment or orders and the proceedings pending whose determination the stay is sought.'),
 ('Grounds', 'TAKE FURTHER NOTICE that the grounds are contained in {{supporting affidavit}}, which shall be read and relied upon at the hearing, but briefly are:\n\n(a) {{claim and judgment}}.\n(b) {{revision and risk}}.\n(c) {{execution steps}}.\n(d) {{substantial loss}}.\n(e) {{delay}}.\n(f) {{prejudice and security}}.\n(g) {{interests of justice}}.', 'Plead supported grounds and verify whether security is required or proposed under current law.'),
 ('Date and issue', 'DATED at {{place and date}}.\n\n____________________________\nCOUNSEL FOR THE APPLICANT\n\nGIVEN under my hand and seal this {{issue date}}.\n\n____________________________\n{{court officer}}\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Verify notice, issue and service requirements.'),
 ('Affidavit caption', CAPTION_TEMPLATE + 'AFFIDAVIT IN SUPPORT OF MOTION', 'Ensure the application and underlying proceedings match the motion.'),
 ('Affidavit', 'I, {{deponent}} of {{address}}, do solemnly make oath and state:\n\n1. THAT {{capacity and personal knowledge}}.\n\n2. THAT {{claim, judgment and availability of judgment}}.\n\n3. THAT {{revision grounds and status}}. {{revision annexure}}.\n\n4. THAT {{judgment date and execution notice}}. {{notice annexure}}.\n\n5. THAT {{evidence of substantial loss}}.\n\n6. THAT {{delay and disclosed advice}}.\n\n7. THAT {{prejudice and security}}.\n\n8. THAT {{further advice and source}}.\n\n9. THAT {{purpose and truth statement}}.', 'Set out material facts and evidence, distinguish legal advice from personal knowledge, and attach only genuine, correctly marked annexures.'),
 ('Jurat', 'SWORN / AFFIRMED by {{deponent}} at {{jurat place and date}}.\n\n____________________________\nDEPONENT\n\nBEFORE ME:\n____________________________\nCOMMISSIONER FOR OATHS\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Complete only on actual execution before an authorised officer.'),
 ('Evidence caption', CAPTION_TEMPLATE + "APPLICANT'S SUMMARY OF EVIDENCE", 'Match the captions and the proceedings.'),
 ('Evidence and lists', '{{summary of evidence}}\n\nLIST OF WITNESSES\n\n{{witnesses}}\n\nLIST OF DOCUMENTS\n\n{{documents}}\n\nLIST OF AUTHORITIES\n\n{{authorities}}\n\nDATED at {{place and date}}.\n\n____________________________\nCOUNSEL FOR THE APPLICANT\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Identify actual witnesses and documents and verify relevant current law and authorities.')]

CAPTION = '''THE REPUBLIC OF UGANDA
IN THE HIGH COURT OF UGANDA AT [COURT STATION]
(CIVIL DIVISION)
MISCELLANEOUS APPLICATION NO. [NUMBER] OF 2022
(Arising from Revision Cause No. [NUMBER] of 2022)
(Arising from Small Claim No. [NUMBER] of 2022 in the Chief Magistrate's Court at [STATION])

XXXX ..................................... APPLICANT
VERSUS
YYYY ..................................... RESPONDENT

'''
EXAMPLE = [
 ('Motion caption', CAPTION + 'NOTICE OF MOTION\n(Under Order 43 rule 4(1) and Order 52 rules 1 and 3 of the Civil Procedure Rules, and sections 5, 92 and 98 of the Civil Procedure Act)'),
 ('Hearing and relief', '''TAKE NOTICE that this Honourable Court shall be moved on the [day] of [month], 2022 at [time] in the fore/afternoon or soon thereafter as counsel for the Applicant can be heard on an application for orders that:

1. An order issue against the Respondent to stay execution of the orders against the Applicant in Small Claim No. [number] of 2022 until final determination of Revision Cause No. [number] of 2022.
2. Costs of this application be provided for.'''),
 ('Grounds', '''TAKE FURTHER NOTICE that the grounds upon which this application is based are contained in the affidavit of XXXX, the Applicant, which shall be read and relied upon at the hearing, but briefly are:

(a) The Respondent sued the Applicant for recovery of UGX 3,450,000 in rent monies and judgment was entered in the Respondent's favour.
(b) The Applicant has filed a revision cause in this Honourable Court which will be rendered nugatory if this application is not granted.
(c) A notice to show cause why execution should not issue has already been issued against the Applicant.
(d) The Applicant stands to suffer substantial and irreparable loss if stay is not granted.
(e) The application has been made without unreasonable delay.
(f) The Respondent will not be prejudiced if stay is granted.
(g) It is in the interests of justice that the application be allowed.'''),
 ('Date and issue', '''DATED at [place] this [day] of [month], 2022.

____________________________
COUNSEL FOR THE APPLICANT

GIVEN under my hand and the seal of this Honourable Court this [day] of [month], 2022.

____________________________
DEPUTY REGISTRAR

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]'''),
 ('Affidavit caption', CAPTION + 'AFFIDAVIT IN SUPPORT OF MOTION'),
 ('Affidavit', '''I, XXXX, of c/o MMMM Advocates, [address withheld], do solemnly make oath and state as follows:

1. THAT I am an adult Ugandan of sound mind, the Applicant in this matter, fully conversant with its factual matters, and swear this affidavit in that capacity.

2. THAT the Respondent filed Small Claim No. [number] of 2022 against me for recovery of UGX 3,450,000 and judgment was entered in the Respondent's favour. A copy of the judgment or orders shall be availed at the hearing or as soon as certified by the Court.

3. THAT I have filed an application for revision in the High Court, Civil Division, on the ground that the learned trial magistrate acted without jurisdiction. The application shall be rendered nugatory if this application is not granted. A copy is Attached Hereto and Marked Annexure A.

4. THAT judgment was delivered on [date to be verified] and a notice to show cause has already been issued against me. A copy is Attached Hereto and Marked Annexure B.

5. THAT I have been informed by my lawyers, MMMM Advocates, which information I believe to be true, that this application has been filed without unreasonable delay.

6. THAT the Respondent shall not be prejudiced by an order of this Honourable Court granting this application for stay of execution.

7. THAT it is in the interests of justice that this Honourable Court grants the application.

8. THAT I am further informed by my lawyers, MMMM Advocates, which information I believe to be true, that this Honourable Court can in these circumstances intervene and grant an application for stay of execution.

9. THAT I swear this affidavit in support of my application for stay of execution in Small Claim No. [number] of 2022.

10. THAT what is stated above is true and correct to the best of my knowledge and belief save for information whose sources are disclosed.'''),
 ('Jurat', '''SWORN by XXXX at [place]
this [day] of [month], 2022.

____________________________
DEPONENT

BEFORE ME:
____________________________
COMMISSIONER FOR OATHS

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]'''),
 ('Evidence caption', CAPTION + "APPLICANT'S SUMMARY OF EVIDENCE"),
 ('Evidence and lists', '''At the hearing the Applicant shall adduce evidence to show that the revision cause shall be rendered nugatory if this application is not granted.

LIST OF WITNESSES

1. The Applicant.
2. Additional witnesses with leave of Court.

LIST OF DOCUMENTS

1. Revision cause application.
2. Notice to show cause.
3. Others with leave of Court.

LIST OF AUTHORITIES

1. The Constitution of the Republic of Uganda, 1995 as amended.
2. The Civil Procedure Act.
3. The Civil Procedure Rules.
4. The Evidence Act.
5. Common law and doctrines of equity.
6. Relevant case law.
7. Additional authorities with leave of Court.

DATED at [place] this [day] of [month], 2022.

____________________________
COUNSEL FOR THE APPLICANT

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]''')]
