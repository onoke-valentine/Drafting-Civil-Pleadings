"""Bill of costs for taxation in a Court of Appeal civil matter."""

CAPTION_TEMPLATE = '''THE REPUBLIC OF UGANDA
IN {{court}}
{{appeal number}}

{{appellant}} ............................ APPELLANT
VERSUS
{{respondent}} ........................... RESPONDENT

'''
SECTIONS = [
 ('Caption', CAPTION_TEMPLATE + '{{bill of costs-type}}', 'Verify the appeal number and the capacity in which the bill is drawn (appellant or respondent); confirm the taxation jurisdiction of the court and the tariff/scale in force.'),
 ('Worked table', 'DATE | ITEM | PARTICULARS OF SERVICES | SCALE OF CHARGES | AMOUNT TAXED\n---- | ---- | ------- | ------- | -------\n{{date 1}} | 1 | Attendance to client before instructions | {{folio/scale 1}} | {{amount 1}}\n{{date 2}} | 2 | Perusing the judgment of the High Court {{folios}} folio | {{folio/scale 2}} | {{amount 2}}\n{{date 3}} | 3 | Attendance to the clerk to receive the appeal | {{folio/scale 3}} | {{amount 3}}\n{{date 4}} | 4 | Perusing record of appeal of the Court of Appeal | {{folio/scale 4}} | {{amount 4}}\n{{date 5}} | 5 | Perusing supplementary record of appeal of the Court of Appeal | {{folio/scale 5}} | {{amount 5}}\n{{date 6}} | 6 | For instructions to conduct the appeal, value of judgment {{sum}} plus interest at {{rate}} p.a. for {{years}} years equal to {{sum}}, totalling {{total sum}} | {{scale 6}} | {{amount 6}}\n{{date 7}} | 7 | Drafting legal opinion | {{folio/scale 7}} | {{amount 7}}\n{{date 8}} | 8 | Undertaking research on legal authorities and statutory law; making {{copies}} copies for the court and parties | {{folio/scale 8}} | {{amount 8}}\n{{date 9}} | 9 | Drafting written submissions on appeal; undertaking research on legal authorities and statutory law; making {{copies}} copies for the court and parties | {{folio/scale 9}} | {{amount 9}}\n{{date 10}} | 10 | Attendance at the Registry to file the submissions | {{folio/scale 10}} | {{amount 10}}\n{{date 11}} | 11 | Attendance at the appellant to serve the submissions | {{folio/scale 11}} | {{amount 11}}\n{{date 12}} | 12 | Attendance at the clerk to receive the notice of {{application}} | {{folio/scale 12}} | {{amount 12}}\n{{date 13}} | 13 | Instructions to oppose {{application}} | {{scale 13}} | {{amount 13}}\n{{date 14}} | 14 | Undertaking research on legal authorities and the statutory law; making {{copies}} copies for the court and parties | {{folio/scale 14}} | {{amount 14}}\n{{date 15}} | 15 | Attendance at the Registry to file an application | {{folio/scale 15}} | {{amount 15}}\n{{date 16}} | 16 | Attendance to serve the application | {{folio/scale 16}} | {{amount 16}}\n{{date 17}} | 17 | Drafting affidavit in reply | {{folio/scale 17}} | {{amount 17}}\n{{date 18}} | 18 | Attendance at the Registry to file the affidavit in reply | {{folio/scale 18}} | {{amount 18}}\n{{date 19}} | 19 | Attendance to serve the affidavit in reply | {{folio/scale 19}} | {{amount 19}}\n{{date 20}} | 20 | Drawing affidavit of service and filing and making {{copies}} copies for the court and parties | {{folio/scale 20}} | {{amount 20}}\n{{date 21}} | 21 | Attendance at the Registry to file the bill of costs | {{folio/scale 21}} | {{amount 21}}\n{{date 22}} | 22 | Attendance at court for taxation | {{folio/scale 22}} | {{amount 22}}\n\nSUB TOTAL (FEES) {{fees subtotal}}', 'Keep each item accurate to the file; verify the folio count against the pleadings; verify the tariff/scale and whether items may be lumped by agreement; claim only services actually rendered.'),
 ('Item instructions fees', 'For instructions to appear/conduct the appeal, the value of the subject matter is {{value}}; the applicable scale is {{scale}}; the fee allowed is {{instructions fee}}.\n\nInstructions fees for each opposed interlocutory application are fixed by the tariff at {{application instructions fee}} each; applications allowed are {{applications}}.\n\nAttendances and submissions are computed on a folio basis; one folio is {{words}} words; the submissions drawn occupy {{folios}} folio; the record and supplementary record number {{folios}} folio.', 'State the value of the subject matter transparently; verify the tariff in force and whether VAT, disbursements and the hearing fee are claimed separately; do not stack folio counts dishonestly.'),
 ('Disbursements', 'DISBURSEMENTS\n\n{{court fee 1}} | {{disbursement amount 1}}\nCourt fees for affidavit in reply ({{application}}) | {{disbursement amount 1}}\n{{court fee 2}} | {{disbursement amount 2}}\nFees for commissioning affidavit in reply | {{disbursement amount 2}}\n{{court fee 3}} | {{disbursement amount 3}}\nCourt fees for affidavit in support ({{application}}) | {{disbursement amount 3}}\n{{commissioning fee}} | {{disbursement amount 4}}\nFees for commissioning affidavit in support | {{disbursement amount 4}}\n{{transportation fee}} | {{disbursement amount 5}}\nTransportation for commissioning, filing and serving court process | {{disbursement amount 5}}\n{{transportation}} | {{disbursement amount 6}}\nTransportation for counsel in private car to attend court {{times}} times @ {{rate}} for hearings and all filings and related attendances | {{disbursement amount 6}}\n{{client transport}} | {{disbursement amount 7}}\nTransportation for client to attend court {{times}} times @ {{rate}} each attendance | {{disbursement amount 7}}\n\nSUB TOTAL (DISBURSEMENTS) {{disbursements subtotal}}\n\nGRAND TOTAL {{grand total}}', 'Disbursements must be vouched; attach receipts where obtainable; transport claims need number of attendances and rate; leave VAT to be claimed separately if applicable.'),
 ('Certification', 'I CERTIFY that the folios identified in this Bill are a true reflection of the folio in the pleadings.\n\nDATED this {{day}} day of {{month}}, {{year}}.\n\n____________________________\n{{counsel}}\nCOUNSEL FOR THE {{capacity}}\n\nTO BE SERVED UPON\n{{service addressee}}', 'The certification is personal; amend any folio that does not reconcile with the pleadings before signing.'),
 ('Taxation certificate', 'TAXATION CERTIFICATE\n\nTHIS BILL OF COSTS is taxed and allowed at {{taxed sum}}\n\nGIVEN under my hand and seal of this Court this {{day}} day of {{month}}, {{year}}.\n\n____________________________\n{{taxing master}}\n\nDRAWN & FILED BY:\n{{filing details}}', 'Leave the taxation certificate block blank until taxed; confirm the taxation date, the officer and whether apportionment between parties applies.')]

