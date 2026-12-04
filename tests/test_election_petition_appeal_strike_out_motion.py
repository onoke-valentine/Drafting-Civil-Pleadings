import unittest

from civil_pleadings.election_petition_appeal_strike_out_motion import CAPTION, EXAMPLE, SECTIONS


class ElectionPetitionAppealStrikeOutMotionTests(unittest.TestCase):
    def test_template_sections_cover_motion_affidavit_and_summary(self):
        headings = [heading for heading, _, _ in SECTIONS]
        for required in ('Motion caption', 'Orders sought', 'Grounds', 'Date and issue', 'Summary of evidence', 'Affidavit caption', 'Affidavit', 'Annexures', 'Jurat'):
            self.assertIn(required, headings)

    def test_example_contains_required_language(self):
        joined = '\n'.join(text for _, text in EXAMPLE)
        for phrase in ('NOTICE OF MOTION', 'Election Petition', 'Rule 76(3)', 'Rules 29 and 31', 'essential steps', 'SUMMARY OF EVIDENCE', 'AFFIDAVIT IN SUPPORT'):
            self.assertIn(phrase, joined)
        self.assertLess(joined.index('NOTICE OF MOTION'), joined.index('AFFIDAVIT IN SUPPORT'))

    def test_example_anonymises_source_filing(self):
        joined = '\n'.join(text for _, text in EXAMPLE)
        for name in ('IGEME', 'NABETA', 'MWIRU', 'SERUNKUMA', 'CRANE', 'ARCADIA', 'NSUBUGA', 'KBW', 'BYAMUKAMA', 'PLD4675', '65 of 2021', '001 of 2021'):
            self.assertNotIn(name, joined.upper())

    def test_caption_has_no_real_case_numbers(self):
        self.assertIn('[NUMBER]', CAPTION)
        self.assertNotIn('10 of 2022', CAPTION)


if __name__ == '__main__':
    unittest.main()
