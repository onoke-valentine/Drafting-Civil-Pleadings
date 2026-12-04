"""Notice of motion and supporting affidavit for a stay of proceedings pending appeal."""

CAPTION_TEMPLATE = '''THE REPUBLIC OF UGANDA
IN {{court}}
CIVIL APPLICATION NO. {{application number}}
(ARISING FROM {{appeal number}})
(ARISING FROM {{lower application}})
(ALSO ARISING OUT OF {{consolidated suits}})

{{applicant}} ............................ APPLICANT
VERSUS
{{respondents}} ........................... RESPONDENTS

'''
SECTIONS = [
 ('Motion caption', CAPTION_TEMPLATE + 'NOTICE OF MOTION\n(Under {{procedural basis}})', 'Verify jurisdiction, the procedural basis (for example the Judicature Act provisions and the Court of Appeal Rules on appeals from interlocutory orders and direct applications to the Court of Appeal) and whether direct filing in the appellate court is justified on the facts.'),
 ('Hearing and orders', 'TAKE NOTICE that this Honourable Court shall be moved on {{hearing date and time}} or as soon thereafter as counsel for the Applicant can be heard for orders that:\n\n1. The proceedings in {{lower application}} (and all steps taken therein) be stayed pending the hearing and final determination of {{appeal number}}.\n2. The costs of this application be provided for.', 'Identify the exact lower proceedings and every order to be stayed; state whether any interim order is sought and its duration.'),
 ('Grounds', 'TAKE FURTHER NOTICE that the grounds of this application are contained in the accompanying affidavit of {{deponent}}, which shall be read and relied upon but briefly are:\n\na) The Applicant has filed a valid and competent appeal ({{appeal number}}) against the order of {{lower court judge}} in {{lower application}}.\nb) The appeal is meritorious and has a high chance of success.\nc) There are exceptional and special circumstances that warrant the application being filed directly in this Honourable Court.\nd) Continuing with {{lower application}} pending the appeal will occasion undue prejudice to the Applicant.\ne) Continuing with {{lower application}} on the strength of the impugned orders is an abuse of court process.\nf) If this application is not granted, the appeal will be rendered nugatory.\ng) The application has been brought without undue delay and it is just and equitable that it is granted.\n\nDATED at {{place and date}}.\n\n____________________________\n{{counsel}}\nCOUNSEL FOR THE APPLICANT\n\nGIVEN under my hand and the seal of this Honourable Court this {{issue date}}.\n\n____________________________\n{{court officer}}\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Cross-check every ground against the record: the notice of appeal, the memorandum of appeal, the impugned order, the lower court record and the ECCMIS history.'),
 ('Affidavit caption', CAPTION_TEMPLATE + 'AFFIDAVIT IN SUPPORT OF THE APPLICATION', 'Match the motion caption and the appeal and lower proceedings referenced there.'),
 ('Exceptional circumstances', 'I, {{deponent}} of {{address}}, do solemnly make oath and state as follows:\n\n1. That I am a {{capacity}} of sound mind, the Applicant herein, and I am well conversant with the facts of this matter. I swear this affidavit from my own knowledge and belief.\n\n2. That I have been advised by my advocates, whose advice I verily believe to be true, that the first court has no application on record for the orders impugned in the appeal; that the orders were made without an application, notice or hearing; and that extracting or enforcing such orders would be without basis on the record.\n\n3. That I have not received copies of the impugned orders through the ordinary process; I was first served with the extracted orders only after they had been uploaded to the court system on {{upload dates}}, although they were dated {{order dates}}.\n\n4. That the orders were made or uploaded after the hearing had been scheduled and in circumstances in which there was no procedural opportunity to be heard, and I swear this application without unreasonable delay.\n\n5. That the lower court has fixed {{lower hearing date}} for the further hearing of the lower proceedings, which date leaves too little time to seek the stay from that court.', 'Attach the orders as they were served, proof of the upload dates from the court system, the absence of any application on the record, and the proof of service or non-service of the impugned orders.'),
 ('The appeal and grounds of stay', '6. That the Applicant, being aggrieved by the said orders, lodged a notice of appeal on {{notice date}} and instituted {{appeal number}} on {{appeal filing date}} by filing the memorandum of appeal.\n\n7. That I have further been advised by my advocates, whose advice I verily believe to be true, that the appeal is meritorious and has a high chance of success, the grounds set out in the memorandum of appeal being, in summary:\na) That the learned trial judge erred in law and in fact in signing and issuing the substantive order without any application on the record and without an opportunity to be heard;\nb) That the learned trial judge erred in law and in fact in backdating the orders to {{order dates}}, the orders having only been uploaded to the court record on {{upload dates}};\nc) That the learned trial judge erred in law and in fact in signing a formal order in the absence of any application for it on the court record;\nd) That the learned trial judge erred in law and in fact in signing an order inconsistent with the record of the hearing of {{lower hearing date}};\ne) That the learned trial judge erred in permitting the extraction of an order that did not conform to the record of proceedings.', 'List only grounds actually raised in the memorandum of appeal; attach the notice of appeal and the memorandum of appeal; verify that the appeal is competent before swearing to its merits.'),
 ('Prejudice, abuse and nugatory', '8. That continuing with {{lower application}} pending this appeal will occasion undue prejudice to me, because:\na) The orders were issued without an application, notice or hearing, and I would now be required to defend proceedings that rest on orders I never had the chance to answer;\nb) Any order or enforcement step flowing from the lower hearing cannot be undone if the appeal succeeds, and damages cannot compensate me for them;\nc) The right to a fair hearing (including the right to be heard before orders are made against one) cannot be restored by a later award of damages.\n\n9. That proceeding pending this appeal would also be an abuse of court process, because:\na) Any hearing of the lower proceedings would proceed on orders for which no application is on the court record;\nb) Enforcement of the impugned orders would be enforcement of relief that was never applied for or served;\nc) Proceeding while the appeal is pending creates a risk of conflicting findings between the lower court and this Court on the same orders.\n\n10. That, if not granted, this application will render the appeal entirely nugatory: what is being enforced is the very orders under appeal, and a successful appeal would have no practical value.\n\n11. That this application has been brought without undue delay, and it is just and equitable that it be granted.', 'Ground the undue-prejudice and abuse-of-process averments in the record: dates of service, hearing dates, uploaded-order dates and the specific orders impugned; cite the constitutional fair-hearing guarantee where relevant and verify the current text.'),
 ('Written submissions', '12. That in support of this application, and by way of written submissions, the Applicant contends:\n\n(a) The law on stay of proceedings pending appeal is to be found in the recognised texts and authorities: a stay of proceedings is a discretionary, summary and inherent-jurisdiction exercise, sparingly granted, and only in exceptional circumstances; the understood test is whether the pending appeal raises undue prejudice or an abuse of the court process if the lower proceedings continue (verify the texts and authorities relied on, including any extract from Halsbury\'s Laws of England and the decisions of this Court, the High Court and the East African Community common market areas).\n\n(b) Exceptional circumstances exist where the orders sought to be relied on below were made without any application, notice or hearing, and the appeal challenges precisely those features of the record; continuing would foist on the Applicant the obligation to defend an application built on an absent foundation.\n\n(c) The appeal will be rendered nugatory if the lower proceedings continue, because what is sought to be enforced is the very subject matter of the appeal and a successful appeal would afford no practical remedy (verify the authorities on nugatory appeals and irreparable, non-compensatable prejudice).\n\n(d) The Applicant has not been guilty of undue delay; the application follows the impugned orders promptly and the constitutional fair-hearing right underpins the stay.\n\nWe pray that this Honourable Court finds that continuing with the lower proceedings will occasion undue prejudice to the Applicant and would amount to an abuse of court process, and that this application be granted.', 'Replace the schematic authorities with verified citations only; set out the hearing timeline, the ECCMIS chronology and the precise prejudice; never argue outside the record.'),
 ('Prayer and truth', '13. That whatever is stated above is true and correct to the best of my knowledge, save for such information whose source has been disclosed, which I also verily believe to be true.\n\nPRAYER\n\nThe Applicant prays that this Honourable Court be pleased to grant the orders sought in the notice of motion, with costs of the application.', 'Disclose every source of information; do not state facts from advocates as personal knowledge; confirm the prayer matches the orders in the motion.'),
 ('Jurat', 'SWORN / AFFIRMED by {{deponent}} at {{jurat place}} this {{jurat date}}.\n\n____________________________\nDEPONENT\n\nBEFORE ME:\n____________________________\nCOMMISSIONER FOR OATHS / NOTARY PUBLIC\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Complete only when actually sworn or affirmed before an authorised officer; confirm the jurat date precedes filing.')]

