"""Notice of motion, supporting affidavit and summary of evidence for security for costs in the Court of Appeal."""

CAPTION_TEMPLATE = '''THE REPUBLIC OF UGANDA
IN {{court}}
CIVIL APPLICATION NO. {{application number}}
(ARISING FROM CIVIL APPEAL NO. {{appeal number}})
(ARISING FROM {{underlying suit number}})

{{applicant}} .................................. APPLICANT
VERSUS
{{respondent}} .................................. RESPONDENT

'''
SECTIONS = [
 ('Motion caption', CAPTION_TEMPLATE + 'NOTICE OF MOTION\n(Under {{procedural basis}})', 'Verify the court, the appeal, the underlying suit and the procedural basis, including any express security-for-costs rule.'),
 ('Orders sought', 'TAKE NOTICE that this Honourable Court shall be moved on {{hearing date and time}} or soon thereafter as counsel for the Applicant can be heard for declarations and orders that:\n\n(a) The Respondent furnish security for:\n(i) {{security for decreed sum}}.\n(ii) {{security for suit costs}}.\n(b) The Respondent furnish further security for {{further security for appeal costs}}.\n(c) {{costs}}.', 'Identify the decree, the taxed or assessed costs, the further security sought for the appeal and the costs of the application.'),
 ('Grounds', 'TAKE FURTHER NOTICE that this application is supported by the affidavit of {{deponent}}, the Applicant herein, which shall be read and relied upon at the hearing, but briefly the grounds are that:\n\n(a) {{no assets}}.\n(b) {{unsatisfied decree}}.\n(c) {{recovery attempts failed}}.\n(d) {{appeal unlikely to succeed}}.\n(e) {{no prejudice}}.\n(f) {{justice}}.', 'State the decree and taxation history, the respondent\'s means, the prospects of the appeal and the absence of prejudice.'),
 ('Date and issue', 'DATED at {{place and date}}.\n\n____________________________\nCOUNSEL FOR THE APPLICANT\n\nGIVEN under my hand and the seal of this Honourable Court this {{issue date}}.\n\n____________________________\nREGISTRAR\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Verify issue, notice and service requirements.'),
 ('Affidavit caption', CAPTION_TEMPLATE + 'AFFIDAVIT IN SUPPORT OF APPLICATION', 'Match the motion, the appeal and the underlying suit.'),
 ('Affidavit', 'I, {{deponent}} care of {{service address}} do hereby solemnly make oath and state as hereunder:\n\n1. THAT I am {{capacity}}.\n\n2. THAT {{involvement in suit}}.\n\n3. THAT {{underlying claim}}. {{caveat annexures}}\n\n4. THAT {{judgment in applicant\'s favour}}. {{judgment annexure}}\n\n5. THAT {{estate background}}.\n\n6. THAT {{taxed costs}}. {{bill of costs annexures}}\n\n7. THAT {{respondent\'s means}}.\n\n8. THAT {{recovery attempts}}.\n\n9. THAT {{advice on appeal}}. {{advice annexures}}\n\n10. THAT {{further security}}.\n\n11. THAT {{truth and sources}}.', 'Verify the decree, the taxation certificate, the appeal record and the respondent\'s means; attach the caveat, the judgment, the bill of costs, the certificate of taxation and the relevant pages of the record of appeal.'),
 ('Jurat', 'SWORN at {{jurat place}} this {{jurat date}} by me the said {{deponent}}.\n\n____________________________\nDEPONENT\n\nBEFORE ME:\n____________________________\nCOMMISSIONER FOR OATHS\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Complete only upon an actual oath before an authorised officer.'),
 ('Summary of evidence', CAPTION_TEMPLATE + 'SUMMARY OF EVIDENCE\n\nThe Applicant was granted a decree in the underlying suit. The costs awarded by the Court were taxed and remain unsatisfied. The Respondent has commenced an appeal.\n\nThe Applicant seeks security for the decreed sums and the costs of the suit, and further security for the costs of opposing the appeal.\n\nWITNESSES\nEvidence by affidavit.\n\nLIST OF DOCUMENTS\nAs annexed to the affidavit, and any other documents with the leave of Court.\n\nLIST OF AUTHORITIES\n1. The Civil Procedure Act.\n2. The Civil Procedure Rules.\n3. The Judicature (Court of Appeal) Rules.\n4. Any other authorities as may be relied upon by leave of Court.\n\nDATED at {{place and date}}.\n\n____________________________\nCOUNSEL FOR THE APPLICANT', 'State the evidence, witnesses, documents and authorities relied upon.')]

