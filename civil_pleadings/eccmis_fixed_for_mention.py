"""ECCMIS civil corpus: Notice that the matter is fixed for mention.

Observed approximately 4 civil filings of this type in the 2026-12-04 ECCMIS pleadings OCR checkpoint (part 02 of 3).
Anonymised AAAA/BBBB exemplar; no private party, advocate, firm or judge names or facts are reproduced.
notice archetype; part of the ECCMIS civil corpus batch merged for 2026.
"""

SECTIONS = [
 ('Caption', 'THE REPUBLIC OF UGANDA\nIN {{court}} AT {{station}}\nCIVIL SUIT NO. {{suit number}} OF {{year}}\n\n{{applicant}} .................................. APPLICANT\nVERSUS\n{{respondent}} .................................. RESPONDENT\n\nNOTICE THAT THE MATTER IS FIXED FOR MENTION', 'Insert the court, the station, the docket number and the parties and their roles exactly as they appear on the court record; leave the application number unresolved if none has been allocated; the heading in block capitals names the instrument; never backdate or guess a file number.'),
 ('Notice of mention', 'TAKE NOTICE that the above-referenced matter is fixed for MENTION before this Honourable Court on [day] [month] 20XX at [time] at {{station}}, for the purpose of [giving directions / confirming compliance / updating the court on [the outstanding step]].\n\nThe parties or their advocates are required to attend on the date so fixed. Any party who fails to attend may be proceeded against in absence, or the matter may be struck out for want of prosecution, as this Honourable Court considers just.', 'State the mention date/time/place and its specific purpose; state the attendance requirement and the consequence of non-attendance; serve on all parties; diarize; do not treat mention as the hearing date.'),
 ('Execution and filing', 'DATED at {{station}} this {{day}} day of {{month}}, 20{{year}}.\n\n____________________________\n{{signature}}\n{{capacity}}\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Insert the actual date, place, signer and capacity; a placeholder is not a signature; do not execute, file or serve any instrument on behalf of another person without due authority; serve with proof of service as applicable.')]

EXAMPLE = [
 ('Caption', 'THE REPUBLIC OF UGANDA\nIN THE HIGH COURT OF UGANDA AT KAMPALA AT KAMPALA\nCIVIL SUIT NO. XXX OF 20XX OF 20XX\n\nAAAA .................................. APPLICANT\nVERSUS\nBBBB .................................. RESPONDENT\n\nNOTICE THAT THE MATTER IS FIXED FOR MENTION'),
 ('Notice of mention', 'TAKE NOTICE that the above-referenced matter is fixed for MENTION before this Honourable Court on [day] [month] 20XX at [time] at KAMPALA, for the purpose of [giving directions / confirming compliance / updating the court on [the outstanding step]].\n\nThe parties or their advocates are required to attend on the date so fixed. Any party who fails to attend may be proceeded against in absence, or the matter may be struck out for want of prosecution, as this Honourable Court considers just.'),
 ('Execution and filing', 'DATED at KAMPALA this [day] day of [month], 2020XX.\n\n____________________________\n[unsigned illustration]\n[capacity of signer]\n\nDRAWN AND FILED BY:\n[FIRM] Advocates, [address withheld]')]
