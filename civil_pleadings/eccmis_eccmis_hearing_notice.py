"""ECCMIS civil corpus: Hearing notice.

Observed approximately 7 civil filings of this type in the 2026-12-04 ECCMIS pleadings OCR checkpoint (part 02 of 3).
Anonymised AAAA/BBBB exemplar; no private party, advocate, firm or judge names or facts are reproduced.
notice archetype; part of the ECCMIS civil corpus batch merged for 2026.
"""

SECTIONS = [
 ('Caption', 'THE REPUBLIC OF UGANDA\nIN {{court}} AT {{station}}\nCIVIL SUIT NO. {{suit number}} OF {{year}}\n\n{{applicant}} .................................. APPLICANT\nVERSUS\n{{respondent}} .................................. RESPONDENT\n\nHEARING NOTICE', 'Insert the court, the station, the docket number and the parties and their roles exactly as they appear on the court record; leave the application number unresolved if none has been allocated; the heading in block capitals names the instrument; never backdate or guess a file number.'),
 ('Hearing notice', 'HEARING NOTICE\nCIVIL SUIT / APPEAL NO. {{suit number}} OF {{year}}\n\nTO: [party/advocate]\n\nTAKE NOTICE that the above matter is fixed for hearing before the [court] on [day] [month] 20XX at [time] at {{station}}.\n\nYou are required to attend and be ready to proceed. In default of attendance, the matter may proceed and orders may be made in your absence, or the matter may be dismissed/struck out, as the court may direct.\n\nThis notice is issued under the court’s practice and the applicable rules; it shall be served in the prescribed manner.', 'State the hearing date/time/place exactly as fixed; identify the matter and the party; state the consequence of non-attendance; serve in the prescribed manner; file proof of service.'),
 ('Execution and filing', 'DATED at {{station}} this {{day}} day of {{month}}, 20{{year}}.\n\n____________________________\n{{signature}}\n{{capacity}}\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Insert the actual date, place, signer and capacity; a placeholder is not a signature; do not execute, file or serve any instrument on behalf of another person without due authority; serve with proof of service as applicable.')]

EXAMPLE = [
 ('Caption', 'THE REPUBLIC OF UGANDA\nIN THE HIGH COURT OF UGANDA AT KAMPALA AT KAMPALA\nCIVIL SUIT NO. XXX OF 20XX OF 20XX\n\nAAAA .................................. APPLICANT\nVERSUS\nBBBB .................................. RESPONDENT\n\nHEARING NOTICE'),
 ('Hearing notice', 'HEARING NOTICE\nCIVIL SUIT / APPEAL NO. XXX OF 20XX OF 20XX\n\nTO: [party/advocate]\n\nTAKE NOTICE that the above matter is fixed for hearing before the [court] on [day] [month] 20XX at [time] at KAMPALA.\n\nYou are required to attend and be ready to proceed. In default of attendance, the matter may proceed and orders may be made in your absence, or the matter may be dismissed/struck out, as the court may direct.\n\nThis notice is issued under the court’s practice and the applicable rules; it shall be served in the prescribed manner.'),
 ('Execution and filing', 'DATED at KAMPALA this [day] day of [month], 2020XX.\n\n____________________________\n[unsigned illustration]\n[capacity of signer]\n\nDRAWN AND FILED BY:\n[FIRM] Advocates, [address withheld]')]
