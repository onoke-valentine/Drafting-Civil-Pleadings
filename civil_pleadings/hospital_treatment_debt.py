"""Plaint for recovery of an employee's hospital treatment charges."""

SECTIONS = [
    ('Caption', 'THE REPUBLIC OF UGANDA\nIN {{court}}\nCIVIL SUIT NO. {{case number}}\n\n{{plaintiff}} .................... PLAINTIFF\nVERSUS\n{{defendant}} .................... DEFENDANT\n\nPLAINT', 'Identify the court, parties and proceeding.'),
    ('Parties and claim', '1. The Plaintiff is {{plaintiff details}}. The address for service is {{service address}}.\n\n2. The Defendant is {{defendant details}}. {{service on defendant}}.\n\n3. The Plaintiff claims {{claim}}.', 'State the parties, service particulars and relief sought.'),
    ('Facts', '4. The facts constituting the cause of action are:\n\n(a) {{admission and treatment}}.\n\n(b) {{authorization}}. {{authorization annexure}}.\n\n(c) {{payment dispute}}. {{correspondence annexure}}.\n\n(d) {{transfer discussion}}. {{transfer annexure}}.\n\n(e) {{outstanding bill}}. {{account annexure}}.\n\n(f) {{demands and default}}.', 'Set out the basis on which the defendant is said to be liable, treatment, charges, correspondence and payment history.'),
    ('Loss and jurisdiction', '5. {{loss}}.\n\n6. {{notice}}.\n\n7. {{jurisdiction}}.', 'Plead loss, notice and jurisdiction with evidential support.'),
    ('Prayer', 'WHEREFORE the Plaintiff prays for:\n\n(a) {{principal relief}}.\n(b) {{interest}}.\n(c) {{damages}}.\n(d) {{costs and other relief}}.\n\nDATED at {{place and date}}.\n\n____________________________\nCOUNSEL FOR THE PLAINTIFF\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Check the bill, credits, appropriate damages, interest, jurisdiction and current procedure before filing.')]

EXAMPLE = [
    ('Caption', '''THE REPUBLIC OF UGANDA
IN THE HIGH COURT OF UGANDA AT [COURT STATION]
(CIVIL DIVISION)
CIVIL SUIT NO. [NUMBER] OF 2022

XXXX HOSPITAL LIMITED .................... PLAINTIFF
VERSUS
YYYY LIMITED ............................ DEFENDANT

PLAINT'''),
    ('Parties and claim', '''1. The Plaintiff is a limited liability company incorporated under the laws of Uganda. Its address for service is c/o MMMM Advocates, [address withheld].

2. The Defendant is a limited liability company registered under the laws of Uganda. The Plaintiff's advocates undertake to effect service of court process on the Defendant.

3. The Plaintiff's claim against the Defendant is for recovery of UGX 82,604,494 being the outstanding medical bill for its employee, together with damages, interest and costs of the suit.'''),
    ('Facts', '''4. The facts constituting the cause of action are as follows:

(a) The Defendant's employee was admitted to the Plaintiff's hospital on 10 August 2021. The Plaintiff's medical staff treated the employee during admission until discharge.

(b) On 9 August 2021 the Defendant's office manager and human resource officer authorised the Plaintiff to treat the employee. A copy of the email is Attached Hereto and Marked Annexure A.

(c) Following disagreements in the Defendant's internal management, the Defendant began claiming that it was not responsible for paying its employee's medical bills. Copies of the email correspondence are Attached Hereto and Marked Annexure B.

(d) As the medical bills continued to increase, the Defendant was advised to refer the employee to another hospital for cheaper treatment. The Defendant agreed but took no action. A copy of the email is Attached Hereto and Marked Annexure C.

(e) At discharge the outstanding medical bill was UGX 82,604,494. A copy of the statement is Attached Hereto and Marked Annexure D.

(f) Despite several demands and reminders, the Defendant has failed or neglected to pay the outstanding bill.'''),
    ('Loss and jurisdiction', '''5. As a result of the Defendant's default, the Plaintiff has suffered substantial loss of income and damage and holds the Defendant liable.

6. Notice of intention to sue was communicated to the Defendant but was ignored.

7. The cause of action arose within the jurisdiction of this Honourable Court.'''),
    ('Prayer', '''WHEREFORE the Plaintiff prays for judgment against the Defendant for:

(a) An order directing the Defendant to pay UGX 82,604,494 being the outstanding medical bill for its employee.
(b) Interest on that sum from the date of judgment until payment in full.
(c) General damages.
(d) Costs of the suit.
(e) Any further or alternative relief this Honourable Court deems fit.

DATED at [place] this [day] of [month], 2022.

____________________________
COUNSEL FOR THE PLAINTIFF

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]''')]
