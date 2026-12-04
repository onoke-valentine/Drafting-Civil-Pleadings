"""Notice of motion and supporting affidavit for appointment of an administrator ad litem at the execution stage."""

CAPTION_TEMPLATE = '''THE REPUBLIC OF UGANDA
IN {{court}}
CIVIL MISC. APPLICATION NO. {{application number}}
(ARISING FROM {{underlying suit}})

{{applicant}} .......................... APPLICANT
VERSUS
{{respondent 1}} ..................... RESPONDENT
{{respondent 2}} ..................... RESPONDENT

'''
SECTIONS = [
 ('Motion caption', CAPTION_TEMPLATE + 'NOTICE OF MOTION\n(Brought under {{procedural basis}})', 'Check the court and station, the underlying suit, the judgment relied on and that the execution of that judgment is frustrated by the death of a party; confirm the proposed administrator is limited to the underlying suit.'),
 ('Orders sought', 'TAKE NOTICE that this Honourable Court shall be moved on the {{hearing day}} day of {{hearing month}}, {{year}} at {{hearing time}} o\'clock or so soon thereafter as the Applicant/Judgment Creditor may be heard on an application for orders that:\n\n1. {{respondent 1}} and {{respondent 2}} be granted Letters of Administration Ad Litem, limited for purposes of {{underlying suit}}.\n2. {{respondent 1}} and {{respondent 2}} be substituted in the place of the late {{deceased}} in {{underlying suit}}.\n3. {{underlying suit}} be amended to read the names of the Respondents as the appointed administrators instead of the late {{deceased}}.\n4. Costs of this Application be provided for.', 'Tie every order to the underlying suit and the annexed judgment; limit the grant to that suit and to its execution; include a costs order.'),
 ('Grounds', 'TAKE FURTHER NOTICE that the grounds upon which this application is based are contained in the Affidavit of {{deponent}}, the Applicant, which shall be read and relied upon at the hearing but briefly they are that:\n\n(a) The Applicant instituted {{underlying suit}} against {{deceased}}, in which a judgment was entered for the Applicant, but execution of the judgment has since been frustrated by the death of the defendant in the head suit.\n(b) The Respondents are the {{relationship to the deceased}} of the deceased respectively, who should be appointed as Administrators Ad Litem for purposes of executing the orders in {{underlying suit}}.\n(c) That the family of the deceased has since not taken any step to appoint a representative or administrator for purposes of administering the estate of the deceased.\n(d) That it is in the interest of justice that this Honourable Court grants this application.', 'Cross-check each ground against the record: the judgment, the death, the respondents\' relationship to the deceased and the absence of any step to take out a grant.'),
 ('Affidavit caption', CAPTION_TEMPLATE + 'AFFIDAVIT IN SUPPORT OF THE APPLICATION', 'Match the motion caption exactly.'),
 ('Affidavit', 'I, {{deponent}}, do hereby make oath and state as follows:\n\n1. That I am an adult Ugandan of sound mind, the Applicant in this application and the plaintiff in {{underlying suit}}, in which capacity I swear this affidavit.\n\n2. That I instituted a civil suit against {{deceased}} in {{underlying suit}} and a judgment was entered in my favour. A copy of the judgment is attached as Annexure "A".\n\n3. That execution of the orders made in the judgment has since been frustrated by the death of the defendant in the head suit.\n\n4. That the family of the deceased has since not taken any step to appoint a representative or administrator for purposes of administering the estate of the deceased.\n\n5. That the Respondents are the {{relationship to the deceased}} of the deceased respectively, who should be appointed as Administrators Ad Litem for purposes of executing and actualising the orders in {{underlying suit}}.\n\n6. That I am still interested in executing the orders in {{underlying suit}} and the family of the deceased, who are the Respondents, may not be willing to initiate the process of appointing the administrator of the estate of the deceased.\n\n7. That I am at high risk of incurring a great financial loss if the Respondents are not appointed to administer the estate of the late {{deceased}} for purposes of {{underlying suit}}.\n\n8. That the Respondents be substituted in the place of the deceased in {{underlying suit}}.\n\n9. That it is in the interest of justice and fairness that this Honourable Court allows this application and grants the orders herein sought.\n\n10. That whatever is stated hereinabove is true and correct to the best of my knowledge and belief.', 'Anchor the affidavit to the annexed judgment; state precisely who the respondents are in relation to the deceased; show the outstanding judgment and the execution risk; keep numbers and dates verifiable against the record.'),
 ('Summary of evidence', CAPTION_TEMPLATE + 'SUMMARY OF EVIDENCE\n\nAs per the affidavit in support of the application.\n\nLIST OF WITNESSES\n1. The Applicant.\n2. Any other witness with leave of court.\n\nLIST OF DOCUMENTS\n1. The judgment in {{underlying suit}}.\n2. Any other document with leave of court.\n\nLIST OF AUTHORITIES\n1. The Constitution of the Republic of Uganda.\n2. The Succession Act.\n3. Any other authority with leave of court.\n\nDATED at {{place}} this {{day}} day of {{month}}, {{year}}.\n\n____________________________\nCOUNSEL FOR THE APPLICANT\n\nDrawn and filed by:\n{{filing details}}', 'Keep the witness, document and authority lists accurate and matched to the annexures.'),
 ('Prayer', 'The Applicant prays that this Honourable Court:\n\n(a) Grants the Respondents Letters of Administration Ad Litem, limited for purposes of {{underlying suit}};\n(b) Substitutes the Respondents in the place of the late {{deceased}} in {{underlying suit}};\n(c) Amends {{underlying suit}} to read the names of the Respondents as the appointed administrators instead of the late {{deceased}}; and\n(d) Provides for the costs of this application.', 'Ensure the prayer mirrors the orders sought in the motion; keep the grant limited to the underlying suit.'),
 ('Jurat', 'Sworn at {{jurat place}} by the said {{deponent}} this {{jurat day}} day of {{jurat month}}, {{year}}.\n\n____________________________\nDEPONENT\n\nBEFORE ME:\n____________________________\nCOMMISSIONER FOR OATHS\n\nDrawn and filed by:\n{{filing details}}', 'Complete only upon an actual oath or affirmation before an authorised officer.'),
 ('Annexures', 'A. The judgment in {{underlying suit}}, certified as a true copy.\nB. Any further documentary proof of the death of the defendant in the head suit.\nC. Any proof of the relationship of the Respondents to the deceased.\n\nEach annexure must be marked, certified as a true copy where required, and referred to in the affidavit by letter.', 'Mark annexures consecutively; certify true copies; cross-reference every material fact in the affidavit to a lettered annexure.')]