CAPTION = '''THE REPUBLIC OF UGANDA
IN THE COURT OF APPEAL OF UGANDA AT [COURT STATION]
CIVIL APPLICATION NO. [NUMBER] OF 2026
(Arising from Civil Appeal No. [NUMBER] of 2026)
(Arising from Miscellaneous Application No. [NUMBER] of 2026)
(Also arising out of Consolidated Civil Suit No. [NUMBER] of 2021 and Civil Suit No. [NUMBER] of 2024)

AAAA ........................................ APPLICANT
VERSUS
1. BBBB
2. CCCC
3. DDDD .................................... RESPONDENTS

'''
EXAMPLE = [
 ('Motion caption', CAPTION + 'NOTICE OF MOTION\n(Under Section 10 of the Judicature Act; Rules 2(2), 6(2)(b), 42(2) and 43 of the Judicature (Court of Appeal Rules) Directions, S.I. 13-10 - verify current citations)'),
 ('Hearing and orders', '''TAKE NOTICE that this Honourable Court shall be moved on the [day] of [month], 2026 at [time] or so soon thereafter as counsel for the Applicant can be heard for orders that:

1. The proceedings in Miscellaneous Application No. [NUMBER] of 2026 be stayed pending the hearing and final determination of Civil Appeal No. [NUMBER] of 2026.
2. The costs of this application be provided for.'''),
 ('Grounds', '''TAKE FURTHER NOTICE that the grounds of this application are contained in the accompanying affidavit of AAAA, which shall be read and relied upon but briefly are:

a) The Applicant filed a valid and competent appeal against the order of the learned trial judge in Miscellaneous Application No. [NUMBER] of 2026.
b) The appeal is meritorious and has high chances of success.
c) There are exceptional circumstances that warrant the application being filed directly in this Honourable Court.
d) Continuing with Miscellaneous Application No. [NUMBER] of 2026 pending this appeal will occasion undue prejudice to the Applicant.
e) Continuing with Miscellaneous Application No. [NUMBER] of 2026 on the strength of the impugned orders is an abuse of court process.
f) If this application is not granted, the appeal will be rendered nugatory.
g) The application has been brought without undue delay and it is just and equitable that it is granted.

Dated at Kampala this [day] of [month], 2026.

____________________________
EEEE Advocates
COUNSEL FOR THE APPLICANT

GIVEN under my hand and the seal of this Honourable Court this [day] of [month], 2026.

____________________________
REGISTRAR

DRAWN AND FILED BY:
EEEE Advocates, [address withheld]'''),
 ('Affidavit caption', CAPTION + 'AFFIDAVIT IN SUPPORT OF THE APPLICATION'),
 ('Exceptional circumstances', '''I, AAAA of c/o EEEE Advocates, do solemnly make oath and state as follows:

1. That I am an adult Ugandan of sound mind, the Applicant herein, and I am well conversant with the facts of this matter. I swear this affidavit from my own knowledge and belief.

2. That I have been advised by my lawyers, M/s EEEE Advocates, which advice I verily believe to be true, that:
(a) The High Court has no application on the record seeking the orders contained in the impugned temporary orders;
(b) The orders were dated [5 August] 2026 but were uploaded onto the court system only on [14 September] 2026 and [17 September] 2026;
(c) I never received with them any application, notice or hearing, and I have never had any opportunity to be heard on the orders;
(d) The matter has been fixed for further hearing on [18 November] 2026, which leaves [31] days within which to seek relief.

3. That I have not received with the extracted orders any preceding application before the lower court, and I swear this application without undue delay following service.

4. That the orders were made without an application, notice or hearing and in the absence of any procedural opportunity to answer them.

5. That the lower court has fixed [18 November] 2026 for the further hearing of the lower proceedings.'''),
 ('The appeal and grounds of stay', '''6. That, being aggrieved by the said orders, I lodged a notice of appeal on [1 September] 2026 and instituted Civil Appeal No. [NUMBER] of 2026 on [3 September] 2026 by filing the memorandum of appeal, copies of both being attached and marked "F" and "G" respectively.

7. That I have further been advised by my lawyers, which advice I verily believe to be true, that the intended appeal is meritorious and has high chances of success, the grounds set out in the memorandum of appeal being, in summary:
a) That the learned trial judge erred in law and in fact in signing and issuing the substantive temporary order, allegedly on [5 August] 2026, without any application, notice or hearing and contrary to the record of the hearing of that date;
b) That the learned trial judge erred in law and in fact in backdating the temporary order to [5 August] 2026, the order having only been uploaded onto the court record on [14 September] 2026 and [17 September] 2026;
c) That the learned trial judge erred in law and in fact in signing a formal temporary order in the absence of any application for it on the court record;
d) That the learned trial judge erred in law and in fact in signing an order stating that the temporary injunction had been granted until final disposal of the main application, contrary to the record of proceedings of [5 August] 2026;
e) That the learned trial judge erred in law and in fact in permitting the extraction of an order that did not conform to the record of proceedings.'''),
 ('Prejudice, abuse and nugatory', '''8. That continuing with Miscellaneous Application No. [NUMBER] of 2026 pending this appeal will occasion undue prejudice to me, because:
a) The orders were issued without an application, notice or hearing, and I would now be required to defend an application that rests on orders I never had the chance to answer;
b) Any order or enforcement steps following the hearing of [18 November] 2026 cannot be undone if my appeal succeeds, and damages cannot compensate me for them;
c) The constitutional right to a fair hearing cannot be restored by a later award of damages (verify the fair-hearing provisions of the Constitution and current decisions).

9. That continuing with the said proceedings pending this appeal would also be an abuse of court process, because:
a) Any hearing of [18 November] 2026 would proceed on orders for which no application is on the court record;
b) Enforcement of the impugned orders would be enforcement of relief that was never properly sought or served on me;
c) Proceeding with the main application while this appeal is pending creates a risk of conflicting findings between the final orders of the lower court and this Court's determination on the injunction orders under appeal.

10. That the appeal will be rendered entirely nugatory if this application is not granted: what is sought to be enforced is the very subject matter of the appeal, and, if the appeal succeeds, the relief would have no practical value.

11. That this application has been brought without undue delay, the impugned orders having been served on me on [date].'''),
 ('Written submissions', '''12. That in support of this application, and by way of written submissions, the Applicant contends:

(a) A stay of proceedings pending appeal is a discretionary, summary exercise of the court's inherent jurisdiction, sparingly granted and only in exceptional circumstances; the understood test is whether continuing below would occasion undue prejudice or an abuse of the court process (verify the recognised texts and authorities relied on before filing, including any extract from Halsbury's Laws of England and the decisions of the superior courts of record).

(b) Exceptional circumstances exist here because the orders sought to be relied on below were made without any application, notice or hearing, and this appeal challenges precisely those deficiencies; continuing would oblige the Applicant to defend proceedings built on an absent foundation.

(c) The appeal will be rendered nugatory if the lower proceedings continue, because what is sought to be enforced is the very subject matter of the appeal and a successful appeal would afford no practical or reversible remedy (verify the authorities on nugatory appeals and damages being an inadequate remedy).

(d) The Applicant has not been guilty of undue delay; the inherent fairness of the stay is underpinned by the constitutional right to a fair hearing and to be heard before orders are made against a person.

We pray that this Honourable Court finds that continuing with the lower proceedings will occasion undue prejudice to the Applicant and would amount to an abuse of court process, and that this application be granted.'''),
 ('Prayer and truth', '''13. That whatever is stated above is true and correct to the best of my knowledge, save for such information whose source has been disclosed above, which I also verily believe to be true.

PRAYER

The Applicant prays that this Honourable Court be pleased to grant the orders sought in the notice of motion, with costs of the application.'''),
 ('Jurat', '''SWORN / AFFIRMED by AAAA at Kampala this [day] of [month], 2026.

____________________________
DEPONENT

BEFORE ME:
____________________________
COMMISSIONER FOR OATHS / NOTARY PUBLIC

DRAWN AND FILED BY:
EEEE Advocates, [address withheld]''')]
