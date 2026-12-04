"""Respondent's written arguments/submissions in opposition to a bill of costs at taxation."""

CAPTION_TEMPLATE = '''THE REPUBLIC OF UGANDA
IN {{court}}
{{taxation application number}}
{{originating proceedings}}

{{applicant}} .................................. APPLICANT/PLAINTIFF
VERSUS
{{respondent}} .................................. RESPONDENT/DEFENDANT

'''
SECTIONS = [
 ('Caption', CAPTION_TEMPLATE + 'RESPONDENT\'S ARGUMENTS IN OPPOSITION TO BILL OF COSTS', 'Verify the taxation application number, the originating proceedings from which it arises, the court and the parties as they appear on the application and on the bill.'),
 ('Preliminary objections', 'The Respondent shall, at the hearing of the Applicant\'s Bill of Costs, raise the following preliminary objections on points of law:\n\n1. That {{objection one}} (Items {{objection items one}}).\n\n2. That {{objection two}}.\n\n3. That {{objection three}}.\n\n4. That {{objection four}}.\n\n5. That {{objection five}}.\n\n6. That {{objection six}}.', 'Formulate preliminary objections on points of law only; tie each objection to the items it impugns; do not allege fraud or bad faith without particulars. Typical grounds: costs of a separate proceeding; manifest excess; fees for attending taxation placed inside the bill instead of at the end with the amount left blank for the taxing officer; duplicated items; mathematical inconsistencies between items, subtotals and the grand total; ambiguous presentation of the party on whose behalf the bill is filed.'),
 ('Prayer on the objections', 'WHEREFORE, the Respondent shall pray that:\n\na) The preliminary objections be upheld.\n\nb) The Bill of Costs be struck out as incompetent.\n\nc) The costs of the preliminary objections be awarded to the Respondent.', 'The prayer on the objections must be dispositive in terms; if objections fail, the opposition on the merits applies in the alternative.'),
 ('Item-by-item opposition', 'WITHOUT PREJUDICE TO THE FOREGOING;\n\n{{item one number}} - {{item one description}} UGX {{item one claim}} - OPPOSED\na) {{item one ground}}.\nb) {{item one authority}}.\nc) {{item one alternative}}.\nd) It is proposed to be allowed at UGX {{counter figure one}}.\n\n{{item two number}} - {{item two description}} UGX {{item two claim}} - OPPOSED\na) {{item two ground}}.\nb) {{item two authority}}.\nc) {{item two alternative}}.\nd) It is proposed to be allowed at UGX {{counter figure two}}.\n\n{{further items}}', 'Repeat the pattern per item: (a) ground of objection, (b) authority, (c) alternative position, (d) the proposed allowance; every opposed item needs its own counter-figure or disallowance; cite the scale/schedule item for each fee claimed.'),
 ('Opposition to attendances and disbursements', 'In respect of {{attendances items}}, the Respondent objects on the following grounds:\na) {{attendances ground}}.\nb) {{electronic filing ground}}.\nc) {{clerk attendances ground}}.\nd) {{voucher ground}}.\ne) It is proposed that {{attendances outcome}}.', 'Support the opposition to attendances and disbursements with the ECCMIS/electronic-filing position and the receipts requirement; do not oppose any item properly vouched.'),
 ('Prayer', 'WHEREFORE, it is prayed that:\n\na) The preliminary objections be upheld and the Bill of Costs be struck out as incompetent.\n\nb) In the alternative, the Bill of Costs be taxed and allowed only to the extent of the counter-figures proposed above and the items wholly disallowed be allowed at NIL.\n\nc) The costs of and incidental to this opposition be awarded to the Respondent.', 'The alternative prayer must mirror the item-by-item counter-figures; quantify the counter-total if possible; claim costs expressly.'),
 ('Drawn and filed', 'DATED at {{place}} this {{day}} day of {{month}}, {{year}}.\n\n____________________________\nCOUNSEL FOR THE RESPONDENT\n\nDRAWN & FILED BY:\n{{filing details}}', 'Sign in the correct capacity; serve on the Applicant\'s counsel; file within the time fixed by the taxation directions; keep the filing within the page and ECCMIS format limits.')]

