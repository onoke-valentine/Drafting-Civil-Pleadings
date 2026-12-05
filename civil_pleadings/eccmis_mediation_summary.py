"""ECCMIS civil corpus: Mediation case summary.

Observed approximately 12 civil filings of this type in the 2026-12-04 ECCMIS pleadings OCR checkpoint (part 02 of 3).
Anonymised AAAA/BBBB exemplar; no private party, advocate, firm or judge names or facts are reproduced.
list doc archetype; part of the ECCMIS civil corpus batch merged for 2026.
"""

SECTIONS = [
 ('Caption', 'THE REPUBLIC OF UGANDA\nIN {{court}} AT {{station}}\nMISCELLANEOUS APPLICATION NO. {{application number}} OF {{year}}\n(ARISING FROM CIVIL SUIT NO. {{suit number}} OF {{year}})\n\n{{applicant}} .................................. APPLICANT\nVERSUS\n{{respondent}} .................................. RESPONDENT\n\nMEDIATION CASE SUMMARY', 'Insert the court, the station, the docket number and the parties and their roles exactly as they appear on the court record; leave the application number unresolved if none has been allocated; the heading in block capitals names the instrument; never backdate or guess a file number.'),
 ('Schedule of documents', '1. All pleadings, applications, affidavits, rulings and orders forming the record of the above matter.\n\n2. All documents referred to in the pleadings or in any affidavit on the record, whether annexed or exhibited.\n\n3. All authorities relied upon, together with copies provided to the court and to the opposite party.', 'Identify each document by description and date; index and paginate if it forms part of a record or bundle; the originals shall be availed for inspection or proof as the court directs; never file a document not genuinely required.'),
 ('Drawn and filed by', 'DRAWN AND FILED BY:\n{{filing details}}', 'Identify the actual drafter and filing party; attach the supporting documents identified in the schedule.')]

EXAMPLE = [
 ('Caption', 'THE REPUBLIC OF UGANDA\nIN THE HIGH COURT OF UGANDA AT KAMPALA AT KAMPALA\nMISCELLANEOUS APPLICATION NO. XXX OF 20XX OF 20XX\n(ARISING FROM CIVIL SUIT NO. XXX OF 20XX OF 20XX)\n\nAAAA .................................. APPLICANT\nVERSUS\nBBBB .................................. RESPONDENT\n\nMEDIATION CASE SUMMARY'),
 ('Schedule of documents', '1. All pleadings, applications, affidavits, rulings and orders forming the record of the above matter.\n\n2. All documents referred to in the pleadings or in any affidavit on the record, whether annexed or exhibited.\n\n3. All authorities relied upon, together with copies provided to the court and to the opposite party.'),
 ('Drawn and filed by', 'DRAWN AND FILED BY:\n[FIRM] Advocates, [address withheld]')]