CAPTION = '''THE REPUBLIC OF UGANDA
IN THE COURT OF APPEAL OF UGANDA AT KAMPALA
CIVIL APPLICATION NO. [NUMBER] OF 2026
(ARISING FROM CIVIL APPEAL NO. [NUMBER] OF 2024)
(ARISING FROM CIVIL SUIT NO. [NUMBER] OF 2019)

AAAA ........................................... APPLICANT
VERSUS
BBBB ........................................... RESPONDENT

'''
EXAMPLE = [
 ('Motion caption', CAPTION + 'NOTICE OF MOTION\n(Under Rules 2(2), 42, 43 and 44 of the Judicature (Court of Appeal) Rules, S.I. 13-10)'),
 ('Orders sought', '''TAKE NOTICE that this Honourable Court shall be moved on the [day] of [month], 2026 at [time] o'clock in the fore/afternoon or soon thereafter as counsel for the Applicant can be heard for declarations and orders that:

(a) The Respondent/the Appellant furnishes security for:
(i) The sum decreed by the High Court vide High Court Civil Suit No. [NUMBER] of 2019.
(ii) All the costs incurred by the Applicant in prosecuting that suit.
(b) The Respondent furnishes further security for the costs likely to be incurred by the Applicant in opposing the appeal.
(c) The costs of this application be provided for.'''),
 ('Grounds', '''TAKE FURTHER NOTICE that this application is supported by the affidavit of AAAA, the Applicant herein, which shall be read and relied upon at the hearing, but briefly the grounds are that:

(a) The Respondent has no known assets, property or employment from whose proceeds he is likely to pay costs to the Applicant in the event that this appeal is dismissed.
(b) The High Court decree dated [date] in favour of the Applicant, taxed at UGX 9,000,000 as costs of the lower court, remains wholly unsatisfied.
(c) Several attempts to recover the said costs at the High Court have been made, but the Respondent has failed to pay.
(d) The Applicant may not recover anything against the Respondent in the event that this appeal is dismissed.
(e) The Applicant has good, serious and arguable grounds to oppose the appeal, which is unlikely to succeed on the merits.
(f) The Respondent will not be prejudiced by this application by furnishing further security for costs.
(g) The balance of probabilities is in favour of the Applicant.
(h) It is just, fair and equitable that this application is granted.'''),
 ('Date and issue', '''DATED at [place] this [day] of [month], 2026.

____________________________
COUNSEL FOR THE APPLICANT

GIVEN under my hand and the seal of this Honourable Court this [day] of [month], 2026.

____________________________
REGISTRAR

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]'''),
 ('Affidavit caption', CAPTION + 'AFFIDAVIT IN SUPPORT OF APPLICATION'),
 ('Affidavit', '''I, AAAA, care of MMMM Advocates, [address withheld] do hereby solemnly make oath and state as hereunder:

1. THAT I am an adult Ugandan of sound mind and the respondent in the appeal, and I make this affidavit in that capacity.

2. THAT I am conversant with the facts of the appeal and I was at all material times involved in the prosecution of the main suit in the High Court, High Court Civil Suit No. [NUMBER] of 2019.

3. THAT the Respondent herein sued me in the High Court, alleging that I caveated the Certificate of No Objection and the grant of letters of administration which he and his agents had secretly moved to the Administrator General's office to acquire. (A copy of the caveat and the supporting affidavit are attached and marked Annexure A.)

4. THAT the Respondent elected to sue me and the said suit resulted in the High Court making declarations in my favour against the Respondent. (A copy of the judgment dated [date] is attached and marked Annexure B.)

5. THAT the Respondent and I are relatives in the line of kindred and beneficiaries of the estate of the late [deceased], and the Respondent had started selling estate land for his own benefit to the detriment of the rest of the beneficiaries.

6. THAT it is because I opposed the Respondent's actions and lodged the caveat to protect my beneficial interest and that of the other beneficiaries that the Respondent sued me, which resulted in the High Court Civil Suit and the judgment referred to in paragraph 4 above.

7. THAT I have since taxed my bill of costs of the High Court expenditures and it has been granted at UGX 9,000,000. (A copy of the bill of costs and the certificate of taxation by the High Court are attached and marked Annexures C and D, respectively.)

8. THAT the Respondent does not have any known assets or land, having sold off his land, and is now left with a small piece of land on which his homestead is situated.

9. THAT the Respondent has subjected me to a protracted court battle in High Court Civil Suit No. [NUMBER] of 2019, which was decided in my favour with costs, and I have spent a lot of money which I should have utilised for my personal development.

10. THAT I have been advised by my lawyers MMMM Advocates, whose advice I verily believe to be true, that the appeal is vexatious, frivolous and a waste of my time and the Court's time. (A copy of the front and signature page dated [date] of the judgment referred to in paragraph 4 above is attached and marked Annexure E.)

11. THAT I am further advised by my lawyers, whose advice I verily believe to be true, that the appeal has no valid memorandum of appeal, the Appellant having abandoned the filed memorandum of appeal and introduced a new memorandum without leave to amend. (A copy of the memorandum of appeal dated [date], appearing on page [number] of the record of appeal, is attached and marked Annexure F.)

12. THAT the Respondent is a cousin of mine and I know his home and his financial status, and he is not in a position to pay my costs in this Court and the lower Court.

13. THAT the Respondent/Appellant should be ordered by this Court to furnish further security for costs.

14. THAT I swear this affidavit in support of the application for further security for costs.

15. THAT all that is sworn hereinabove is true to the best of my knowledge, save for the contents of paragraphs 10 and 11, which are true to the best of my information from my lawyers MMMM Advocates, which I verily believe to be correct.'''),
 ('Jurat', '''SWORN at [place] this [day] of [month], 2026 by me the said AAAA.

____________________________
DEPONENT

BEFORE ME:
____________________________
COMMISSIONER FOR OATHS

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]'''),
 ('Summary of evidence', '''SUMMARY OF EVIDENCE

The Applicant shall adduce evidence to prove that unless the Respondent is ordered to furnish security, the Applicant shall suffer irreparable loss.

The Applicant shall therefore pray for further furnishing of security for costs against the Respondent.

WITNESSES
1. Evidence by affidavit.
2. Any other witness with the leave of Court.

LIST OF DOCUMENTS
1. All annexures to the affidavit.
2. Any other documents with the leave of Court.

LIST OF AUTHORITIES
1. The Constitution of the Republic of Uganda, 1995.
2. The Civil Procedure Act.
3. The Civil Procedure Rules.
4. The Judicature (Court of Appeal) Rules.
5. Any other authorities as may be relied upon by leave of Court.

DATED at [place] this [day] of [month], 2026.

____________________________
COUNSEL FOR THE APPLICANT''')]
