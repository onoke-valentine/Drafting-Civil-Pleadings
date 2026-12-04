"""Notice of motion and affidavit in support for the taxation of a bill of costs."""

CAPTION_TEMPLATE = '''THE REPUBLIC OF UGANDA
IN {{court}}
IN THE MATTER OF THE ADVOCATES ACT, {{advocates act citation}}
AND
IN THE MATTER OF THE ADVOCATES (REMUNERATION AND TAXATION OF COSTS) REGULATIONS, {{taxation regulations citation}}, REGULATIONS {{regulation numbers}}
AND
IN THE MATTER OF A BILL OF COSTS OF {{amount}}
AND
MISCELLANEOUS APPLICATION NO. {{application number}} OF {{year}}
(Arising out of {{originating proceedings}})

{{applicant}} .................................. APPLICANT
VERSUS
{{respondents}} .................................. RESPONDENT

'''
SECTIONS = [
 ('Motion caption', CAPTION_TEMPLATE + 'MISCELLANEOUS APPLICATION FOR TAXATION', 'Verify the matter-title lines (Advocates Act, Taxation Regulations, the bill of costs amount) and the application number allocated by the registry; confirm the regulations and regulation numbers in force.'),
 ('Orders sought', 'TAKE NOTICE that this Honourable Court shall be moved on {{hearing date and time}} or soon thereafter as counsel for the Applicant can be heard on this Application for Orders that:\n\n1. The Applicant\'s Bill of Costs dated {{bill date}} amounting to UGX {{amount}} be taxed by this Honourable Court.\n\n2. That Court issues a Certificate of Taxation for the amount as taxed and allowed.\n\n3. Costs of this Application be provided for.', 'State the exact date and amount on the bill of costs; the two orders (taxation and certificate) are both required; add any interim order sought (for example stay of execution) only if genuinely needed.'),
 ('Grounds', 'TAKE FURTHER NOTICE that the grounds for this application are set out in the Affidavit in Support of {{deponent}} sworn hereto, but briefly are:\n\n1. That the Applicant instituted {{originating proceedings}}.\n\n2. That the Respondents failed to file {{default act}} and Default Judgment was entered in favour of the Applicant on {{judgment date}} with costs.\n\n3. That pursuant to the said Judgment and award of costs, the Applicant has drawn a Bill of Costs dated {{bill date}}.\n\n4. That it is just and equitable that the Bill of Costs be taxed.', 'The default and the judgment must be verified from the record and the certificate of order; the bill must be drawn to scale before issue; attach the judgment and the bill as annexures (A and B).'),
 ('Date and issue', 'DATED at {{place}} this {{day}} day of {{month}}, {{year}}.\n\n____________________________\nCOUNSEL FOR THE APPLICANT\n\nGIVEN under my hand and seal of this Honourable Court this ____ day of ____________ 20{{year}}.\n\n____________________________\n{{magistrate or registrar}}\n\nDRAWN & FILED BY:\n{{filing details}}', 'The motion is signed by counsel for the applicant and sealed by the magistrate or registrar; verify the application fee was paid and a receipt filed; serve the filed application and affidavit with proof of service.'),
 ('Affidavit caption', CAPTION_TEMPLATE + 'AFFIDAVIT IN SUPPORT', 'The affidavit caption must mirror the motion exactly.'),
 ('Affidavit', 'I, {{deponent}} of c/o {{advocates}} do hereby make oath and state as follows:\n\n1. That I am {{capacity}}, the Judgment Creditor / Applicant in this matter, and I swear this affidavit in that capacity.\n\n2. That I instituted {{originating proceedings}} against the Respondents.\n\n3. That the Respondents were duly served with summons but failed to file {{default act}} within the prescribed time.\n\n4. That consequently, this Honourable Court was pleased to enter Default Judgment in my favour on {{judgment date}} (a copy of the Judgment is attached herewith and marked Annexure "A").\n\n5. That following the said Judgment, my advocates have drawn a Bill of Costs dated {{bill date}} totalling UGX {{amount}} (a copy of the said Bill is attached herewith and marked Annexure "B").\n\n6. That it is necessary and in the interest of justice that the said Bill be taxed by this Honourable Court to enable me recover my costs.\n\n7. That what is stated herein is true and correct to the best of my knowledge, information and belief.', 'The deponent must be the client (or a person with personal knowledge), not counsel; verify the default judgment was regularly entered; annex the judgment and the bill exactly as they appear on the record; the grounds must not introduce new facts beyond the motion.'),
 ('Jurat', 'SWORN at {{place}} by the said {{deponent}} this {{day}} day of {{month}}, {{year}}.\n\n____________________________\nDEPONENT\n\nBEFORE ME:\n\n____________________________\nCOMMISSIONER FOR OATHS\n\nDRAWN & FILED BY:\n{{filing details}}', 'Complete only upon an actual oath before an authorised commissioner; do not generate an executed oath.')]

