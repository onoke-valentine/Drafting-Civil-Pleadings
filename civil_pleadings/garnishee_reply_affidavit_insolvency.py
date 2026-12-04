"""Respondent's affidavit in reply to an ex parte garnishee application, pleading insolvency."""

CAPTION_TEMPLATE = '''THE REPUBLIC OF UGANDA
IN THE {{court}} AT {{station}}
MISCELLANEOUS APPLICATION NO. {{application number}} OF {{year}}
(ARISING FROM {{suit reference}})

{{applicant}} .................................. APPLICANT/DECREE HOLDER
VERSUS
{{respondent}} .................................. RESPONDENT/JUDGMENT DEBTOR
AND
{{garnishee}} .................................. GARNISHEE

'''
SECTIONS = [
 ('Caption', CAPTION_TEMPLATE + 'THE RESPONDENT’S AFFIDAVIT IN REPLY', 'Verify the application number, the suit reference, the judgment debtor’s and garnishee’s exact status and the applicant’s ex parte chamber summons before replying.'),
 ('Deponent and capacity', 'I, {{deponent}} of {{deponent address}}, do solemnly swear and state that:\n\n1. I am {{deponent capacity}}, duly conversant with the facts of this matter and swear this affidavit in that capacity.\n\n2. With the help of the respondent’s lawyers, I have read and understood the contents of the ex parte chamber summons and supporting affidavit sworn by {{applicant deponent}} and respond as follows.', 'Identify the person with direct knowledge and authority; the source of legal advice and the parts of the applicant’s affidavit being answered must be clear.'),
 ('Judgment acknowledged, taxation disputed', '3. The contents of paragraphs {{noted paragraphs}} of the affidavit in support are noted.\n\n4. In reply to paragraphs {{disputed paragraphs}}, we acknowledge that judgment was issued on {{judgment date}} for the decretal amount of UGX {{decretal amount}}/=, but we dispute the taxation of the applicant’s bill of costs because {{reason taxation disputed}}.', 'Quote the exact paragraph numbers from the supporting affidavit; state the judgment and decretal amount accurately; do not contradict admitted records without evidence.'),
 ('Compromise and insolvency bar', '5. As much as we dispute the figure, the respondent is willing to have compromise discussions and agree on how much to pay and how to pay it.\n\n6. However, the respondent’s hands are tied by the operation of {{insolvency petition reference}}, {{insolvency petitioner}} v {{insolvent company}}, {{insolvency filing date}}. A copy of the petition is attached and marked “A”.\n\n7. I am informed by the respondent’s lawyer, which advice I verily believe to be true, that the insolvency proceedings bar or restrain the execution and legal proceedings sought in the instant application.\n\n8. It would therefore be illegal and unjust to grant this application, and the respondent prays that it be dismissed with costs.', 'Attach the actual petition and mark it “A”; identify whose information tells you the proceedings are barred; verify the current insolvency moratorium and any court directions before relying on the bar.'),
 ('Truth and assistance to court', '9. Whatever is stated herein is true and correct to the best of my knowledge and belief, save for matters identified as information whose source is disclosed above.\n\nSWORN / AFFIRMED by the deponent at {{jurat place}} this {{jurat day}} day of {{jurat month}}, {{jurat year}} before:\n\n____________________________\nCOMMISSIONER FOR OATHS\n\nDRAWN AND FILED BY:\n{{filing details}}', 'The deponent must read the affidavit; the jurat is completed only before an authorised commissioner; no oath is executed by this template.')]
CAPTION = '''THE REPUBLIC OF UGANDA
IN THE CHIEF MAGISTRATE’S COURT OF [STATION]\nHOLDEN AT [PLACE]
MISCELLANEOUS APPLICATION NO. [NUMBER] OF 20[YEAR]
(ARISING FROM CIVIL SUIT NO. [NUMBER] OF 20[YEAR])

AAAA .................................. APPLICANT/DECREE HOLDER
VERSUS
BBBB LIMITED .................................. RESPONDENT/JUDGMENT DEBTOR
AND
CCCC .................................. GARNISHEE

'''
EXAMPLE = [
 ('Caption', CAPTION + 'THE RESPONDENT’S AFFIDAVIT IN REPLY'),
 ('Deponent and capacity', 'I, [DEPONENT] of [address withheld], do solemnly swear and state that:\n\n1. I am [capacity], duly conversant with the facts of this matter and swear this affidavit in that capacity.\n\n2. With the help of the respondent’s lawyers, I have read and understood the contents of the ex parte chamber summons and supporting affidavit sworn by [applicant deponent] and respond as follows.'),
 ('Judgment acknowledged, taxation disputed', '3. The contents of paragraphs [noted paragraphs] of the affidavit in support are noted.\n\n4. In reply to paragraphs [disputed paragraphs], we acknowledge that judgment was issued on [date] for the decretal amount of UGX [amount]/=, but we dispute the taxation of the applicant’s bill of costs because [reason taxation disputed].'),
 ('Compromise and insolvency bar', '5. As much as we dispute the figure, the respondent is willing to have compromise discussions and agree on how much to pay and how to pay it.\n\n6. However, the respondent’s hands are tied by the operation of Company Cause No. [number] of [year], [PETITIONER LIMITED] v [RESPONDENT LIMITED], filed on [date]. A copy of the petition is attached and marked “A”.\n\n7. I am informed by the respondent’s lawyer, which advice I verily believe to be true, that the insolvency proceedings bar or restrain the execution and legal proceedings sought in the instant application.\n\n8. It would therefore be illegal and unjust to grant this application, and the respondent prays that it be dismissed with costs.'),
 ('Truth and assistance to court', '9. Whatever is stated herein is true and correct to the best of my knowledge and belief, save for matters identified as information whose source is disclosed above.\n\nSWORN / AFFIRMED by the deponent at [PLACE] this [day] day of [month], 20[year] before:\n\n____________________________\nCOMMISSIONER FOR OATHS\n\nDRAWN AND FILED BY:\n[FIRM] Advocates, [address withheld]')]
