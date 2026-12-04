import unittest

from civil_pleadings.attachment_before_judgment_summons import CAPTION, EXAMPLE, SECTIONS


class AttachmentBeforeJudgmentSummonsTests(unittest.TestCase):
    def test_template_sections_cover_summons_summary_and_affidavit(self):
        headings = [heading for heading, _, _ in SECTIONS]
        for required in ('Summons caption', 'Orders sought', 'Support and return', 'Summary of evidence', 'Affidavit caption', 'Affidavit', 'Jurat', 'Annexures'):
            self.assertIn(required, headings)

    def test_example_contains_required_language(self):
        joined = '\n'.join(text for _, text in EXAMPLE)
        for phrase in ('CHAMBER SUMMONS (EX PARTE)', 'before judgment', 'SUMMARY OF EVIDENCE', 'AFFIDAVIT IN SUPPORT', 'Attachment'):
            self.assertIn(phrase, joined)
        self.assertLess(joined.index('CHAMBER SUMMONS (EX PARTE)'), joined.index('AFFIDAVIT IN SUPPORT'))

    def test_example_anonymises_source_filing(self):
        joined = '\n'.join(text for _, text in EXAMPLE)
        for name in ('MUBIRU', 'ANYIJUKIRE', 'BASIIME', 'KIRYOWA', 'PREMIO', 'UBS 153', 'ROBERT MUBIRU'):
            self.assertNotIn(name, joined.upper())

    def test_caption_has_no_real_case_numbers(self):
        self.assertIn('[NUMBER]', CAPTION)
        self.assertNotIn('0690', CAPTION)


if __name__ == '__main__':
    unittest.main()
