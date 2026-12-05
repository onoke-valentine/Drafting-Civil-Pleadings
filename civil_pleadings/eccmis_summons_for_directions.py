"""ECCMIS civil corpus: Summons for directions.

Observed approximately 2 civil filings of this type in the 2026-12-04 ECCMIS pleadings OCR checkpoint (part 02 of 3).
Anonymised AAAA/BBBB exemplar; no private party, advocate, firm or judge names or facts are reproduced.
court issued archetype; part of the ECCMIS civil corpus batch merged for 2026.
"""

SECTIONS = [
 ('Caption', 'THE REPUBLIC OF UGANDA\nIN {{court}} AT {{station}}\nCIVIL SUIT NO. {{suit number}} OF {{year}}\n\n{{plaintiff}} .................................. PLAINTIFF\nVERSUS\n{{defendant}} .................................. DEFENDANTS\n\nSUMMONS FOR DIRECTIONS', 'Insert the court, the station, the docket number and the parties and their roles exactly as they appear on the court record; leave the application number unresolved if none has been allocated; the heading in block capitals names the instrument; never backdate or guess a file number.'),
 ('Instrument and directions', '1. YOU ARE HEREBY SUMMONED to attend before this Honourable Court on the date and at the time fixed by this summons, for directions in the above suit.\n\n2. At the hearing of this summons the parties are to be prepared to propose directions on the pleadings, the timeline for discovery and the exchange of witness statements and documents, the number of witnesses, the medical/expert evidence (if any), mediation and the setting down of the matter for hearing.', 'This is a court-issued/court-entered instrument; it may only be signed, sealed and issued by the authorised officer of this court; the drawing party must verify the underlying judgment, decree, order or application on which it rests, and the registry practice for lodging it.'),
 ('Given under hand and seal', 'GIVEN UNDER my hand and the seal of this Court this {{day}} day of {{month}}, 20{{year}}.\n\n____________________________\nREGISTRAR / MAGISTRATE / JUDGE', 'The instrument may only be signed, sealed and issued by the authorised officer of this Court; the advocate or party draws it and lodges it for approval; never sign, seal, or pre-date it; service is effected with proof of service by the sheriff, bailiff or otherwise as directed.'),
 ('Drawn and filed by', 'DRAWN AND FILED BY:\n{{filing details}}', 'Identify the advocate or party lodging the instrument and attach the underlying judgment, decree or application on which it rests.')]

EXAMPLE = [
 ('Caption', 'THE REPUBLIC OF UGANDA\nIN THE HIGH COURT OF UGANDA AT KAMPALA AT KAMPALA\nCIVIL SUIT NO. XXX OF 20XX OF 20XX\n\nAAAA .................................. PLAINTIFF\nVERSUS\nBBBB .................................. DEFENDANTS\n\nSUMMONS FOR DIRECTIONS'),
 ('Instrument and directions', '1. YOU ARE HEREBY SUMMONED to attend before this Honourable Court on the date and at the time fixed by this summons, for directions in the above suit.\n\n2. At the hearing of this summons the parties are to be prepared to propose directions on the pleadings, the timeline for discovery and the exchange of witness statements and documents, the number of witnesses, the medical/expert evidence (if any), mediation and the setting down of the matter for hearing.'),
 ('Given under hand and seal', 'GIVEN UNDER my hand and the seal of this Court this [day] day of [month], 2020XX.\n\n____________________________\nREGISTRAR / MAGISTRATE / JUDGE'),
 ('Drawn and filed by', 'DRAWN AND FILED BY:\n[FIRM] Advocates, [address withheld]')]
