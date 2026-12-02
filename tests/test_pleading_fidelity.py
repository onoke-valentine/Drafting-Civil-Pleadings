import unittest
from civil_pleadings.batch_plaints import DATA
from civil_pleadings.vehicle_dispute import DEFENCE_EXAMPLE

class PleadingFidelityTests(unittest.TestCase):
    def test_detailed_pleading_structure(self):
        sale = '\n'.join(text for _, text in DATA['vehicle-sale-fraud-plaint']['example'])
        construction = '\n'.join(text for _, text in DATA['construction-guarantee-plaint']['example'])
        defence = '\n'.join(text for _, text in DEFENCE_EXAMPLE)
        for phrase in ('PARTICULARS OF FRAUD', 'Annexure F', 'UGX 110,500,000', 'WHEREFORE'):
            self.assertIn(phrase, sale)
        for phrase in ('PARTICULARS OF BREACH', 'PARTICULARS OF FRAUD', 'PARTICULARS OF ALLEGED ILLEGALITY', 'Annexure H', 'USD 34,457.94'):
            self.assertIn(phrase, construction)
        for phrase in ('WRITTEN STATEMENT OF DEFENCE', '11.', '12.', '13.', 'LODGED IN THE REGISTRY', 'Annexure B'):
            self.assertIn(phrase, defence)
