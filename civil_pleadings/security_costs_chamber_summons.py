"""Chamber summons, supporting affidavit and summary of evidence for security for costs."""

CAPTION_TEMPLATE = '''THE REPUBLIC OF UGANDA
IN {{court}}
MISCELLANEOUS APPLICATION NO. {{application number}}
(ARISING FROM {{related proceedings}})

{{applicant}} ............................ APPLICANT
VERSUS
{{respondent}} ........................... RESPONDENT

'''
SECTIONS = [
 ('Summons caption', CAPTION_TEMPLATE + 'CHAMBER SUMMONS\n(Under {{procedural basis}})', 'Verify the court, related proceedings and procedural basis.'),
 ('Orders sought', 'LET ALL PARTIES CONCERNED attend the Trial Judge in Chambers at {{court}} on {{hearing date and time}} or soon thereafter as counsel for the Applicant can be heard for orders that:\n\n1. {{security for costs}}.\n2. Costs of this application be provided for.', 'Identify the proceedings covered and the amount and form of security sought.'),
 ('Grounds', 'The grounds upon which this application is based are set out in the affidavit of {{deponent}}, which is Attached Hereto and relied upon at the hearing, but briefly are:\n\n1. {{foreign party}}.\n2. {{proceedings lack merit}}.\n3. {{prejudice}}.\n4. {{security amount}}.\n5. {{prospects}}.\n6. {{justice}}.', 'State supported grounds and connect them to the security sought.'),
 ('Issue and service', 'THESE SUMMONS HAVE BEEN TAKEN OUT BY {{applicant advocates}}.\n\nGIVEN under my hand and the seal of the Court this {{issue date}}.\n\n____________________________\n{{court officer}}\n\nTO BE SERVED UPON:\n{{respondent advocates}}\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Verify issue, service and the correct advocates.'),
 ('Affidavit caption', CAPTION_TEMPLATE + 'AFFIDAVIT IN SUPPORT', 'Match the summons and related proceedings.'),
 ('Affidavit', 'I, {{deponent}} of {{address}}, do hereby take oath and depose as follows:\n\n1. THAT {{capacity}}.\n\n2. THAT {{respondent status}}.\n\n3. THAT {{financial status}}.\n\n4. THAT {{proceedings lack merit}}.\n\n5. THAT {{prejudice}}. {{annexures}}.\n\n6. THAT {{security amount}}.\n\n7. THAT {{advice}}.\n\n8. THAT {{justice}}.\n\n9. THAT {{purpose}}.\n\n10. THAT {{truth}}.', "Verify the respondent's status, the proceedings, prospects and the amount of security; distinguish personal knowledge from legal advice."),
 ('Jurat', 'DEPOSED at {{jurat place}} on the {{jurat date}} by the said {{deponent}}.\n\n____________________________\nDEPONENT\n\nBEFORE ME:\n____________________________\nCOMMISSIONER FOR OATHS\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Complete only upon an actual oath before an authorised officer.'),
 ('Summary of evidence', 'SUMMARY OF EVIDENCE\n\n{{summary of evidence}}\n\nLIST OF WITNESSES\n1. {{first witness}}.\n2. Any other witness with leave of Court.\n\nLIST OF DOCUMENTS\n1. As annexed to the affidavit.\n2. Any other document with leave of Court.\n\nLIST OF AUTHORITIES\n1. {{principal statute}}.\n2. Any other authority with leave of Court.\n\nDATED at {{place and date}}.\n\n____________________________\nCOUNSEL FOR THE APPLICANT', 'State the evidence and authorities relied upon; disclose only what is lawful and necessary.')]

