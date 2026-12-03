import unittest

from civil_pleadings.fidelity_batch import CHEQUE, HIRE, TITLE, VEHICLE
from civil_pleadings.loan_dispute import EXAMPLE as LOAN
from civil_pleadings.vehicle_dispute import DEFENCE_EXAMPLE


def text(example):
    return '\n'.join(section for _, section in example)


class WorkedPleadingVoiceTest(unittest.TestCase):
    def test_examples_use_direct_pleading_voice(self):
        for example in (CHEQUE, HIRE, TITLE, VEHICLE, LOAN, DEFENCE_EXAMPLE):
            with self.subTest(caption=example[0][1]):
                body = text(example).lower()
                self.assertNotIn('plaintiff alleges', body)
                self.assertNotIn('defendant alleges', body)
                self.assertNotIn('ocr wording', body)

    def test_uncertain_cheque_details_are_not_reconciled_by_guessing(self):
        body = text(CHEQUE)
        self.assertIn('[loan amount]', body)
        self.assertIn('cheque dated [date]', body)
        self.assertIn('Recovery of UGX 6,400,000', body)

    def test_detailed_facts_and_annexure_wording_retained(self):
        self.assertIn('UGX 3,080,000', text(HIRE))
        self.assertIn('attached hereto and marked Annexure C', text(HIRE))
        self.assertIn('UGX 345,923,402', text(LOAN))
        self.assertIn('UGX 70,000,000', text(DEFENCE_EXAMPLE))
