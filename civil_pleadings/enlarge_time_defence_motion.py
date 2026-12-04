"""Notice of motion, affidavit and summary of evidence for enlargement of time to file a written statement of defence."""

CAPTION_TEMPLATE = '''THE REPUBLIC OF UGANDA
IN {{court}}
MISCELLANEOUS APPLICATION NO. {{application number}}
(ARISING OUT OF CIVIL SUIT NO. {{underlying suit number}})

{{applicant}} .................................. APPLICANT
VERSUS
{{respondent}} .................................. RESPONDENT

'''
SECTIONS = [
 ('Motion caption', CAPTION_TEMPLATE + 'NOTICE OF MOTION\n(Under {{procedural basis}})', 'Verify the court, the underlying suit, the parties and the procedural basis.'),
 ('Orders sought', 'TAKE NOTICE that this Honourable Court shall be moved on {{hearing date and time}} or soon thereafter as counsel for the Applicant can be heard on an application for orders that:\n\na) {{enlarge time}}.\nb) {{adopt filed defence}}.\nc) {{costs}}.', 'Identify the time limit to be enlarged and the written statement already on the record to be adopted.'),
 ('Grounds', 'TAKE FURTHER NOTICE that the grounds of this application, which are more specifically set out in the affidavit of {{deponent}}, the Applicant herein, sworn in support of this application and annexed hereto, are that -\n\n(i) {{attendance and non-service}}.\n(ii) {{served but unable to file}}.', 'State the attendance, service and inability to file; distinguish the application from a review on the merits.'),
 ('Date and issue', 'DATED at {{place and date}}.\n\n____________________________\nCOUNSEL FOR THE APPLICANT\n\nGIVEN under my hand and the seal of this Honourable Court this {{issue date}}.\n\n____________________________\nREGISTRAR\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Verify issue, notice and service requirements.'),
 ('Affidavit caption', CAPTION_TEMPLATE + 'AFFIDAVIT IN SUPPORT OF APPLICATION', 'Match the motion and the underlying suit.'),
 ('Affidavit', 'I, {{deponent}} care of {{service address}} do hereby solemnly make oath and state as hereunder:\n\n1. THAT I am {{capacity}}.\n\n2. THAT {{service}}.\n\n3. THAT {{initial uncertainty}}.\n\n4. THAT {{advice sought}}.\n\n5. THAT {{financial circumstances}}. {{assistance letters}}\n\n6. THAT {{hardship borne}}.\n\n7. THAT {{summons for directions}}.\n\n8. THAT {{assistance sought}}.\n\n9. THAT {{advice on delay}}.\n\n10. THAT {{substantive defence}}. {{proposed wsd}}\n\n11. THAT {{anxiety to defend}}.\n\n12. THAT {{no prejudice}}.\n\n13. THAT {{swearing for enlargement and adoption}}.\n\n14. THAT {{truth and sources}}.', 'Verify service, the circumstances of non-filing, the proposed written statement and the prejudice if time is not enlarged; attach supporting correspondence and the written statement.'),
 ('Jurat', 'SWORN at {{jurat place}} this {{jurat date}} by me the said {{deponent}}.\n\n____________________________\nDEPONENT\n\nBEFORE ME:\n____________________________\nCOMMISSIONER FOR OATHS\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Complete only upon an actual oath before an authorised officer.'),
 ('Summary of evidence', CAPTION_TEMPLATE + 'SUMMARY OF EVIDENCE\n\nThe Applicant was served with the summons and plaint in the underlying suit. The Applicant did not have the financial resources to file a defence.\n\nThe Applicant has a substantive defence to the Respondent\'s claim.\n\nWITNESSES\nEvidence by affidavit.\n\nLIST OF DOCUMENTS\nAny documents with the leave of Court.\n\nLIST OF AUTHORITIES\n1. The Civil Procedure Act.\n2. The Civil Procedure Rules.\n3. Any other authorities as may be relied upon by leave of Court.\n\nDATED at {{place and date}}.\n\n____________________________\nCOUNSEL FOR THE APPLICANT', 'State the evidence, witnesses, documents and authorities relied upon.')]

