"""Notice of motion and supporting affidavit to set aside an ex parte order and proceedings for non-service of hearing notices."""

CAPTION_TEMPLATE = '''THE REPUBLIC OF UGANDA
IN {{court}}
MISCELLANEOUS APPLICATION NO. {{application number}}
(ARISING FROM CIVIL SUIT NO. {{underlying suit number}})

{{applicant}} .................................. APPLICANT
VERSUS
{{respondent}} .................................. RESPONDENT

'''
SECTIONS = [
 ('Motion caption', CAPTION_TEMPLATE + 'NOTICE OF MOTION\n(Under {{procedural basis}})', 'Verify the court station where the suit is pending, the suit number, the parties and the procedural basis.'),
 ('Orders sought', 'TAKE NOTICE that this Honourable Court shall be moved on {{hearing date and time}} or soon thereafter as counsel for the Applicant shall move Court to be heard for orders that:\n\n1. {{set aside ex parte}}.\n2. {{inter parte hearing}}.\n3. {{costs}}.', 'Identify the ex parte order and proceedings to be set aside and the suit to be heard inter parte.'),
 ('Grounds', 'TAKE FURTHER NOTICE that the grounds of this application are supported by an affidavit sworn by {{deponent}}, which shall be read and relied on at the hearing but briefly are:\n\n1. {{attendance history}}.\n2. {{indisposed hearing}}.\n3. {{promise of new date}}.\n4. {{non-service of hearing notice}}.\n5. {{good defence}}.\n6. {{no notification of ex parte hearing}}.\n\nIt is just, fair and equitable that the said orders be set aside and the Applicant be accorded a fair hearing.', 'State the attendance history, the adjourned date, the failure to serve a hearing notice and the defence; do not allege bad faith without evidence.'),
 ('Date and issue', 'DATED at {{place and date}}.\n\n____________________________\nCOUNSEL FOR THE APPLICANT\n\nGIVEN under my hand and seal of this Honourable Court this {{issue date}}.\n\n____________________________\nREGISTRAR\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Verify issue, notice and service requirements.'),
 ('Affidavit caption', CAPTION_TEMPLATE + 'AFFIDAVIT IN SUPPORT', 'Match the motion and the underlying suit.'),
 ('Affidavit', 'I, {{deponent}} of {{address}} do hereby make oath and state as follows:\n\n1. THAT I am {{capacity}}.\n\n2. THAT {{presence and adjournment}}.\n\n3. THAT {{objection letter}}. {{annexure}}.\n\n4. THAT {{indisposed hearing}}.\n\n5. THAT {{promise of new date}}.\n\n6. THAT {{non-service}}.\n\n7. THAT {{prior notices}}. {{annexure}}.\n\n8. THAT {{cause list}}.\n\n9. THAT {{ECCMIS check}}.\n\n10. THAT {{second ECCMIS check}}.\n\n11. THAT {{ECCMIS outage}}. {{annexure}}.\n\n12. THAT {{notices section}}.\n\n13. THAT {{no affidavit of service}}.\n\n14. THAT {{willingness to prosecute}}.\n\n15. THAT {{estoppel defence}}. {{annexure}}.\n\n16. THAT {{prayer for set aside}}.\n\n17. THAT {{just fair and equitable}}.\n\n18. THAT {{swearing for set aside}}.\n\n19. THAT {{truth}}.', 'Verify the hearing history, cause-list and ECCMIS entries, the absence of a hearing notice and the deed on estoppel; attach genuine notices and correspondence.'),
 ('Jurat', 'SWORN at {{jurat place}} this {{jurat date}} by the said {{deponent}}.\n\n____________________________\nDEPONENT\n\nBEFORE ME:\n____________________________\nCOMMISSIONER FOR OATHS\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Complete only upon an actual oath before an authorised officer.')]