CAPTION = '''THE REPUBLIC OF UGANDA
IN {{court}}
{{taxation application number}}
{{originating proceedings}}

{{applicant}} .................................. APPLICANT/PLAINTIFF
VERSUS
{{respondent}} .................................. RESPONDENT/DEFENDANT

'''
EXAMPLE = [
 ('Caption', CAPTION + 'RESPONDENT\'S ARGUMENTS IN OPPOSITION TO BILL OF COSTS'),
 ('Preliminary objections', '''The Respondent shall, at the hearing of the Applicant's Bill of Costs, raise the following preliminary objections on points of law:

1. That the Applicant's Bill of Costs is irregular, incompetent and improperly constituted to the extent that it incorporates costs and expenses allegedly incurred in a separate proceeding which was not the subject of these proceedings (Items 1-3).

2. The Bill of Costs is manifestly excessive, unreasonable and disproportionate to the nature, complexity, importance and work reasonably required in these proceedings.

3. That the Bill of Costs is defective insofar as it incorporates and quantifies fees for attending taxation within the body of the Bill instead of placing the relevant item at the end and leaving the amount blank for completion by the taxing officer.

4. The Bill contains duplicated, repetitive and unnecessary items of expenditure which ought not to be separately charged or passed on to the Respondent.

5. That the Bill of Costs is incompetent and incapable of proper taxation in its present form owing to material mathematical inconsistencies between the individual items, the stated subtotals and the grand total.

6. That the Bill of Costs is irregularly presented and materially ambiguous as to the party on whose behalf it is filed.'''),
 ('Prayer on the objections', '''WHEREFORE, the Respondent shall pray that:

a) The preliminary objections be upheld.

b) The Bill of Costs be struck out as incompetent.

c) The costs of the preliminary objections be awarded to the Respondent.'''),
 ('Item-by-item opposition', '''WITHOUT PREJUDICE TO THE FOREGOING;

Item 1 - Instruction fees: UGX 10,000,000 - OPPOSED
a) An instruction fee of UGX 10,000,000 is excessive and unjustified, particularly in the absence of any demonstrated complexity, novelty, exceptional responsibility or unusual difficulty.
b) The Applicant has not demonstrated the value of the subject matter, the importance of the application, the nature of the questions involved or the amount of work reasonably undertaken to justify the sum claimed.
c) In the alternative, in the absence of an ascertained subject matter, the instruction fee should be assessed at the fee under the applicable scale or at the minimum prescribed.
d) It is proposed to be allowed at UGX 75,000.

Item 2 - Perusal of Notice of Motion and annexures: UGX 1,000,000 - OPPOSED
a) The Respondent objects to this item on the ground that perusals ordinarily form part of the work covered by the instruction fee unless a separate charge is expressly authorised.
b) The applicable schedule permits perusals only on the basis of folios proved.
c) In the absence of folio count or receipt, no separate charge is permissible.
d) It is proposed to be wholly disallowed (NIL).

Items 5, 12 and 19 - Photocopying charges: UGX 450,000
a) The Respondent objects to the photocopying charges in the absence of evidence of the actual number of pages copied, the applicable copying rates and receipts.
b) The applicable schedule reimburses photocopying at the proved actual cost only.
c) In the absence of vouchers, the claimed rates are unverifyable.
d) It is proposed that this item be allowed at UGX 50,000.'''),
 ('Opposition to attendances and disbursements', '''In respect of the attendances items, the Respondent objects on the following grounds:
a) Attendances by the clerk at court, banks and other offices for obtaining assessment forms, paying court fees, collecting receipts, filing and serving documents are routine administrative functions which should not attract the excessive charges claimed without proof of the actual time spent, the applicable remuneration scale and the necessity of each separate attendance.
b) The attendances at the bank to pay court fees and subsequently collecting URA receipts are electronically generated; no separate journeys were required.
c) The attendances at the clerk's rate amount to luxury and are not separately chargeable where electronically generated.
d) Photocopying and similar expenses must be vouched; they are reimbursable only against receipts.
e) It is proposed that these items be wholly disallowed (NIL).'''),
 ('Prayer', '''WHEREFORE, it is prayed that:

a) The preliminary objections be upheld and the Bill of Costs be struck out as incompetent.

b) In the alternative, the Bill of Costs be taxed and allowed only to the extent of the counter-figures proposed above and the items wholly disallowed be allowed at NIL.

c) The costs of and incidental to this opposition be awarded to the Respondent.'''),
 ('Drawn and filed', '''DATED at [place] this [day] day of [month], 20[year].

____________________________
COUNSEL FOR THE RESPONDENT

DRAWN & FILED BY:
[FIRM] ADVOCATES, [address withheld]''')]
