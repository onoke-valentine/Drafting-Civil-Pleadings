import unittest

from civil_pleadings.fidelity_batch import CHEQUE, HIRE, TITLE, VEHICLE
from civil_pleadings.loan_dispute import EXAMPLE as LOAN
from civil_pleadings.vehicle_dispute import DEFENCE_EXAMPLE
from civil_pleadings.detailed_examples import VEHICLE_SALE, CONSTRUCTION
from civil_pleadings.estate_account import EXAMPLE as ESTATE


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

    def test_sale_construction_and_estate_keep_details_in_pleading_voice(self):
        for example in (VEHICLE_SALE, CONSTRUCTION, ESTATE):
            body = text(example).lower()
            for phrase in ('plaintiff alleges', 'plaintiffs allege', 'allegedly', 'identifiers are masked', 'identifying details', 'account number is withheld'):
                self.assertNotIn(phrase, body)
        sale = text(VEHICLE_SALE)
        self.assertEqual(sale.count('[business loss amount]'), 2)
        for phrase in ('UGX 110,500,000', 'UGX 120,000,000', 'Annexures C and D', 'Annexure F'):
            self.assertIn(phrase, sale)
        construction = text(CONSTRUCTION)
        for phrase in ('USD 88,637.90', 'USD 34,457.94', 'Annexure H', '[Declaration concerning breach of the construction contract.]'):
            self.assertIn(phrase, construction)
        self.assertNotIn('declaration that the Plaintiff is in breach', construction)
        for phrase in ('December 2021', '29 March 2022', 'attached hereto and marked Annexure D'):
            self.assertIn(phrase, text(ESTATE))

    def test_land_park_and_rates_published_examples(self):
        from civil_pleadings.land_sale import EXAMPLE as land
        from civil_pleadings.park_eviction import EXAMPLE as park
        from civil_pleadings.property_rates import EXAMPLE as rates
        for example in (land, park, rates):
            body = text(example).lower()
            for phrase in ('plaintiff alleges', 'plaintiff says', 'identifiers are withheld'):
                self.assertNotIn(phrase, body)
        self.assertIn('attached hereto and marked Annexures A and B', text(land))
        self.assertIn('UGX 200,000,000', text(park))
        self.assertIn('[assessment amount to be verified]', text(rates))
        self.assertNotIn('UGX 13,188,188,600 as 12%', text(rates))

    def test_wrongful_arrest_example_preserves_chronology_and_annexures(self):
        from civil_pleadings.wrongful_arrest import EXAMPLE as arrest
        body = text(arrest)
        for phrase in ('14 December 2010', '19 April 2017', 'UGX 32,188,000', 'UGX 7,572,000', 'UGX 2,000,000', '7 April 2021', '8 April 2021', 'attached hereto and marked Annexure J'):
            self.assertIn(phrase, body)
        self.assertEqual(body.count('[amount to be verified]'), 2)
        for phrase in ('Plaintiff says', 'Plaintiff alleges', 'but alleges', 'account identifier is withheld'):
            self.assertNotIn(phrase, body)