CAPTION = '''THE REPUBLIC OF UGANDA
IN THE HIGH COURT OF UGANDA AT [COURT STATION]
MISCELLANEOUS APPLICATION NO. [NUMBER] OF 2026
(ARISING FROM CIVIL SUIT NO. 77 OF 2023)

XXXX STEEL LIMITED .............................. APPLICANT
VERSUS
YYYY ................................................... RESPONDENT

'''
EXAMPLE = [
 ('Motion caption', CAPTION + 'NOTICE OF MOTION\n(Brought under sections 83 and 98 of the Civil Procedure Act, Cap 282, and Order 9 rule 27 of the Civil Procedure Rules, S.I. 71-1)'),
 ('Orders sought', '''TAKE NOTICE that this Honourable Court shall be moved on the [day] of [month], 2026 at [time] o'clock in the fore/afternoon or soon thereafter as counsel for the Applicant shall move Court to be heard for orders that:

1. The ex parte order and proceedings of this Honourable Court in Civil Suit No. 77 of 2023 be set aside.
2. Civil Suit No. 77 of 2023 be heard inter parte.
3. Costs be provided for.'''),
 ('Grounds', '''TAKE FURTHER NOTICE that the grounds of this application are supported by an affidavit sworn by CCCC, which shall be read and relied on at the hearing but briefly are:

1. The Applicant has at all material times been interested in hearing its case and has attended Court on all occasions whenever summoned by this Honourable Court.
2. The last time the matter came up for hearing on the 3rd day of September 2026 at 9:00 am, the learned trial Judge was indisposed.
3. The Applicant's counsel agreed with counsel for the Respondent that he would serve him with a new date in case one was granted by the Court.
4. The Respondent's counsel never served the Applicant with hearing notices related to the new date.
5. The Applicant has a good defence of estoppel and denies any negligence alleged by the Respondent and is willing to lead evidence to support its case.
6. The Applicant did not attend Court because it was never notified of the upcoming session on the 1st day of October 2026 when the matter was heard ex parte.

It is just, fair and equitable that the said orders be set aside and the Applicant be accorded a fair hearing.'''),
 ('Date and issue', '''DATED at [place] this [day] of [month], 2026.

____________________________
COUNSEL FOR THE APPLICANT

GIVEN under my hand and seal of this Honourable Court this [day] of [month], 2026.

____________________________
REGISTRAR

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]'''),
 ('Affidavit caption', CAPTION + 'AFFIDAVIT IN SUPPORT'),
 ('Affidavit', '''I, CCCC, of c/o MMMM Advocates, [address withheld] do hereby make oath and state as follows:

1. I am a male adult Ugandan of sound mind, an Advocate of the High Court, practicing with MMMM Advocates and well knowledgeable about the facts relating to the conduct of this matter before this Honourable Court.

2. I was present when the matter came up before the Court on the 18th day of August 2026 and was adjourned to the 3rd day of September 2026 at 9:00 am.

3. I recall vividly that I wrote to this Honourable Court informing it that I intended to raise an objection that the Plaintiff's claim was barred by the law of estoppel. A copy of the letter is Attached Hereto and Marked Annexure A.

4. On the 3rd day of September 2026, I was at Court by 9:00 am and I was later notified by the clerk that the judge was indisposed. There was also a notice on the Court notice board to that effect.

5. On the said date I was at Court with counsel for the Plaintiff, but no hearing date was given. Counsel for the Plaintiff promised to liaise with Court and that he would serve me with the next hearing date.

6. To date I have not been served with any hearing notice in this matter.

7. The Respondent has in the past extracted and served the Applicant with hearing notices. Copies of hearing notices previously served by the Respondent on the Applicant's advocates are attached and collectively marked as Annexure B.

8. Whilst perusing the cause list of the High Court of Uganda for the week starting the 26th day of October 2026, I noticed that the matter was cause listed for judgment on the 29th of October 2026.

9. I quickly perused the ECCMIS portal and ascertained that when the matter came up for hearing on the 28th of September 2026, no hearing notice was issued in the system and neither did counsel for the Plaintiff notify the Applicant of the same.

10. I have perused the ECCMIS portal and ascertained that the case later came up on the 1st day of October 2026 for hearing. Again, no hearing notice was put in the system and no notification of hearing was served by the Plaintiff's counsel.

11. During the period of 29th to 30th September 2026, before the next hearing date, the entire ECCMIS system was down under scheduled maintenance. A copy of the notification is Attached Hereto and Marked Annexure C.

12. I have checked through the section for notices and no hearing notice was issued or served on either the Applicant or its advocates.

13. I note that there is no affidavit of service indicating any service of Court process on the Applicant or its advocate.

14. I know that the Applicant has at all times been willing to prosecute this case and there is no evidence of any negligence against or attributable to it.

15. I intended to raise an objection that this suit is barred by the law of estoppel as the Respondent is contractually estopped from bringing this case, having received compensation for settlement of all claims related to the incident. A copy of the deed of acknowledgment is Attached Hereto and Marked Annexure D.

16. I pray that the proceedings are set aside and the matter is heard inter parte.

17. That it is just, fair and equitable that the said orders be set aside and the Applicant be accorded a fair hearing.

18. I swear this affidavit in support of my application to set aside the ex parte proceedings in Civil Suit No. 77 of 2023.

19. Whatever I have stated herein is true and correct to the best of my knowledge.'''),
 ('Jurat', '''SWORN at [place] this [day] of [month], 2026 by the said CCCC.

____________________________
DEPONENT

BEFORE ME:
____________________________
COMMISSIONER FOR OATHS

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]''')]
