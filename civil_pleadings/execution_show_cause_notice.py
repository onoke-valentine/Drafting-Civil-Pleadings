"""Notice to show cause why execution should not issue (Order 22 rule 19)."""

CAPTION_TEMPLATE = '''THE REPUBLIC OF UGANDA
IN THE {{court}} AT {{station}}
CIVIL SUIT NO. {{suit number}} OF {{year}}

{{plaintiff}} .................................. PLAINTIFF
VERSUS
{{defendants}} .................................. DEFENDANTS

'''
SECTIONS = [
 ('Caption', CAPTION_TEMPLATE + 'NOTICE TO SHOW CAUSE WHY EXECUTION SHOULD NOT ISSUE\n(ORDER XXII RULE 19)', 'Verify the court, station, suit number and parties; confirm the decree has been assigned or transferred and that the transferee intends to execute it.'),
 ('Show cause', 'WHEREAS {{transferee}} has applied to this Court for execution of a Decree in CIVIL SUIT NO. {{suit number}} OF {{year}} on the allegation that the decree has been transferred to {{him or her}} by assignment, this is to give you notice that you appear before this Court on the {{return day}} day of {{month}}, {{year}} to show cause why execution should not be granted.', 'Name the transferee/assignee precisely; identify the assignment relied on (assignment deed and date); fix a return day that allows service and attendance; the notice is court-issued, not advocate-issued.'),
 ('Given under hand and seal', 'GIVEN UNDER my hand and the seal of this Court this {{issue date}}.\n\n____________________________\nMAGISTRATE GRADE I', 'The notice is signed and sealed by the court; the advocate draws and files it; serve it on the judgment debtor with proof of service.'),
 ('Drawn and filed by', 'DRAWN & FILED BY:\n{{filing details}}', 'Give the drawing firm and address; attach the assignment instrument and the decree.')]

CAPTION = '''THE REPUBLIC OF UGANDA
IN THE CHIEF MAGISTRATE'S COURT OF [STATION] AT [PLACE]
CIVIL SUIT NO. [NUMBER] OF [YEAR]

AAAA .................................. PLAINTIFF
VERSUS
BBBB & CCCC .......................... DEFENDANTS

'''
EXAMPLE = [
 ('Caption', CAPTION + 'NOTICE TO SHOW CAUSE WHY EXECUTION SHOULD NOT ISSUE\n(ORDER XXII RULE 19)'),
 ('Show cause', 'WHEREAS AAAA has applied to this Court for execution of a Decree in CIVIL SUIT NO. [NUMBER] OF [YEAR] on the allegation that the decree has been transferred to her by assignment, this is to give you notice that you appear before this Court on the [RETURN DAY] day of [MONTH], [YEAR] to show cause why execution should not be granted.'),
 ('Given under hand and seal', '''GIVEN UNDER my hand and the seal of this Court this [ISSUE DATE].

____________________________
MAGISTRATE GRADE I'''),
 ('Drawn and filed by', '''DRAWN & FILED BY:
[FIRM] Advocates, [address withheld]''')]
