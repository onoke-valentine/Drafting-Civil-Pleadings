"""Application for default judgment in a summary suit."""

SECTIONS = [
    ('Caption', 'THE REPUBLIC OF UGANDA\nIN {{court}}\nCIVIL SUIT NO. {{case number}}\n\n{{plaintiff}} ................ PLAINTIFF\nVERSUS\n{{defendants}} ................ DEFENDANT(S)\n\nAPPLICATION FOR DEFAULT JUDGMENT', 'Use the filed suit caption and identify each defendant against whom judgment is sought.'),
    ('Service', 'Your Worship,\n\nThe Plaintiff applies for default judgment against {{target defendants}}. The summons in the summary suit was served as follows: {{service details}}. {{service affidavit reference}}.', 'Verify the method and date of service on each defendant against the court record and the process server’s affidavit; attach authentic documents as required.'),
    ('Default', 'The time for {{required step}} expired on {{deadline}}. {{default and record search}}.', 'Verify the applicable rules and any court orders, calculate the deadline for each defendant, and check the record for applications, appearances and extensions before making the statement.'),
    ('Prayer and signature', 'The Plaintiff prays for judgment against {{target defendants}} for:\n\n(a) {{principal sum or other permitted relief}}.\n(b) {{costs}}.\n(c) {{other relief, if properly claimed}}.\n\nDATED at {{place and date}}.\n\n____________________________\n{{signature capacity}}\n\n{{filing details}}', 'Check the amount and relief against the plaint and the applicable rules. The court, not the applicant, decides whether to enter judgment.')]

EXAMPLE = [
    ('Caption', '''THE REPUBLIC OF UGANDA
IN THE CHIEF MAGISTRATE'S COURT AT [COURT STATION]
CIVIL SUIT NO. [NUMBER] OF [YEAR]

XXXX CO-OPERATIVE SOCIETY ................ PLAINTIFF
VERSUS
1. YYYY
2. ZZZZ
3. NNNN ................................ DEFENDANTS

APPLICATION FOR DEFAULT JUDGMENT'''),
    ('Application', '''Your Worship,

The Plaintiff applies for default judgment against the Defendants. The Defendants were duly served with the summons in the summary suit, as set out in the affidavit of the process server attached hereto.

Since service, the Defendants have not applied for leave to appear and defend within ten days, and the period for doing so has expired.

The Plaintiff accordingly prays that judgment be entered against the Defendants for:

(a) UGX 9,348,900.
(b) Costs of the suit.

DATED at [place] this [day] of [month], [year].

____________________________
PLAINTIFF / AUTHORISED REPRESENTATIVE

[Address for service]''')]