CAPTION = '''THE REPUBLIC OF UGANDA
IN THE {{court}}
IN THE MATTER OF THE ADVOCATES ACT, {{advocates act citation}}
AND
IN THE MATTER OF THE ADVOCATES (REMUNERATION AND TAXATION OF COSTS) REGULATIONS, {{taxation regulations citation}}, REGULATIONS {{regulation numbers}}
AND
IN THE MATTER OF A BILL OF COSTS OF {{amount}}
AND
MISCELLANEOUS APPLICATION NO. [NUMBER] OF 20[YEAR]
(Arising out of {{originating proceedings}})

{{applicant}} .................................. APPLICANT
VERSUS
{{respondents}} .................................. RESPONDENT

'''
EXAMPLE = [
 ('Motion caption', CAPTION + 'MISCELLANEOUS APPLICATION FOR TAXATION'),
 ('Orders sought', '''TAKE NOTICE that this Honourable Court shall be moved on [date] at 9:00 o'clock in the fore/afternoon or soon thereafter as counsel for the Applicant can be heard on this Application for Orders that:

1. The Applicant's Bill of Costs dated [day] October 20[year] amounting to UGX 10,000,000 be taxed by this Honourable Court.

2. That Court issues a Certificate of Taxation for the amount as taxed and allowed.

3. Costs of this Application be provided for.

TAKE FURTHER NOTICE that the grounds for this application are set out in the Affidavit in Support of [DEPONENT] sworn hereto, but briefly are:

1. That the Applicant instituted Civil Suit No. [NUMBER] of 20[year] by way of Summary Suit against the Respondents.

2. That the Respondents failed to file an Application for Leave to Appear and Defend and Default Judgment was entered in favour of the Applicant on [day] October 20[year] with costs.

3. That pursuant to the said Judgment and award of costs, the Applicant has drawn a Bill of Costs dated [day] October 20[year].

4. That it is just and equitable that the Bill of Costs be taxed.'''),
 ('Date and issue', '''DATED at [place] this [day] day of October, 20[year].

____________________________
COUNSEL FOR THE APPLICANT

GIVEN under my hand and seal of this Honourable Court this ____ day of October 20[year].

____________________________
MAGISTRATE

DRAWN & FILED BY:
[FIRM] ADVOCATES, [address withheld]'''),
 ('Affidavit caption', CAPTION + 'AFFIDAVIT IN SUPPORT'),
 ('Affidavit', '''I, [DEPONENT] of c/o [FIRM] ADVOCATES do hereby make oath and state as follows:

1. That I am the Judgment Creditor / Applicant in this matter, and I swear this affidavit in that capacity.

2. That I instituted Civil Suit No. [NUMBER] of 20[year] by way of Summary Suit against the Respondents.

3. That the Respondents were duly served with summons but failed to file an Application for Leave to Appear and Defend within the prescribed time.

4. That consequently, this Honourable Court was pleased to enter Default Judgment in my favour on [day] October 20[year] (a copy of the Judgment is attached herewith and marked Annexure "A").

5. That following the said Judgment, my advocates have drawn a Bill of Costs dated [day] October 20[year] totalling UGX 10,000,000 (a copy of the said Bill is attached herewith and marked Annexure "B").

6. That it is necessary and in the interest of justice that the said Bill be taxed by this Honourable Court to enable me recover my costs.

7. That what is stated herein is true and correct to the best of my knowledge, information and belief.'''),
 ('Jurat', '''SWORN at [place] by the said [DEPONENT] this [day] day of October, 20[year].

____________________________
DEPONENT

BEFORE ME:

____________________________
COMMISSIONER FOR OATHS

DRAWN & FILED BY:
[FIRM] ADVOCATES, [address withheld]''')]