CAPTION = '''THE REPUBLIC OF UGANDA
IN THE COURT OF APPEAL OF UGANDA
CIVIL APPEAL NO. [NUMBER] OF [YEAR]

AAAA ..................................... APPELLANT
VERSUS
BBBB .................................... RESPONDENT

'''
EXAMPLE = [
 ('Caption', CAPTION + 'RESPONDENT\'S BILL OF COSTS'),
 ('Worked table', '''DATE | ITEM | PARTICULARS OF SERVICES | SCALE OF CHARGES | AMOUNT TAXED
---- | ---- | ------- | ------- | -------
[12 December] [2017] | 1 | Attendance to client before instructions | Perusing judgment of the High Court [51] folio | [0/=]
[same date] | 2 | Attendance to the clerk to receive the appeal | | [0/=]
[01/02/2019] | 3 | Perusing the record of appeal of the Court of Appeal [882] folio | | [0/=]
[same date] | 4 | Perusing the supplementary record of appeal | | [0/=]
[19/09/2018] | 5 | For instructions to conduct the appeal, value of judgment at [200,000,000] plus interest at [14]% p.a. for [9] years equal to [252,000,000], totalling [452,000,000] | Appeal being complex and unique and raising substantial questions of law | [35,000,000/=]
[same date] | 6 | Drafting legal opinion | | [70,000,000/=] (covering items 1-7, 10-13, 61-65, 71-78)
[08/10/2018] | 7 | Undertaking research on legal authorities and statutory law; making [6] copies for the court and parties | | [0/=]
[18/09/2018] | 8 | Instructions to oppose the application [77] of [2018] | | [35,000,000/=] (covering items 14-16, 19, 20, 23, 35)
[19/09/2018] | 9 | Drawing Affidavit in reply [2] folio; making [6] copies for the court and parties | | [0/=]
[09/10/2018] | 10 | Attendance at Registry to file Submissions | | [3,000,000/=] (covering items 21-22, 42-46)
[12/03/2018] | 11 | Instructions to oppose the motion in Civil Application No. [93] of [2018] for interim remedies | | [35,000,000/=] (covering items 24-28)
[15/05/2018] | 12 | Attendance at Registry to file the Motion | | [0/=]
[31/07/2018] | 13 | Attendance to receive Affidavit in reply to the application | | [0/=]
[08/08/2018] | 14 | For instructions to file the application in the appeal whose value is [452,000,000] | | [35,000,000/=] (covering items 39-40)
[04/02/2019] | 15 | Attendance at Court to hear submissions by parties | | [0/=]
[28/05/2020] | 16 | Drawing letter to registrar on composition of the Appeal Panel | [100,000/=] | [0/=]
[26/04/2020] | 17 | Drawing letter requesting proceedings | [100,000/=] | [0/=]
[16/10/2018] | 18 | Drawing Respondent's Submissions in Civil Application No. [77] of [2018] [14] folio | | [3,000,000/=] (covering items 21, 22)
[20/03/2020] | 19 | Making [4] copies for the court and parties | | [0/=]
[13/09/2018] | 20 | Instructions to oppose the application in Civil Application No. [239] of [2018] | | [35,000,000/=] (covering items 47-51, 55, 59, 60)
[01/10/2018] | 21 | Drawing Affidavit in reply [2] folio | | [0/=]
[07/08/2018] | 22 | Drawing supplementary Affidavit in reply and preparing attachments [8] folio | | [3,000,000/=]

SUB TOTAL (FEES) [236,400,000/=]'''),
 ('Item instructions fees', '''For instructions to appear/conduct the appeal, the value of the subject matter is [452,000,000]; the applicable scale is the appropriate tariff for complex appeals; the fee allowed is [35,000,000/=].

Instructions fees for each opposed interlocutory application are fixed by the tariff at [35,000,000/=] each; applications allowed are applications No. [77], [78], [93], [239] of [2018].

Attendances and submissions are computed on a folio basis; one folio is [250] words; the submissions drawn occupy [11] to [21] folio; the record and supplementary record number [882] folio.'''),
 ('Disbursements', '''DISBURSEMENTS

[1500/=] | Court fees for affidavit in reply in CA No. [239] of [2018]
[10,000/=] | Fees for commissioning affidavit in reply
[20,000/=] | Transportation for commissioning, filing and serving court process
[1500/=] | Court fees for affidavit in support of CA No. [93] of [2018]
[10,000/=] | Fees for commissioning affidavit in support
[20,000/=] | Transportation for commissioning, filing and serving court process
[1,600,000/=] | Transportation for Counsel in private car to attend court [16] times @ [100,000/=] for hearings and all filings and related attendances
[750,000/=] | Transportation for client from [Masindi] to Kampala to attend court [5] times @ [150,000/=] each attendance

SUB TOTAL (DISBURSEMENTS) [2,456,000/=]

GRAND TOTAL [238,856,000/=]'''),
 ('Certification', '''I CERTIFY that the folios identified in this Bill are a true reflection of the folio in the pleadings.

DATED this [day] of [month], [year].

____________________________
[EEEE] Advocates
COUNSEL FOR THE RESPONDENT

TO BE SERVED UPON
[CCCC LIMITED]
Legal Department
[address withheld]'''),
 ('Taxation certificate', '''TAXATION CERTIFICATE

THIS BILL OF COSTS is taxed and allowed at [________]/=

GIVEN under my hand and seal of this Court this [day] day of [month], [year].

____________________________
REGISTRAR / ASSISTANT REGISTRAR

DRAWN & FILED BY:
[EEEE] Advocates, [address withheld]''')]
