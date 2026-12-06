"""Worked format: Court directions (written-submissions timetable).

Anonymised AAAA/BBBB exemplar; no private party, advocate, firm or judge names or facts are reproduced.
Court-issued directions fixing the timetable for written submissions, rejoinder and judgment; signed and sealed by the Registrar only.
"""

SECTIONS = [
 ('Caption', 'THE REPUBLIC OF UGANDA\nIN {{court}} HOLDEN AT {{station}}\nCIVIL DIVISION\nMISCELLANEOUS APPLICATION NO. {{application number}} OF {{year}}\nIN THE MATTER OF THE JUDICATURE (JUDICIAL REVIEW) (PRACTICE AND PROCEDURE) RULES\nIN THE MATTER OF AN APPLICATION {{applicants}}\nVERSUS\n{{respondents}}\n\nCOURT DIRECTIONS', 'Insert the court, the station, the application number and the parties exactly as they appear on the court record; the directions are court-issued - the court completes the signature and seal; never backdate or guess a file number; what is withheld must not be reconstructed.'),
 ('The directions', 'LLLL:\n\n1. The Applicants shall file their written submissions by 06th October, 20XX.\n\n2. The Respondents shall file their written submissions by 26th October, 20XX.\n\n3. The Applicants shall file their rejoinder by 2nd November, 20XX.\n\n4. Judgment shall be delivered on Notice.', 'Directions of court frame the filing timetable; order each step and fix calendar dates; judgment on notice dispenses with listing for delivery; verify the current practice directions on written submissions and e-filing before copying any date.'),
 ('Signature and seal', 'GIVEN Under my hand and seal of this Honourable Court this {{day}} day of {{month}}, 20{{year}}.\n\n________________________\nREGISTRAR', 'The seal and signature of the court are completed by the Registrar only; parties and advocates never sign, seal, or date this instrument; the directions bind the parties from the date given; apply for enlargement under the relevant rules if a fixed date cannot be met.')]

EXAMPLE = [
 ('Caption', 'THE REPUBLIC OF UGANDA\nIN THE HIGH COURT OF UGANDA HOLDEN AT KAMPALA\nCIVIL DIVISION\nMISCELLANEOUS APPLICATION NO. XXX OF 20XX\nIN THE MATTER OF THE JUDICATURE (JUDICIAL REVIEW) (PRACTICE AND PROCEDURE) RULES\nIN THE MATTER OF AN APPLICATION AAAA\nVERSUS\n1. THE ATTORNEY GENERAL\n2. FFFF\n3. GGGG … RESPONDENTS\n\nCOURT DIRECTIONS'),
 ('The directions', 'LLLL:\n\n1. The Applicants shall file their written submissions by 06th October, 20XX.\n\n2. The Respondents shall file their written submissions by 26th October, 20XX.\n\n3. The Applicants shall file their rejoinder by 2nd November, 20XX.\n\n4. Judgment shall be delivered on Notice.'),
 ('Signature and seal', 'GIVEN Under my hand and seal of this Honourable Court this [day] day of [month], 20XX.\n\n________________________\nREGISTRAR')]
