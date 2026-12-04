"""Respondent's affidavit in reply: opposition to an application, with preliminary points of law and paragraph-by-paragraph calibrated responses."""

CAPTION_TEMPLATE = '''THE REPUBLIC OF UGANDA
IN {{court}}
CIVIL APPLICATION NO. {{application number}}
(ARISING FROM {{originating proceedings}})

{{applicant}} .................................. APPLICANT
VERSUS
{{respondents}} .................................. RESPONDENTS

'''
SECTIONS = [
 ('Caption', CAPTION_TEMPLATE + 'RESPONDENT\u2019S AFFIDAVIT IN REPLY', 'Verify the court, the application number, the originating proceedings and how the deponent is described.'),
 ('Introduction', '''I, {{deponent}}, of c/o {{deponent's advocates}}, {{address}}, do solemnly make oath and state as follows:

1. That I am a {{capacity}}, the {{respondent capacity}} from whom this application is directed, well versed with the facts pertaining to this matter, and I depone to this affidavit in that capacity.

2. That I have, with the help of my lawyers, {{deponent's advocates}}, read and understood the application and the affidavit in support sworn by {{supporting deponent}}, the {{supporting capacity}}, and I wish to respond thereto as hereunder.''', 'Identify the deponent and their status in the application; confirm the affidavit in support has actually been read in full.'),
 ('Preliminary points of law', '''3. That I am firmly advised by my lawyers, whose advice I verily believe to be true, that {{preliminary point of law}}, on the grounds that {{preliminary grounds}}.

4. That I am further firmly advised by my lawyers, whose advice I verily believe to be true, that {{orders sought cannot be granted}}.

5. That in the alternative but without prejudice to the foregoing, I reply to the application on the merits as follows.''', 'Only plead points of law that can be orally argued at the hearing; do not use them to dodge engaging the allegations on their merits.'),
 ('Paragraph-by-paragraph reply', '''6. That in specific reply to paragraphs {{paragraphs not within knowledge}} of the affidavit in support of the application, the averments therein are not within my knowledge. The Applicant shall be put to strict proof thereof.

7. That in reply to paragraphs {{paragraphs admitted in part}} of the affidavit in support of the application, the contents therein are true only to the extent that {{limited admissions}}.

8. That in reply to paragraphs {{paragraphs noted}} of the affidavit in support of the application, the contents therein are duly noted.''', 'Mirror the paragraph numbers of the affidavit in support exactly; make limited and express admissions where the facts genuinely support them; deny the remainder on a disclosed basis; put the applicant to strict proof where the facts are uniquely within the applicant\'s knowledge.'),
 ('Decision upheld and interest asserted', '''9. That in reply to paragraphs {{paragraphs on the challenged decision}} of the affidavit in support of the application, I have been advised by my lawyers that {{decision challenged}} was properly made, and that the application should not lie to interfere with it.

10. That all I know is that {{interest purchased or acquired}}.

11. That {{extent of opposition to relief}}.''', 'State exactly what decision is defended and why; attach or identify the acquisition or grant on which the deponent\'s interest rests; do not misstate the effect of the decision.'),
 ('Opposition and truth', '''12. That I contend that the Applicant is accordingly not entitled to any of the reliefs sought in the application.

13. That I swear this affidavit in opposition to and in reply to Application No. {{application number}}, which is {{characterisation of the application}}.

14. That whatever I have deposed hereinabove is true and correct to the best of my knowledge and belief, save for the paragraphs whose source is herein disclosed, which is based on advice and belief.

AFFIRMED at {{jurat place}} this {{jurat date}} by the said {{deponent}}.

____________________________
DEPONENT

BEFORE ME:
____________________________
COMMISSIONER FOR OATHS

DRAWN AND FILED BY:
{{filing details}}''', 'Characterise the application only on a supported factual basis; complete the jurat before an authorised officer; attach the orders and documents relied upon.')]

CAPTION = '''THE REPUBLIC OF UGANDA
IN THE COURT OF APPEAL OF UGANDA AT KAMPALA
CIVIL APPLICATION NO. [NUMBER] OF 2026
(ARISING FROM CIVIL APPEAL NO. [NUMBER] OF 2026)
(ARISING FROM MISCELLANEOUS APPLICATION NO. [NUMBER] OF 2025)

AAAA .................................. APPLICANT
VERSUS
1. BBBB
2. CCCC .................................. RESPONDENTS

'''
EXAMPLE = [
 ('Caption', CAPTION + 'RESPONDENT\u2019S AFFIDAVIT IN REPLY'),
 ('Introduction', '''I, BBBB, of c/o MMMM Advocates, [address withheld], do solemnly make oath and state as follows:

1. That I am a male adult Ugandan of sound mind, the 1st Respondent from whom this application is directed, well versed with the facts pertaining to this matter, and I depone to this affidavit in that capacity.

2. That I have, with the help of my lawyers, MMMM Advocates, read and understood the application and the affidavit in support sworn by DDDD, donee of the powers of attorney for the Applicant, and I wish to respond thereto as hereunder.'''),
 ('Preliminary points of law', '''3. That I am firmly advised by my lawyers, whose advice I verily believe to be true, that at the hearing preliminary points of law will be raised with the application to be struck out with costs, on the grounds that the application and its supporting affidavit are, in themselves, an attempt to reopen what is no longer contestable and are an abuse of the process of this Honourable Court.

4. That I am further firmly advised by my lawyers, whose advice I verily believe to be true, that the orders sought in the application are beyond what this Honourable Court can competently grant in this application.

5. That in the alternative but without prejudice to the foregoing, I reply to the application on the merits as follows.'''),
 ('Paragraph-by-paragraph reply', '''6. That in specific reply to paragraphs 2, 3, 4, 5, 6, 7 and 8 of the affidavit in support of the application, the averments therein are not within my knowledge. The Applicant shall be put to strict proof thereof.

7. That in reply to paragraphs 10 and 11 of the affidavit in support of the application, the contents therein are true only to the extent that the Applicant filed a civil suit and is a party who bought the property as a result of a court order in a separate suit, [NUMBER] of 2022.

8. That in reply to paragraphs 12, 13, 14 and 15 of the affidavit in support of the application, the contents therein are duly noted.'''),
 ('Decision upheld and interest asserted', '''9. That in reply to paragraph 16 of the affidavit in support of the application, I have been advised by my lawyers that the learned judge made the right decision when she vacated the decision of the Registrar vide Miscellaneous Application No. [NUMBER] of 2024.

10. That in reply to paragraphs 17 and 18 of the affidavit in support of the application, all I know is that I bought the land through a judicially sanctioned sale.

11. That in reply to paragraphs 19, 20, 22 and 23 of the affidavit in support of the application, I pray that this Honourable Court should not interfere with the decision of the learned judge so that the Applicant may not subvert my purchase of the land.'''),
 ('Opposition and truth', '''12. That I contend that the Applicant is accordingly not entitled to any of the reliefs sought in the application.

13. That I swear this affidavit in opposition to and in reply to Application No. [NUMBER] of 2026, which is an abuse of the process of this Honourable Court.

14. That whatever I have deposed hereinabove is true and correct to the best of my knowledge and belief, save for the paragraphs whose source is herein disclosed, which is based on my belief and on advice.

AFFIRMED at [place] this [day] of [month], 2026 by the said BBBB.

____________________________
DEPONENT

BEFORE ME:
____________________________
COMMISSIONER FOR OATHS

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]''')]