CAPTION = '''THE REPUBLIC OF UGANDA
IN THE CHIEF MAGISTRATE'S COURT OF [COURT STATION]
CIVIL MISC. APPLICATION NO. [NUMBER] OF 2026
(ARISING FROM CIVIL SUIT NO. [NUMBER] OF 2023)

CCCC .................................. APPLICANT
VERSUS
1. DDDD ..................... RESPONDENT
2. EEEE ..................... RESPONDENT

'''
EXAMPLE = [
 ('Motion caption', CAPTION + 'NOTICE OF MOTION\n(Brought under Section 98 of the Civil Procedure Act, Section 218 of the Succession Act, and Order 52 rules 1 and 3 of the Civil Procedure Rules - verify current citations)'),
 ('Orders sought', '''TAKE NOTICE that this Honourable Court shall be moved on the [day] day of [month], 2026 at [time] O'clock or so soon thereafter as the Applicant/Plaintiff may be heard on an application for orders that:-

1. The Respondents be granted Letters of Administration Ad Litem, limited for purposes of Civil Suit No. [NUMBER] of 2023.
2. The Respondents be substituted in the place of the late FFFF in Civil Suit No. [NUMBER] of 2023.
3. Civil Suit No. [NUMBER] of 2023 be amended to read the names of the Respondents as appointed Administrators instead of the late FFFF.
4. Costs of this Application be provided for.'''),
 ('Grounds', '''TAKE FURTHER NOTICE that the grounds upon which this application is contained in the Affidavit of CCCC, Applicant, which shall be read and relied upon at the hearing but briefly they are;

That the Applicant instituted a Civil Suit for recovery of land against FFFF (deceased) which is pending execution but the defendant has since died.

That the Respondents are the widow and son respectively to the deceased who should be appointed as Administrators Ad Litem for purposes of executing the orders in Civil Suit No. [NUMBER] of 2023.

That it is in the interest of justice that this Honourable Court grants this application.

Drawn and filed by:
The Applicant'''),
 ('Affidavit caption', CAPTION + 'AFFIDAVIT IN SUPPORT OF THE APPLICATION'),
 ('Affidavit', '''I CCCC the Applicant herein, do hereby make oath and state as follows.

1. That I am an adult Ugandan of sound mind, the Applicant in this application and the plaintiff in Civil Suit No. [NUMBER] of 2023, in which capacity I swear this affidavit.

2. That I instituted a civil suit against FFFF (deceased) in Civil Suit No. [NUMBER] of 2023 and a judgment was entered in my favour. (Attached hereto is a copy of the judgment marked Annexure A).

3. That execution of the orders made in the judgment has since been frustrated by the death of the defendant in the head suit.

4. That the family of the deceased has since not taken any step to appoint a representative/administrator(s) for purposes of administering the estate of the deceased.

5. That the Respondents are the widow and son to the deceased respectively who should be appointed as Administrators Ad Litem for purposes of executing and actualising the orders in Civil Suit No. [NUMBER] of 2023.

6. That I am still interested in executing Civil Suit No. [NUMBER] of 2023 and the family of the deceased/defendant, who are the Respondents, may not be willing to initiate the process of appointing the administrator of the estate of the defendant.

7. That I am at high risk of incurring a great financial loss if the Respondents are not appointed to administer the estate of the deceased (FFFF).

8. That the Respondents be substituted in the place of the deceased in Civil Suit No. [NUMBER] of 2023.

9. That it is in the interest of Justice and fairness that this Honourable Court allows this Application and grants the orders herein sought.

10. THAT whatever is stated hereinabove is true and correct to the best of my knowledge and belief.

Drawn & filed by:
The Applicant'''),
 ('Summary of evidence', CAPTION + '''SUMMARY OF EVIDENCE

As per the affidavit in support of the application.

LIST OF WITNESSES
1. The applicant.
2. Any other with leave of court.

LIST OF DOCUMENTS
1. Judgment in Civil Suit No. [NUMBER] of 2023.
2. Any with leave of court.

LIST OF AUTHORITIES
1. The Constitution of the Republic of Uganda.
2. Succession Act.
3. Any other with leave of court.

Dated at [COURT STATION] this [day] day of [month], 2026.

____________________________
APPLICANT'''),
 ('Prayer', '''The Applicant prays that this Honourable Court:

(a) Grants the Respondents Letters of Administration Ad Litem, limited for purposes of Civil Suit No. [NUMBER] of 2023;
(b) Substitutes the Respondents in the place of the late FFFF in Civil Suit No. [NUMBER] of 2023;
(c) Amends Civil Suit No. [NUMBER] of 2023 to read the names of the Respondents as the appointed administrators instead of the late FFFF; and
(d) Provides for the costs of this application.'''),
 ('Jurat', '''Sworn at [COURT STATION] this [day] day of [month], 2026
By the said CCCC

____________________________
DEPONENT

BEFORE ME:
____________________________
COMMISSIONER FOR OATHS'''),
 ('Annexures', '''A. The judgment in Civil Suit No. [NUMBER] of 2023, certified as a true copy.
B. Any further documentary proof of the death of the defendant in the head suit.
C. Any proof of the relationship of the Respondents to the deceased.''')]