CAPTION = '''THE REPUBLIC OF UGANDA
IN THE HIGH COURT OF UGANDA AT [COURT STATION]
(CIVIL DIVISION)
MISCELLANEOUS APPLICATION NO. [NUMBER] OF 2026
(ARISING OUT OF CIVIL SUIT NO. [NUMBER] OF 2026)

CCCC ........................................... APPLICANT/DEFENDANT
VERSUS
YYYY ........................................... RESPONDENT/PLAINTIFF

'''
EXAMPLE = [
 ('Motion caption', CAPTION + 'NOTICE OF MOTION\n(Under section 98 of the Civil Procedure Act and Order 51 rule 6 of the Civil Procedure Rules)'),
 ('Orders sought', '''TAKE NOTICE that this Honourable Court shall be moved on the [day] of [month], 2026 at [time] o'clock in the fore/afternoon or soon thereafter as counsel for the Applicant can be heard on an application for orders that:

a) This Honourable Court doth enlarge/extend the time within which the Applicant may file her Written Statement of Defence.
b) This Honourable Court doth adopt the Applicant's Written Statement of Defence filed in this Honourable Court.
c) The costs of this application be in the cause.'''),
 ('Grounds', '''TAKE FURTHER NOTICE that the grounds of this application, which are more specifically set out in the affidavit of the Applicant, sworn in support of this application and annexed hereto, are that -

(i) The Applicant has appeared at Court for the summons for directions, but was not so served with the hearing dates by the Plaintiff.
(ii) The Applicant was served but did not have the financial resources to file her defence.'''),
 ('Date and issue', '''DATED at [place] this [day] of [month], 2026.

____________________________
COUNSEL FOR THE APPLICANT

GIVEN under my hand and the seal of this Honourable Court this [day] of [month], 2026.

____________________________
REGISTRAR

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]'''),
 ('Affidavit caption', CAPTION + 'AFFIDAVIT IN SUPPORT OF APPLICATION'),
 ('Affidavit', '''I, CCCC, care of MMMM Advocates, [address withheld] do hereby solemnly make oath and state as hereunder:

1. THAT I am an adult Ugandan of sound mind and a defendant in this suit.

2. THAT I was served with summons to enter appearance in the main suit.

3. THAT I was initially uncertain about the nature of the documents that had been served on me and sought clarification from the relevant authorities.

4. THAT I was advised to engage a lawyer to help me respond to the suit, but I did not have the money to do so at that time.

5. THAT my financial circumstances did not allow me to engage a lawyer when I needed to file my defence. Copies of correspondence evidencing the steps taken to engage assistance are herewith Attached Hereto and Marked Annexure A and B, respectively.

6. THAT my available resources were exhausted meeting pressing personal and family obligations, and I was completely unable to hire a lawyer.

7. THAT sometime in July, a co-defendant informed me that the matter was coming up for summons for directions and asked me to attend court; I did not have transport, so that co-defendant helped me attend.

8. THAT the co-defendant also informed me that a lawyer had offered to render some initial assistance without charge and advised me to ask for that assistance, which I did.

9. THAT I eventually met counsel who confirmed that they would render some initial assistance only, without charging, and informed me that the time for filing my defence had already passed and that I needed to apply to Court for an extension of time within which to file my defence.

10. THAT I have a substantive defence to the Plaintiff's claim and a preliminary objection, as set out in my proposed Written Statement of Defence, which is herewith Attached Hereto and Marked Annexure C.

11. THAT I am anxious to defend myself against the Plaintiff and to exercise my constitutional right to have my side of the case heard by this Honourable Court.

12. THAT I verily believe that no injustice or prejudice will be occasioned to the Respondent if my Written Statement of Defence is accepted and adopted by this Honourable Court.

13. THAT this affidavit is sworn in support of my application for the enlargement/extension of time within which I may file my Written Statement of Defence and for the adoption by this Honourable Court of the Written Statement of Defence which is on court record.

14. THAT all what is sworn hereinabove is true to the best of my knowledge and belief, save for the contents of paragraphs 7 and 8, which are based on information from the co-defendant, which I verily believe to be correct and truthful.'''),
 ('Jurat', '''SWORN at [place] this [day] of [month], 2026 by me the said CCCC.

____________________________
DEPONENT

BEFORE ME:
____________________________
COMMISSIONER FOR OATHS

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]'''),
 ('Summary of evidence', '''SUMMARY OF EVIDENCE

The Applicant was served with the summons and plaint in this case. She did not have the financial resources to file a defence.

The Applicant has a substantive defence to the Respondent's claim.

WITNESSES
Evidence by affidavit.

LIST OF DOCUMENTS
Any documents with the leave of Court.

LIST OF AUTHORITIES
1. The Civil Procedure Act.
2. The Civil Procedure Rules.
3. Any other authorities as may be relied upon by leave of Court.

DATED at [place] this [day] of [month], 2026.

____________________________
COUNSEL FOR THE APPLICANT''')]