CAPTION = '''THE REPUBLIC OF UGANDA
IN THE HIGH COURT OF UGANDA AT [COURT STATION]
(CIVIL DIVISION)
MISCELLANEOUS APPLICATION NO. [NUMBER] OF 2022
(ARISING FROM MISCELLANEOUS CAUSE NO. [NUMBER] OF 2022)

XXXX ..................................... APPLICANT
VERSUS
YYYY LIMITED ............................. RESPONDENT

'''
EXAMPLE = [
 ('Summons caption', CAPTION + 'CHAMBER SUMMONS\n(Under Order 26 rule [number to be verified] of the Civil Procedure Rules, S.I. 71-1, sections 33 and 39 of the Judicature Act and all other enabling laws of Uganda)'),
 ('Orders sought', '''LET ALL PARTIES CONCERNED attend the Trial Judge in Chambers at the High Court at [court station] on the [day] of [month], 2022 at [time] o'clock in the fore/afternoon or soon thereafter as counsel for the Applicant can be heard for orders that:

1. The Respondent gives cash security in the sum of UGX 300,000,000 for matters arising from:
(a) Miscellaneous Cause No. [number] of 2022;
(b) Miscellaneous Application No. [number] of 2022;
(c) Constitutional Court Petition No. [number] of 2022;
(d) the High Court application to refer to the Constitutional Court, Miscellaneous Application No. [number] of 2022; and
(e) this application.
2. Costs of this application be provided for.'''),
 ('Grounds', '''The grounds upon which this application is based are set out in the affidavit of XXXX, which is Attached Hereto and relied upon at the hearing, but briefly are:

1. The Respondent is a foreign party with no known personal residential or business address and no known assets within the Republic of Uganda.
2. The Respondent's miscellaneous cause and accompanying interlocutory application are frivolous and not likely to succeed.
3. The Applicant will be greatly prejudiced and inconvenienced in pursuing any costs or damages awarded arising from the miscellaneous cause, the interlocutory application and the counter-applications filed against the Respondent in the Constitutional Court and the High Court of Uganda.
4. The Respondent should be ordered to deposit the cash security sum of UGX 300,000,000 likely to arise from defending all applications arising from the miscellaneous cause, whether in the High Court or the Constitutional Court.
5. The Respondent's court applications do not have reasonably good prospects of success.
6. It is just, fair and equitable that the order sought be granted.'''),
 ('Issue and service', '''THESE SUMMONS HAVE BEEN TAKEN OUT BY MMMM Advocates and Solicitors, [address withheld].

GIVEN under my hand and the seal of the Court this [day] of [month], 2022.

____________________________
DEPUTY REGISTRAR

TO BE SERVED UPON:
[Respondent's advocates], [address withheld].

DRAWN AND FILED BY:
MMMM Advocates and Solicitors, [address withheld]'''),
 ('Affidavit caption', CAPTION + 'AFFIDAVIT IN SUPPORT'),
 ('Affidavit', '''I, XXXX of c/o MMMM Advocates and Solicitors, [address withheld], do hereby take oath and depose as follows:

1. THAT I am a male adult of sound mind, the Applicant and also the Executive Director of AAAA, with authority, and I depose this affidavit in that capacity.

2. THAT the Respondent is a foreign party with no known personal address and no known assets within the Republic of Uganda.

3. THAT the Respondent's financial status within the Republic of Uganda is unknown.

4. THAT the Respondent's Miscellaneous Cause No. [number] of 2022 and accompanying interlocutory Miscellaneous Application No. [number] of 2022 are frivolous and not likely to succeed for violation of the Constitution of Uganda. Copies of the pleadings in those proceedings are Attached Hereto and Marked Annexure A.

5. THAT the Applicant will be greatly prejudiced and inconvenienced in pursuing any costs or damages awarded arising from the miscellaneous cause, the interlocutory application and the counter-applications filed against the Respondent in the Constitutional Court and High Court of Uganda, namely:
(a) Miscellaneous Cause No. [number] of 2022;
(b) Miscellaneous Application No. [number] of 2022;
(c) Constitutional Court Petition No. [number] of 2022;
(d) the High Court application to refer to the Constitutional Court, Miscellaneous Application No. [number] of 2022; and
(e) this application.

6. THAT the Respondent should be ordered to deposit the cash security sum of UGX 300,000,000 likely to arise from defending all applications arising from the miscellaneous cause, whether in the High Court or the Constitutional Court.

7. THAT I am advised by my advocate, which advice I believe to be true and correct, that the Respondent's court applications do not have any reasonable or good prospects of success.

8. THAT it is just, fair and equitable that the order sought be granted.

9. THAT I depose this affidavit in support of an application for security for costs.

10. THAT what I have stated herein is true and correct to the best of my knowledge, conscience and belief, save for the information whose source is disclosed.'''),
 ('Jurat', '''DEPOSED at [place] on the [day] of [month], 2022 by the said XXXX.

____________________________
DEPONENT

BEFORE ME:
____________________________
COMMISSIONER FOR OATHS

DRAWN AND FILED BY:
MMMM Advocates and Solicitors, [address withheld]'''),
 ('Summary of evidence', '''THE REPUBLIC OF UGANDA
IN THE HIGH COURT OF UGANDA AT [COURT STATION]
(CIVIL DIVISION)
MISCELLANEOUS APPLICATION NO. [NUMBER] OF 2022
(ARISING FROM MISCELLANEOUS CAUSE NO. [NUMBER] OF 2022)

XXXX ..................................... APPLICANT
VERSUS
YYYY LIMITED ............................. RESPONDENT

SUMMARY OF EVIDENCE

The Respondent's case offends the Constitution of the Republic of Uganda and does not have any reasonable prospect of success.

LIST OF WITNESSES
1. The Deponent.
2. Any other witness deemed relevant with leave of Court.

LIST OF DOCUMENTS
1. As annexed to the affidavit.
2. Any other document deemed relevant with leave of Court.

LIST OF AUTHORITIES
1. The Civil Procedure Act.
2. Any other authority with leave of Court.

DATED at [place] this [day] of [month], 2022.

____________________________
COUNSEL FOR THE APPLICANT''')]
