"""ECCMIS civil corpus: Interlocutory judgment.

Document type observed in the 2026-12-04 ECCMIS pleadings OCR checkpoint (part 02 of 3); no dedicated bucket tally published.
Anonymised AAAA/BBBB exemplar; no private party, advocate, firm or judge names or facts are reproduced.
court issued archetype; part of the ECCMIS civil corpus batch merged for 2026.
"""

SECTIONS = [
 ('Caption', 'THE REPUBLIC OF UGANDA\nIN {{court}} AT {{station}}\nCIVIL SUIT NO. {{suit number}} OF {{year}}\n\n{{plaintiff}} .................................. PLAINTIFF\nVERSUS\n{{defendant}} .................................. DEFENDANTS\n\nINTERLOCUTORY JUDGMENT', 'Insert the court, the station, the docket number and the parties and their roles exactly as they appear on the court record; leave the application number unresolved if none has been allocated; the heading in block capitals names the instrument; never backdate or guess a file number.'),
 ('Instrument and directions', '1. WHEREAS the defendant is in default / upon formal proof where the pleadings admit or do not dispute the matter (delete as inapplicable), THIS COURT HEREBY ENTERS judgment on the issue or step specified in the pleadings, subject to the assessment of damages or the further steps directed by this Honourable Court.\n\n2. The further proceedings shall be as directed by this Honourable Court on the application of the parties.', 'This is a court-issued/court-entered instrument; it may only be signed, sealed and issued by the authorised officer of this court; the drawing party must verify the underlying judgment, decree, order or application on which it rests, and the registry practice for lodging it.'),
 ('Given under hand and seal', 'GIVEN UNDER my hand and the seal of this Court this {{day}} day of {{month}}, 20{{year}}.\n\n____________________________\nREGISTRAR / MAGISTRATE / JUDGE', 'The instrument may only be signed, sealed and issued by the authorised officer of this Court; the advocate or party draws it and lodges it for approval; never sign, seal, or pre-date it; service is effected with proof of service by the sheriff, bailiff or otherwise as directed.'),
 ('Drawn and filed by', 'DRAWN AND FILED BY:\n{{filing details}}', 'Identify the advocate or party lodging the instrument and attach the underlying judgment, decree or application on which it rests.')]

EXAMPLE = [
 ('Caption', 'THE REPUBLIC OF UGANDA\nIN THE HIGH COURT OF UGANDA AT KAMPALA AT KAMPALA\nCIVIL SUIT NO. XXX OF 20XX OF 20XX\n\nAAAA .................................. PLAINTIFF\nVERSUS\nBBBB .................................. DEFENDANTS\n\nINTERLOCUTORY JUDGMENT'),
 ('Instrument and directions', '1. WHEREAS the defendant is in default / upon formal proof where the pleadings admit or do not dispute the matter (delete as inapplicable), THIS COURT HEREBY ENTERS judgment on the issue or step specified in the pleadings, subject to the assessment of damages or the further steps directed by this Honourable Court.\n\n2. The further proceedings shall be as directed by this Honourable Court on the application of the parties.'),
 ('Given under hand and seal', 'GIVEN UNDER my hand and the seal of this Court this [day] day of [month], 2020XX.\n\n____________________________\nREGISTRAR / MAGISTRATE / JUDGE'),
 ('Drawn and filed by', 'DRAWN AND FILED BY:\n[FIRM] Advocates, [address withheld]')]
