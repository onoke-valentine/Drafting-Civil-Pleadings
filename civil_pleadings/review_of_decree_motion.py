"""Notice of motion for review of a decree or order (Order 46 CPR)."""

CAPTION_TEMPLATE = '''THE REPUBLIC OF UGANDA
IN THE {{court}} AT {{station}}
MISCELLANEOUS APPLICATION NO. {{application number}} OF {{year}}
(ARISING FROM {{suit reference}})

{{applicant}} .................................. APPLICANT
VERSUS
{{respondent}} .................................. RESPONDENT

'''
SECTIONS = [
 ('Motion caption', CAPTION_TEMPLATE + 'NOTICE OF MOTION\n(Under section 82, 98 and 99 of the Civil Procedure Act, Cap. 282, and Order 46 rules 1, 2, 4 and 8 of the Civil Procedure Rules, S.I. 71-1)', 'Verify the court, station and application number and the underlying suit exactly as they appear on the court record; the application lies to the same court which passed the decree or made the order; identify the decree or order complained of precisely (including any consent judgment); confirm the current Cap. number and rule text before filing; this is not an appeal and does not lie where an appeal has been preferred.'),
 ('Orders sought', 'TAKE NOTICE that this Honourable Court shall be moved on {{hearing date and time}} or soon afterwards as counsel for the applicant can be heard on an application for orders that:\n\n1. {{review of the decree}}.\n2. {{consequential orders}}.\n3. {{costs}}.', 'Identify the decree or order with its date and the suit in which it was made; pray for review (variance or setting aside) of the specific clause, finding or the whole decree as appropriate; where the decree is a consent decree, the prayer should seek review of the decree, not a re-opening of negotiations; costs may follow the event.'),
 ('Grounds', 'TAKE FURTHER NOTICE that the grounds upon which this application is based are contained in the affidavit of {{deponent}}, which shall be read and relied upon at the hearing, but briefly are that:\n\n1. That the applicant is {{capacity}}, and the decree/order the subject of this application is {{decree and date}}, a copy of which is attached hereto and marked {{annexure reference}}.\n\n2. That this application is brought on the ground(s) of {{ground for review}}, namely:\n\n(a) the discovery of new and important evidence, which after the exercise of due diligence was not within the applicant’s knowledge, or could not be produced by the applicant at the time when the decree was passed; or\n\n(b) some mistake or error apparent on the face of the record; or\n\n(c) any other sufficient reason analogous to (a) and (b), as recognised in Re Nakivubo Chemists (U) Ltd (1988) HCB 311.\n\n3. That the particular matter relied upon is as follows: {{particulars of new evidence or error}}.\n\n4. That in the case of a consent decree, the consent was entered into by {{vitiating factors}}, namely fraud, collusion, mistake, misrepresentation, misapprehension or ignorance of material facts, and not merely because the agreed terms have since become inconvenient, which is not a ground for review.\n\n5. That this application is not an appeal in disguise and does not ask the court to re-weigh evidence or substitute its own view on the merits.\n\n6. That this application is brought promptly, upon the applicant learning of the matter relied upon, without undue delay.\n\n7. That it is just and equitable that the application be granted, and that the costs of this application be provided for.', 'Anchor the application to one or more of the three limbs in Order 46 rule 1; “other sufficient reason” must be analogous to the other two limbs and is not a general discretion to reopen final orders; a change of circumstances, a better bargain or mere dissatisfaction is not sufficient; for a consent decree, identify the specific vitiating factor and the material fact ignored; do not plead evidence that should have been pleaded in the original suit as “new” where it was within the applicant’s knowledge and could have been produced with diligence.'),
 ('Date and issue', 'DATED at {{place and date}}.\n\n____________________________\nCOUNSEL FOR THE APPLICANT\n\nLODGED in the Registry of this Court this {{issue date}}.\n\n____________________________\nREGISTRAR\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Verify issue, notice, service and return-date requirements; check whether the court requires a hearing date to be taken before issue; serve the application on every party bound by the decree, including any party to a consent.'),
 ('Summary of evidence', CAPTION_TEMPLATE + 'APPLICANT’S SUMMARY OF EVIDENCE\n\nThe applicant shall adduce evidence to show that the decree/order is liable to be reviewed, namely: {{sufficient ground}}.\n\nLIST OF WITNESSES\n1. The applicant.\n2. Any other witness with leave of court.\n\nLIST OF DOCUMENTS\n1. The decree/order sought to be reviewed.\n2. The supporting affidavit and all its annexures.\n3. Any other document with leave of court.\n\nLIST OF AUTHORITIES\n1. The Civil Procedure Act, Cap. 282, section 82.\n2. The Civil Procedure Rules, S.I. 71-1, Order 46 rules 1, 2, 4 and 8.\n3. Re Nakivubo Chemists (U) Ltd (1988) HCB 311.\n4. Case law.\n5. Any other authority with leave of court.\n\nDATED at {{place and date}}.\n\n____________________________\nCOUNSEL FOR THE APPLICANT', 'State only the evidence and the authorities genuinely relied on; disclose the decree, the grounds of review and the annexures; disclose any prior application to review or appeal in respect of the same decree.'),
 ('Affidavit caption', CAPTION_TEMPLATE + 'AFFIDAVIT IN SUPPORT', 'Match the application, the suit and the decree; confirm the deponent is the applicant or is authorised to depose on the applicant’s behalf.'),
 ('Affidavit', 'I, {{deponent}}, of {{address}}, do solemnly swear and state as follows:\n\n1. That I am {{capacity}}, well acquainted with the facts of this matter, and I swear this affidavit in that capacity.\n\n2. That the applicant instituted {{suit reference}} against the respondent, which matter was heard and determined, and a decree/order was made on {{decree date}}. {{decree annexure}}\n\n3. That I have knowledge of the decree/order, and a copy is annexed hereto and marked {{decree annexure reference}}.\n\n4. That this application is brought on the ground(s) of {{ground for review}}, which occurred or came to light on {{ground date}}.\n\n5. That the particular new and important evidence is as follows: {{new evidence details}}.\n\n6. That, had I or the applicant known of the said evidence, or had it been within the applicant’s power with the exercise of due diligence, it would have been produced at the time the decree was passed.\n\n7. That the mistake or error apparent on the face of the record is as follows: {{error details}}.\n\n8. That the said error is apparent from the record of the suit itself, and does not require fresh evidence to be established.\n\n9. That in the case of a consent decree, the consent was entered into by {{vitiating factors}}, namely {{vitiating particulars}}.\n\n10. That the agreed terms were recorded without the applicant appreciating {{material fact ignored}}.\n\n11. That the payments made under the decree to date are as follows: {{payments made}}.\n\n12. That this application is not an appeal in disguise and does not invite the honourable court to re-hear the matter on the merits or to re-weigh evidence.\n\n13. That this application has been brought promptly, upon the applicant learning of the matter relied upon.\n\n14. That I have been advised by my lawyers, whose advice I verily believe to be true, that {{legal advice}}.\n\n15. That it is just and equitable that the decree/order be reviewed as prayed.\n\n16. That whatever is stated herein is true to the best of my knowledge and belief, save for information whose source I have disclosed.', 'Distinguish the three grounds strictly; attach the decree, the consent (if any) and every payment receipt; where the complaint is an error apparent, pinpoint the paragraph, page and line of the record; disclose all prior applications and appeals touching the decree; do not manufacture “new evidence” that was available at the hearing.'),
 ('Jurat', 'SWORN at {{jurat place}} this {{jurat date}} by the said {{deponent}}.\n\n____________________________\nDEPONENT\n\nBEFORE ME:\n____________________________\nCOMMISSIONER FOR OATHS\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Complete only upon an actual oath or affirmation before an authorised commissioner for oaths or the registry officer.'),
]

