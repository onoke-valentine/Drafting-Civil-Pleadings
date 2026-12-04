"""Application for execution of a consent judgment by arrest and detention (Order 22)."""

CAPTION_TEMPLATE = '''THE REPUBLIC OF UGANDA
IN THE {{court}}
MISCELLANEOUS APPLICATION NO. {{application number}} OF {{year}}
(ARISING FROM CIVIL SUIT NO. {{suit number}} OF {{year}})

{{applicant}} .................................. APPLICANT/PLAINTIFF
VERSUS
{{respondent}} .................................. RESPONDENT/DEFENDANT

'''
SECTIONS = [
 ('Caption', CAPTION_TEMPLATE + 'APPLICATION FOR EXECUTION OF CONSENT JUDGMENT', 'Verify the court, the application number allocated by the registry, the underlying civil suit from which the consent judgment was taken, and the parties exactly as they appear on the consent judgment.'),
 ('Application table', 'WHEREAS, {{applicant}}, the plaintiff in the above Civil Suit through {{counsel}}, hereby apply for execution of the consent Judgment herein set forth:\n\nNUMBER OF THE SUIT | | {{suit number}}\nDATE OF CONSENT JUDGMENT/ORDER | | {{consent date}}\nWHETHER ANY APPEAL PREFERRED | | {{appeal or NONE}}\nPAYMENT OR ADJUSTMENT MADE (IF ANY) | | {{adjustment or NONE}}\nPREVIOUS APPLICATIONS, IF ANY, WITH DATE AND RESULT | | {{previous applications or NONE}}\nAMOUNT WITH INTEREST DUE UPON DECREE AND THE RELIEF GRANTED THEREBY TOGETHER WITH PARTICULARS OF ANY CROSS DECREE | | {{decree particulars}}\nAMOUNT OF COSTS, IF ANY AWARDED | | {{costs awarded}}\nTOTAL | | {{total}}\nAGAINST WHOM TO BE EXECUTED | | {{persons against whom}}', 'Complete every row of the table from the consent judgment and the record; state each amount in words and figures; if a row does not apply write NONE rather than leaving it blank; verify the consent judgment was approved by the court and entered under its hand and seal before applying.'),
 ('Mode of execution', 'MODE IN WHICH THE ASSISTANCE OF COURT IS REQUIRED\n\nBy way of Arrest and Detention of the Judgment Debtor.', 'Arrest and detention in civil prison is available for decrees for payment of money where the judgment debtor is able to pay but refuses or neglects; verify the decree qualifies, that a means/ability inquiry is required or has been undertaken, that the court in question has power to order civil imprisonment for this decree, and swear the particulars of the judgment debtor\'s ability to pay if the form or the court requires it.'),
 ('Consent judgment extract', 'BY CONSENT OF both parties before {{presiding officer}} and with the approval of this Honourable Court, it is ORDERED as follows:\n\n1. THAT the Defendant do pay UGX {{decretal sum}} to the Plaintiff.\n\n2. THAT in default of payment of the said sum, the Defendant do {{default consequence, for example pay interest at an agreed rate or be liable to execution}}.\n\n3. THAT the Defendant shall further pay UGX {{costs}} as costs of the suit.\n\n4. THAT this consent judgment shall be the full and final agreement of the parties in respect of the claims the Plaintiff has against the Defendant.\n\n5. THAT the Plaintiff shall commence execution Proceedings against the Defendant in case of default of any of the terms of the consent Judgement.\n\nENTERED under my Hand and the Seal of this Court this {{day}} day of {{month}}, {{year}}.\n\n____________________________\n{{presiding officer}}', 'Attach a certified copy or stamped copy of the consent judgment; check that the consent terms are precisely those of the signed agreement, that the presiding officer approved it, that the signatures of both parties (or their counsel) are on the record, and that the extract lodged with the application is identical to the entered consent.'),
 ('Dated and signed', 'DATED at {{place}} this {{day}} day of {{month}}, {{year}}.\n\n____________________________\nCOUNSEL FOR THE PLAINTIFF\n\nDRAWN & FILED BY:\n{{filing details}}', 'Date the application on the day of filing; the address for service must be that of counsel on record; the court normally issues a notice to show cause before a warrant of arrest issues, so file a copy for the judgment debtor to be served or serve personally as the registry directs.')]

CAPTION = '''THE REPUBLIC OF UGANDA
IN THE CHIEF MAGISTRATE'S COURT OF [STATION] AT [PLACE]
MISCELLANEOUS APPLICATION NO. [NUMBER] OF 20[YEAR]
(ARISING FROM CIVIL SUIT NO. [NUMBER] OF 20[YEAR])

AAAA .................................. APPLICANT/PLAINTIFF
VERSUS
BBBB & CCCC .......................... RESPONDENTS/DEFENDANTS

'''
EXAMPLE = [
 ('Caption', CAPTION + 'APPLICATION FOR EXECUTION OF CONSENT JUDGMENT'),
 ('Application table', '''WHEREAS, AAAA, the plaintiff in the above Civil Suit through [FIRM] Advocates, hereby apply for execution of the consent Judgment herein set forth:

NUMBER OF THE SUIT | | Civil Suit No. [NUMBER] of 20[YEAR]
DATE OF CONSENT JUDGMENT/ORDER | | [day] February 20[year]
WHETHER ANY APPEAL PREFERRED | | NO
PAYMENT OR ADJUSTMENT MADE (IF ANY) | | NONE
PREVIOUS APPLICATIONS, IF ANY, WITH DATE AND RESULT | | NONE
AMOUNT WITH INTEREST DUE UPON DECREE AND THE RELIEF GRANTED THEREBY TOGETHER WITH PARTICULARS OF ANY CROSS DECREE | | [decretal sum in words] (UGX [AMOUNT]/=) together with interest thereon at the agreed rate from the date of default until payment in full
AMOUNT OF COSTS, IF ANY AWARDED | | [costs in figures]/= as costs of the suit
TOTAL | | UGX [TOTAL IN FIGURES]/= ([total in words])
AGAINST WHOM TO BE EXECUTED | | 1. BBBB\n2. CCCC'''),
 ('Mode of execution', '''MODE IN WHICH THE ASSISTANCE OF COURT IS REQUIRED

By way of Arrest and Detention of the Judgment Debtor.'''),
 ('Consent judgment extract', '''BY CONSENT OF both parties before H/W [PRESIDING OFFICER] and with the approval of this Honourable Court, it is ORDERED as follows:

1. THAT the Defendant do pay UGX [decretal sum] to the Plaintiff.

2. THAT in default of payment of the said sum, the Defendant do pay interest at the agreed rate.

3. THAT the Defendant shall further pay UGX [costs] as costs of the suit.

4. THAT this consent judgment shall be the full and final agreement of the parties in respect of the claims the Plaintiff has against the Defendant.

5. THAT the Plaintiff shall commence execution Proceedings against the Defendant in case of default of any of the terms of the consent Judgement.

ENTERED under my Hand and the Seal of this Court this [day] day of February, 20[year].

____________________________
CHIEF MAGISTRATE'''),
 ('Dated and signed', '''DATED at [PLACE] this [day] day of September, 20[year].

____________________________
COUNSEL FOR THE PLAINTIFF

DRAWN & FILED BY:
[FIRM] Advocates, [address withheld]''')]
