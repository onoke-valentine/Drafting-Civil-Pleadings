"""Ex parte garnishee chamber summons with supporting affidavit."""

CAPTION_TEMPLATE = '''THE REPUBLIC OF UGANDA
IN {{court}}
MISCELLANEOUS APPLICATION NO. {{application number}}
(Arising from {{underlying suit}})

{{applicant}} ............ APPLICANT / JUDGMENT CREDITOR
VERSUS
{{respondent}} ........... RESPONDENT / JUDGMENT DEBTOR
AND
{{garnishee}} ............ GARNISHEE

'''
SECTIONS = [
 ('Summons caption', CAPTION_TEMPLATE + 'CHAMBER SUMMONS (EX PARTE)\n(Under {{procedural basis}})', 'Verify the proper court, parties, case numbers, procedure and current legal basis.'),
 ('Hearing and orders', 'LET ALL THE PARTIES ATTEND {{judicial officer}} in chambers on {{hearing date and time}} or so thereafter as counsel may be heard on the Applicant’s behalf for orders that:\n\n1. {{garnishee nisi order sought}}.\n2. {{costs order sought}}.', 'Adapt the hearing and service wording to the actual procedure and court directions; identify the debt and proposed order precisely.'),
 ('Grounds', 'TAKE NOTICE that the grounds of the application are:\n\n(i) {{decree and amount}}.\n(ii) {{amount unsatisfied}}.\n(iii) {{garnishee and debt information}}.\n\nAND TAKE FURTHER NOTICE that the Applicant will rely on {{supporting affidavit and annexures}}.', 'Identify the judgment, outstanding amount and basis for believing a debt is owed by the garnishee; do not assume an order has issued.'),
 ('Issue and filing', 'THIS SUMMONS has been extracted by {{filing counsel}}.\n\nGIVEN under my hand and seal of this Court this {{date of issue}}.\n\n____________________________\n{{court officer}}\n\nDRAWN AND FILED BY:\n{{filing details}}', 'The court officer completes the issue block; verify filing, notice and service requirements.'),
 ('Affidavit caption', CAPTION_TEMPLATE + 'AFFIDAVIT IN SUPPORT OF APPLICATION', 'Match the application and parties to the summons.'),
 ('Affidavit', 'I, {{deponent}} of {{deponent address}}, do solemnly make oath and state as follows:\n\n1. THAT {{capacity and knowledge}}.\n\n2. THAT {{decree and amount}}. {{taxation certificate annexure}}.\n\n3. THAT {{amount unsatisfied and source of information}}.\n\n4. THAT {{garnishee and debt information}}.\n\n5. THAT {{purpose of application}}.\n\n6. THAT {{truth statement}}.', 'State personal knowledge and the source of information and belief, and identify genuine attachments and their marks.'),
 ('Jurat', 'SWORN / AFFIRMED by {{deponent}}\nat {{jurat place and date}}\n\n____________________________\nDEPONENT\n\nBEFORE ME:\n____________________________\nCOMMISSIONER FOR OATHS\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Complete only on actual oath or affirmation before an authorised officer.')]

CAPTION = '''THE REPUBLIC OF UGANDA
IN THE HIGH COURT OF UGANDA AT [COURT STATION]
(CIVIL DIVISION)
MISCELLANEOUS APPLICATION NO. [NUMBER] OF 2022
(Arising from Civil Suit No. [NUMBER] of 2016)

XXXX ...................... APPLICANT / JUDGMENT CREDITOR
VERSUS
YYYY LIMITED .............. RESPONDENT / JUDGMENT DEBTOR
AND
ZZZZ BANK ................. GARNISHEE BANK

'''
EXAMPLE = [
 ('Summons caption', CAPTION + 'CHAMBER SUMMONS (EX PARTE)\n(Under Order 23 rules 1(1) and 10 of the Civil Procedure Rules)'),
 ('Hearing and orders', '''LET ALL THE PARTIES ATTEND the learned Assistant Registrar in chambers on the [day] of [month], 2022 at [time] or so thereafter as counsel can be heard on the Applicant's behalf for orders that:

1. A garnishee order nisi issue against the Respondent's bank account [account number withheld] operated with ZZZZ Bank, the Garnishee Bank, for payment of UGX 10,393,400.
2. Costs of the application be provided for.'''),
 ('Grounds', '''TAKE NOTICE that the grounds of the application are, inter alia:

(i) On 21 August 2020 this Honourable Court entered a decree for costs against the Respondent in Civil Suit No. [number] of 2016 in the sum of UGX 10,393,400.

(ii) The costs decreed to the Applicant remain due and unsatisfied by the Respondent to date.

(iii) The Respondent maintains and operates bank account [account number withheld] with ZZZZ Bank, the Garnishee Bank, which ought to be ordered to pay the adjudged amount to satisfy the judgment debt due by the Respondent.

AND TAKE FURTHER NOTICE that at the hearing the Applicant will use the supporting affidavit and annexures accompanying this summons.'''),
 ('Issue and filing', '''THIS SUMMONS has been extracted by MMMM Advocates, [address withheld].

GIVEN under my hand and the seal of this Court this [day] of [month], 2022.

____________________________
ASSISTANT REGISTRAR'''),
 ('Affidavit caption', CAPTION + 'AFFIDAVIT IN SUPPORT OF APPLICATION'),
 ('Affidavit', '''I, XXXX, of [address withheld], do solemnly make oath and state as follows:

1. THAT I am an adult Ugandan of sound mind and the Applicant / judgment creditor in Civil Suit No. [number] of 2016, from which these execution proceedings arise, and I depone this affidavit in that capacity.

2. THAT on 21 August 2020 this Honourable Court entered a decree for costs against the Respondent in Civil Suit No. [number] of 2016 in the sum of UGX 10,393,400. A photocopy of the certificate of taxation of costs in that sum is attached hereto and marked Annexure A.

3. THAT the costs decreed to me remain due and unsatisfied by the Respondent to date, upon information I have received from my counsel, MMMM of MMMM Advocates, which I believe to be true.

4. THAT the Respondent maintains and operates bank account [account number withheld] with ZZZZ Bank, the Garnishee Bank, which ought to be ordered to pay the adjudged amount to satisfy the decreed costs due by the Respondent.

5. THAT I swear this affidavit in support of my application for an order of garnishee nisi against the Respondent / judgment debtor's bank account [account number withheld] operated with ZZZZ Bank for attachment and payment of the decreed costs within a period specified by this Honourable Court.

6. THAT what is stated in paragraphs 1, 2, 4 and 5 is true and correct to the best of my knowledge and belief, and the information in paragraph 3 I believe to be true from the source disclosed thereunder.'''),
 ('Jurat', '''SWORN by XXXX at [place]
this [day] of [month], 2022.

____________________________
DEPONENT

BEFORE ME:
____________________________
COMMISSIONER FOR OATHS

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]''')]