CAPTION = '''THE REPUBLIC OF UGANDA
IN THE CHIEF MAGISTRATE’S COURT OF [STATION] AT [PLACE]
MISCELLANEOUS APPLICATION NO. [NUMBER] OF 20[YEAR]
(ARISING FROM CIVIL SUIT NO. [NUMBER] OF 20[YEAR])

AAAA .................................. APPLICANT
VERSUS
BBBB .................................. RESPONDENT

'''
EXAMPLE = [
 ('Motion caption', CAPTION + 'NOTICE OF MOTION\n(Under section 82, 98 and 99 of the Civil Procedure Act, Cap. 282, and Order 46 rules 1, 2, 4 and 8 of the Civil Procedure Rules, S.I. 71-1)'),
 ('Orders sought', '''TAKE NOTICE that this Honourable Court shall be moved on the [day] day of [month], 20[year] at [time] o'clock in the fore/afternoon or soon afterwards as counsel for the applicant can be heard on an application for orders that:

1. The consent judgment entered on the [day] day of [month], 20[year] between the applicant and the respondent in Civil Suit No. [NUMBER] of 20[year] be reviewed and set aside.
2. Consequential directions be made for the re-hearing of the matter in light of the matters herein set out.
3. Costs of this application be provided for.'''),
 ('Grounds', '''TAKE FURTHER NOTICE that the grounds upon which this application is based are contained in the affidavit of AAAA, which shall be read and relied upon at the hearing, but briefly are that:

1. That the applicant is a male adult Ugandan of sound mind, the defendant in the suit, and the decree the subject of this application is the consent judgment dated the [day] day of [month], 20[year], a copy of which is attached hereto and marked Annexure A.

2. That this application is brought on the ground of some mistake or error apparent on the face of the record, and of any other sufficient reason analogous thereto, as recognised in Re Nakivubo Chemists (U) Ltd (1988) HCB 311.

3. That the consent judgment was entered into by mistake of fact, coercion and ignorance of material facts, namely that the instalment of UGX 1,000,000/= per month was recorded without the applicant appreciating that his monthly income could not sustain it, and that the said clause has to date occasioned the applicant’s default.

4. That the consent was entered into without regard to material facts within the knowledge of the parties, and the applicant is unable to continue with the agreed monthly payment of UGX 1,000,000/=.

5. That this application is not an appeal in disguise and does not ask the court to re-weigh evidence or substitute its own view on the merits.

6. That this application is brought promptly, upon the applicant learning that he can no longer sustain the instalment.

7. That it is just and equitable that the application be granted, and that the costs of this application be provided for.'''),
 ('Date and issue', '''DATED at [place] this [day] day of [month], 20[year].

____________________________
COUNSEL FOR THE APPLICANT

LODGED in the Registry of this Court this [day] day of [month], 20[year].

____________________________
REGISTRAR

DRAWN AND FILED BY:
[FIRM] Advocates, [address withheld]'''),
 ('Summary of evidence', CAPTION + '''APPLICANT’S SUMMARY OF EVIDENCE

The applicant shall adduce evidence to show that the consent judgment is liable to be reviewed on the grounds of mistake or error apparent on the face of the record and any other sufficient reason analogous thereto.

LIST OF WITNESSES
1. The applicant.
2. Any other witness with leave of court.

LIST OF DOCUMENTS
1. The consent judgment sought to be reviewed.
2. Payment receipts for sums paid to date.
3. The supporting affidavit and all its annexures.
4. Any other document with leave of court.

LIST OF AUTHORITIES
1. The Civil Procedure Act, Cap. 282, section 82.
2. The Civil Procedure Rules, S.I. 71-1, Order 46 rules 1, 2, 4 and 8.
3. Re Nakivubo Chemists (U) Ltd (1988) HCB 311.
4. Case law.
5. Any other authority with leave of court.

DATED at [place] this [day] day of [month], 20[year].

____________________________
COUNSEL FOR THE APPLICANT'''),
 ('Affidavit caption', CAPTION + 'AFFIDAVIT IN SUPPORT'),
 ('Affidavit', '''I, AAAA, of c/o [FIRM] Advocates, [address withheld], do solemnly swear and state as follows:

1. That I am a male adult Ugandan of sound mind, the applicant herein, well aware of the facts of this matter, and I swear this affidavit in that capacity.

2. That Civil Suit No. [NUMBER] of 20[year] was settled and a consent judgment was entered on the [day] day of [month], 20[year], a copy of which is annexed hereto and marked Annexure A.

3. That I have knowledge of the consent judgment, and a copy is annexed hereto and marked Annexure A.

4. That this application is brought on the ground of mistake or error apparent on the face of the record, and of any other sufficient reason analogous thereto, as recognised in Re Nakivubo Chemists (U) Ltd (1988) HCB 311.

5. That the particular error apparent on the face of the record is that the consent recorded a monthly instalment of UGX 1,000,000/= without stating any regard to the applicant’s means to pay it.

6. That, had the court been informed of my actual monthly income and fixed obligations at the time the decree was passed, the said instalment would not have been recorded in the form in which it appears.

7. That the error is apparent from the face of the record, namely from the consent judgment itself, and does not require fresh evidence to be established.

8. That the consent was entered into by mistake of fact, ignorance of material facts and, I am advised, by coercion arising from the circumstances in which I signed it, namely my then belief that the alternative was immediate execution.

9. That the material fact ignored was that my business had suffered a sustained decline, such that UGX 1,000,000/= per month was beyond my means from the date the consent was signed.

10. That the payments made under the decree to date are UGX 7,000,000/=, evidenced by the acknowledgements of receipt annexed hereto and marked Annexures B, C, D and E.

11. That this application is not an appeal in disguise and does not invite the honourable court to re-hear the matter on the merits or to re-weigh evidence.

12. That this application has been brought promptly, upon my realising that the agreed instalment can no longer be sustained.

13. That I have been advised by my lawyers, whose advice I verily believe to be true, that an application for review of the said clause of the consent judgment is the proper remedy, which advice I accept.

14. That it is just and equitable that the decree be reviewed as prayed.

15. That whatever is stated herein is true to the best of my knowledge and belief, save for information whose source I have disclosed.'''),
 ('Jurat', '''SWORN at [place] this [day] day of [month], 20[year] by the said AAAA.

____________________________
DEPONENT

BEFORE ME:
____________________________
COMMISSIONER FOR OATHS

DRAWN AND FILED BY:
[FIRM] Advocates, [address withheld]''')]
