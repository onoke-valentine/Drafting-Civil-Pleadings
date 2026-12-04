"""Application for execution of a decree (itemized application form, Order 22)."""

CAPTION_TEMPLATE = '''THE REPUBLIC OF UGANDA
IN THE {{court}} AT {{station}}
CIVIL SUIT NO. {{suit number}} OF {{year}}

{{plaintiff}} .................................. PLAINTIFF
VERSUS
{{defendants}} .................................. DEFENDANTS

'''
SECTIONS = [
 ('Caption', CAPTION_TEMPLATE + 'APPLICATION FOR EXECUTION', 'Verify the court, station, suit number, the parties and their order as they appear on the record; confirm the decree to be executed and that it is capable of execution.'),
 ('Application', "WE, {{counsel for the decree holder}}, Counsel for the Decree-Holder, apply for execution of the decree set forth below:\n\nNUMBER OF THE SUIT | | {{suit number}}\nNAME OF PARTIES | | {{parties}}\nDATE OF DECREE | | {{date of decree}}\nWHETHER ANY APPEAL PREFERRED FROM DECREE | | {{appeal or NO}}\nPAYMENT OF ADJUSTMENT IF ANY, THE DATE AND RESULT | | {{adjustment or NONE}}\nPREVIOUS APPLICATIONS, IF ANY, THE DATE AND RESULT | | {{previous applications or NIL}}\nTHE DECREE OR OTHER RELIEF GRANTED HEREBY TOGETHER WITH PARTICULARS OF ANY CROSS INTEREST DUE UPON AMOUNT WITH INTEREST DUE ON THE DECREE | | {{decree particulars}}\nAMOUNT OF COSTS, IF ANY, AWARDED | | {{costs or NONE}}\nAGAINST WHOM TO BE EXECUTED | | {{persons against whom}}\nMODE IN WHICH THE ASSISTANCE OF THE COURT IS REQUIRED | | {{mode of execution}}", 'Complete every row of the table; express each amount in words and figures; if any row is not applicable write NONE rather than leaving it blank; the mode of execution must match a mode known to Order 22.'),
 ('Declaration', 'We {{counsel for the decree holder}}, Counsel for the Decree-Holder, declare that what is stated in this application is true to the best of my knowledge and belief.', 'The declaration must be signed by the advocate or the decree holder personally as the form requires; do not sign before the table is complete and accurate.'),
 ('Dated and signed', 'DATED at {{place}} this {{day}} day of {{month}}, {{year}}.\n\n____________________________\n{{counsel for the decree holder}}\nCOUNSEL FOR THE DECREE-HOLDER', 'Date the application on the day of filing; sign legibly.'),
 ('Drawn and filed by', 'DRAWN & FILED BY:\n{{filing details}}', 'Give the filing firm and address for service; attach a certified copy of the decree and any taxation certificate relied on.')]

CAPTION = '''THE REPUBLIC OF UGANDA
IN THE CHIEF MAGISTRATE'S COURT OF [STATION] AT [PLACE]
CIVIL SUIT NO. [NUMBER] OF [YEAR]

AAAA .................................. PLAINTIFF
VERSUS
BBBB & CCCC .......................... DEFENDANTS

'''
EXAMPLE = [
 ('Caption', CAPTION + 'APPLICATION FOR EXECUTION'),
 ('Application', '''WE, [FIRM] Advocates, Counsel for the Decree-Holder, apply for execution of the decree set forth below:

NUMBER OF THE SUIT | | Civil Suit No. [NUMBER] of [YEAR]
NAME OF PARTIES | | AAAA VERSUS BBBB & CCCC
DATE OF DECREE | | [DATE OF DECREE]
WHETHER ANY APPEAL PREFERRED FROM DECREE | | NO
PAYMENT OF ADJUSTMENT IF ANY, THE DATE AND RESULT | | NONE
PREVIOUS APPLICATIONS, IF ANY, THE DATE AND RESULT | | NIL
THE DECREE OR OTHER RELIEF GRANTED HEREBY TOGETHER WITH PARTICULARS OF ANY CROSS INTEREST DUE UPON AMOUNT WITH INTEREST DUE ON THE DECREE | | [DECRETAL SUM IN WORDS] ([AMOUNT IN FIGURES]) being the decretal sum, with interest at [RATE] per cent per annum from the date of the decree until payment in full
AMOUNT OF COSTS, IF ANY, AWARDED | | [COSTS AMOUNT] as taxed
AGAINST WHOM TO BE EXECUTED | | 1. BBBB\n2. CCCC
MODE IN WHICH THE ASSISTANCE OF THE COURT IS REQUIRED | | EXECUTION OF WARRANT OF ATTACHMENT AND SALE OF THE DECREE-DEBTOR'S PROPERTY'''),
 ('Declaration', 'We [FIRM] Advocates, Counsel for the Decree-Holder, declare that what is stated in this application is true to the best of my knowledge and belief.'),
 ('Dated and signed', '''DATED at [PLACE] this [DAY] day of [MONTH], [YEAR].

____________________________
[FIRM] Advocates
COUNSEL FOR THE DECREE-HOLDER'''),
 ('Drawn and filed by', '''DRAWN & FILED BY:
[FIRM] Advocates, [address withheld]''')]
