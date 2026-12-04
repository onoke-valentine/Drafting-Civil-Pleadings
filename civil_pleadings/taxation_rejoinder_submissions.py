"""Applicant's rejoinder submissions at the taxation of a bill of costs."""

CAPTION_TEMPLATE = '''THE REPUBLIC OF UGANDA
IN {{court}}
{{taxation application number}}
{{originating proceedings}}

{{applicant}} .................................. APPLICANT
VERSUS
{{respondent}} .................................. RESPONDENT

'''
SECTIONS = [
 ('Caption', CAPTION_TEMPLATE + "APPLICANT'S REJOINDER", 'Verify the court, the taxation application number, the originating proceedings and the parties; confirm the time and directions for filing the rejoinder are met.'),
 ('Disbursements', 'Your {{title}}, in the pre-taxation meeting on {{pre-taxation date}}, I informed the respondent\'s advocates that the receipts for items {{receipt items}} were attached to the bill of costs which we uploaded on ECCMIS.\n\nItems {{filing fee items}} are filing fees which he could verify on ECCMIS.\n\nItem {{clerk transport item}} is the clerk\'s transport to serve the bill of costs, taxation hearing notice and pre-taxation letter. It is a reasonable amount and we pray that it be allowed.\n\nItem {{commissioning item}} is the fee for commissioning the affidavit of service. UGX {{commissioning fee}} is the standard fee charged by commissioners for oaths.\n\nWe pray that the disbursements be allowed.', 'Address every disbursement item the respondent opposed; point to the receipts attached to the bill and to ECCMIS for verification; do not repeat the whole bill.'),
 ('Instruction fees', 'The respondent\'s advocates contend that {{respondent novelty argument}} and that the amount of research carried out should be disregarded.\n\nHowever, this submission ignores the {{volume mismatch}}, which was {{volume comparison}}.\n\nThis demonstrates {{interest at stake}}.\n\nConcerning the decision in {{authority on instruction fees}}, the taxing officer\'s decision was overturned. The court held that {{headline holding}}.', 'Keep the rejoinder short: rebut the novelty argument with the volume comparison, then restate the principal instruction-fee authority and why it supports the claimed fee; engage the respondent\'s cited authorities honestly.'),
 ('Prayer', 'We reiterate our prayer that this {{title}} be pleased to award UGX {{instruction fee}} as instruction fees.\n\nDATED at {{place}} this {{day}} day of {{month}}, {{year}}.\n\n____________________________\nADVOCATE FOR THE APPLICANT\n\nDRAWN & FILED By:\n{{filing details}}', 'The prayer must repeat only the instruction fee figure actually claimed; sign and date; file within the date fixed; serve the respondent.')]

CAPTION = '''THE REPUBLIC OF UGANDA
IN {{court}}
{{taxation application number}}
{{originating proceedings}}

{{applicant}} .................................. APPLICANT
VERSUS
{{respondent}} .................................. RESPONDENT

'''
EXAMPLE = [
 ('Caption', CAPTION + "APPLICANT'S REJOINDER"),
 ('Disbursements', '''Your Worship, in the pre-taxation meeting, I informed the Respondent's advocates that the receipts for items 3 and 4 were attached to the bill of costs which we uploaded on ECCMIS.

Items 5, 6 and 9 respectively are filing fees which he could verify on ECCMIS.

Item 7 is the clerk's transport to serve the bill of costs, taxation hearing notice and pre-taxation letter. It is a reasonable amount and we pray that it be allowed.

Item 8 is the fee for commissioning the affidavit of service. UGX 5,000 is the standard fee charged by commissioners for oaths.

We pray that the disbursements be allowed.'''),
 ('Instruction fees', '''The Respondent's advocates contend that there was nothing novel in the appeal and that the amount of research carried out should be disregarded.

However, this submission ignores the volume of submissions and authorities which the Respondent itself filed in the appeal, which was about the same size as the record of appeal.

This demonstrates the interest of the parties and what was at stake.

Concerning the principal taxation reference, the court overturned the taxing officer's decision in which she ruled that the appeal involved a subject matter of UGX [sum]. The court held that the value of the subject matter was not the question for determination in the appeal; the question was what the appeal itself was about, not the value of the principal claim or of the judgment at stake.'''),
 ('Prayer', '''We reiterate our prayer that this Court be pleased to award UGX [instruction fee] as instruction fees.

DATED at [place] this [day] day of [month], 20[year].

____________________________
ADVOCATE FOR THE APPLICANT

DRAWN & FILED By:
[FIRM] ADVOCATES, [address withheld]''')]
