"""Trial bundle document list identifying paginated exhibits for the hearing."""

CAPTION_TEMPLATE = '''THE REPUBLIC OF UGANDA
IN THE {{court}} AT {{station}}
(LAND REGISTRY)
CIVIL SUIT NO. {{suit number}} OF {{year}}

{{plaintiff}} .................................. PLAINTIFF
VERSUS
{{defendant}} .................................. DEFENDANT

'''
SECTIONS = [
 ('Caption', CAPTION_TEMPLATE + '{{party side}} TRIAL BUNDLE', 'Verify the land registry designation, the suit number, the parties and the side filing the bundle.'),
 ('Index of documents', '| ITEM NO. | PAGE NUMBER | ITEM / DESCRIPTION | MARKED EXHIBIT |\n|---|---|---|---|\n{{bundle rows}}\n\nThe bundle contains only documents intended to be referred to at the hearing. Each page is numbered; each exhibit is marked; annexures are identified by letter or number consistently with the pleadings and witness statements.', 'Do not list documents you do not intend to use; do not mark an exhibit before opposing counsel and the court agree its admissibility; keep the index in the same order as the pages.'),
 ('Preparation note and filing', 'A party’s trial bundle is a convenience and reference tool; it is not evidence by itself, does not prove admissibility and does not replace cross-examination or the court’s directions on proof.\n\nDated at {{place}} this {{day}} day of {{month}}, {{year}}.\n\n____________________________\n{{filing party or counsel}}\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Confirm the court’s trial bundle or document-list requirements, including number of copies, pagination, exhibit marks and service, before lodging.')]
CAPTION = '''THE REPUBLIC OF UGANDA
IN THE CHIEF MAGISTRATE’S COURT OF [STATION]
AT [PLACE]
(LAND REGISTRY)
CIVIL SUIT NO. [NUMBER] OF 20[YEAR]

AAAA .................................. PLAINTIFF
VERSUS
BBBB .................................. DEFENDANT

'''
EXAMPLE = [
 ('Caption', CAPTION + 'DEFENDANT’S TRIAL BUNDLE'),
 ('Index of documents', '| ITEM NO. | PAGE NUMBER | ITEM / DESCRIPTION | MARKED EXHIBIT |\n|---|---|---|---|\n| 1 | 1-5 | Particulars of beneficiaries | D1 |\n| 2 | 6-14 | Agreement between suppliers and beneficiaries | D2 |\n| 3 | 15-16 | Complaint letter by LC I chairperson to [recipient] | D3 |\n| 4 | 17 | Delivery note dated [date] | D4 |\n| 5 | 18 | Part payment receipt dated [date] | D5 |\n| 6 | 19 | Demand cum notice of intention to sue dated [date] | D6 |\n\nThe bundle contains only documents intended to be referred to at the hearing. Each page is numbered; each exhibit is marked; annexures are identified consistently with the pleadings and witness statements.'),
 ('Preparation note and filing', 'A party’s trial bundle is a convenience and reference tool; it is not evidence by itself, does not prove admissibility and does not replace cross-examination or the court’s directions on proof.\n\nDated at [PLACE] this [day] day of [month], 20[year].\n\n____________________________\n[COUNSEL / PARTY]\n\nDRAWN AND FILED BY:\n[FIRM] Advocates, [address withheld]')]
