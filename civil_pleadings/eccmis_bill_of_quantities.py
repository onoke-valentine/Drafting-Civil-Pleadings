"""ECCMIS civil corpus: Bill of quantities.

Observed approximately 2 civil filings of this type in the 2026-12-04 ECCMIS pleadings OCR checkpoint (part 02 of 3).
Anonymised AAAA/BBBB exemplar; no private party, advocate, firm or judge names or facts are reproduced.
list doc archetype; part of the ECCMIS civil corpus batch merged for 2026.
"""

SECTIONS = [
 ('Caption', 'THE REPUBLIC OF UGANDA\nIN {{court}} AT {{station}}\nCIVIL SUIT NO. {{suit number}} OF {{year}}\n\n{{applicant}} .................................. APPLICANT\nVERSUS\n{{respondent}} .................................. RESPONDENT\n\nBILL OF QUANTITIES', 'Insert the court, the station, the docket number and the parties and their roles exactly as they appear on the court record; leave the application number unresolved if none has been allocated; the heading in block capitals names the instrument; never backdate or guess a file number.'),
 ('Schedule of documents', '1. The bill of quantities for [project/contract], referenced to the contract/agreement and the measured work; item numbers as per the contract measurement rules.\n\n2. The priced bill (rates and amounts per item), the summary of trades, and the total tender sum: UGX [amount].\n\n3. The measurement records, site instructions and variations relied on (annexed).\n\n4. The certificate of measurement (if any) signed by [QS/engineer], and the retention/variation computations.', 'Identify each document by description and date; index and paginate if it forms part of a record or bundle; the originals shall be availed for inspection or proof as the court directs; never file a document not genuinely required.'),
 ('Execution and filing', 'DATED at {{station}} this {{day}} day of {{month}}, 20{{year}}.\n\n____________________________\n{{signature}}\n{{capacity}}\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Insert the actual date, place, signer and capacity; a placeholder is not a signature; do not execute, file or serve any instrument on behalf of another person without due authority; serve with proof of service as applicable.')]

EXAMPLE = [
 ('Caption', 'THE REPUBLIC OF UGANDA\nIN THE HIGH COURT OF UGANDA AT KAMPALA AT KAMPALA\nCIVIL SUIT NO. XXX OF 20XX OF 20XX\n\nAAAA .................................. APPLICANT\nVERSUS\nBBBB .................................. RESPONDENT\n\nBILL OF QUANTITIES'),
 ('Schedule of documents', '1. The bill of quantities for [project/contract], referenced to the contract/agreement and the measured work; item numbers as per the contract measurement rules.\n\n2. The priced bill (rates and amounts per item), the summary of trades, and the total tender sum: UGX [amount].\n\n3. The measurement records, site instructions and variations relied on (annexed).\n\n4. The certificate of measurement (if any) signed by [QS/engineer], and the retention/variation computations.'),
 ('Execution and filing', 'DATED at KAMPALA this [day] day of [month], 2020XX.\n\n____________________________\n[unsigned illustration]\n[capacity of signer]\n\nDRAWN AND FILED BY:\n[FIRM] Advocates, [address withheld]')]
