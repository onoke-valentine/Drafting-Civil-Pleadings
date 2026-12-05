"""ECCMIS civil corpus: Court directions.

Observed approximately 1 civil filings of this type in the 2026-12-04 ECCMIS pleadings OCR checkpoint (part 02 of 3).
Anonymised AAAA/BBBB exemplar; no private party, advocate, firm or judge names or facts are reproduced.
notice archetype; part of the ECCMIS civil corpus batch merged for 2026.
"""

SECTIONS = [
 ('Caption', 'THE REPUBLIC OF UGANDA\nIN {{court}} AT {{station}}\nCIVIL SUIT NO. {{suit number}} OF {{year}}\n\n{{applicant}} .................................. APPLICANT\nVERSUS\n{{respondent}} .................................. RESPONDENT\n\nCOURT DIRECTIONS', 'Insert the court, the station, the docket number and the parties and their roles exactly as they appear on the court record; leave the application number unresolved if none has been allocated; the heading in block capitals names the instrument; never backdate or guess a file number.'),
 ('Directions of the court', 'DIRECTIONS OF THIS HONOURABLE COURT\nCIVIL SUIT NO. {{suit number}} OF {{year}}\nDIRECTIONS GIVEN ON [date] AT [place]\n\nBEFORE: [Registrar/Judge]\nPARTIES PRESENT: [names/advocates]\n\n1. [Directions as recorded, numbered, e.g. WSD to be filed and served by [date]; reply by [date]; mediation by [date]; hearing fixed for [date].]\n2. [Further directions]\n3. [Costs of today: ...]\n\n(These directions are recorded on the record; compliance is mandatory; non-compliance may attract sanctions including strike-out or costs.)', 'Directions are recorded by the court; the party/advocate confirms accuracy before adoption; obtain a copy from the registry; diarize every deadline fixed; apply promptly for any variation with reasons.'),
 ('Execution and filing', 'DATED at {{station}} this {{day}} day of {{month}}, 20{{year}}.\n\n____________________________\n{{signature}}\n{{capacity}}\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Insert the actual date, place, signer and capacity; a placeholder is not a signature; do not execute, file or serve any instrument on behalf of another person without due authority; serve with proof of service as applicable.')]

EXAMPLE = [
 ('Caption', 'THE REPUBLIC OF UGANDA\nIN THE HIGH COURT OF UGANDA AT KAMPALA AT KAMPALA\nCIVIL SUIT NO. XXX OF 20XX OF 20XX\n\nAAAA .................................. APPLICANT\nVERSUS\nBBBB .................................. RESPONDENT\n\nCOURT DIRECTIONS'),
 ('Directions of the court', 'DIRECTIONS OF THIS HONOURABLE COURT\nCIVIL SUIT NO. XXX OF 20XX OF 20XX\nDIRECTIONS GIVEN ON [date] AT [place]\n\nBEFORE: [Registrar/Judge]\nPARTIES PRESENT: [names/advocates]\n\n1. [Directions as recorded, numbered, e.g. WSD to be filed and served by [date]; reply by [date]; mediation by [date]; hearing fixed for [date].]\n2. [Further directions]\n3. [Costs of today: ...]\n\n(These directions are recorded on the record; compliance is mandatory; non-compliance may attract sanctions including strike-out or costs.)'),
 ('Execution and filing', 'DATED at KAMPALA this [day] day of [month], 2020XX.\n\n____________________________\n[unsigned illustration]\n[capacity of signer]\n\nDRAWN AND FILED BY:\n[FIRM] Advocates, [address withheld]')]
