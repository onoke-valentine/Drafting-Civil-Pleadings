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

    def test_multiple_parties_and_source_details(self):
        transfer = '\n'.join(text for _, text in DATA['mistaken-transfer-plaint']['example'])
        title = '\n'.join(text for _, text in DATA['title-processing-plaint']['example'])
        hire = '\n'.join(text for _, text in DATA['truck-hire-guarantee-plaint']['example'])
        from civil_pleadings.vehicle_dispute import REPLY_EXAMPLE
        reply = '\n'.join(text for _, text in REPLY_EXAMPLE)
        for phrase in ('3. NNNN', 'UGX 30,187,940', '25%', 'Annexure A'):
            self.assertIn(phrase, transfer)
        for phrase in ('UGX 9,340,000', 'UGX 9,740,000', 'Annexure D', 'UGX 20,000,000'):
            self.assertIn(phrase, title)
        for phrase in ('PARTICULARS OF SPECIAL DAMAGES', 'UGX 1,300,000', 'Annexure C', '24%'):
            self.assertIn(phrase, hire)
        for phrase in ('7.', '14.', 'Juba, South Sudan', 'paragraph 6(i)'):
            self.assertIn(phrase, reply)

    def test_summary_and_duress_pleadings_retain_particulars(self):
        cheque = '\n'.join(text for _, text in DATA['dishonoured-cheque-summary-plaint']['example'])
        vehicle = '\n'.join(text for _, text in DATA['coerced-vehicle-transfer-plaint']['example'])
        for phrase in ('PLAINT BY SUMMARY SUIT', '[loan amount]', 'UGX 6,400,000', 'Annexure A', 'Annexure B'):
            self.assertIn(phrase, cheque)
        for phrase in ('PARTICULARS OF FRAUD', 'PARTICULARS OF DURESS', 'USD 8,000', 'UGX 25,000,000', 'Annexure D'):
            self.assertIn(phrase, vehicle)

    def test_loan_and_rates_remain_detailed(self):
        from civil_pleadings.loan_dispute import EXAMPLE as loan
        from civil_pleadings.property_rates import EXAMPLE as rates
        l = '\n'.join(text for _, text in loan)
        r = '\n'.join(text for _, text in rates)
        for phrase in ('PARTICULARS OF BREACH', 'UGX 8,457,141.33', 'Annexure D', 'Defendant owes the Plaintiff'):
            self.assertIn(phrase, l)
        for phrase in ('[assessment amount to be verified]', 'UGX 76,933,500', 'UGX 58,064,294', 'Annexure AA', '60%'):
            self.assertIn(phrase, r)

    def test_vehicle_sale_evidence_companion_and_publication(self):
        from civil_pleadings.templates import get_template
        from civil_pleadings.vehicle_sale_evidence import EXAMPLE
        from pathlib import Path
        import subprocess
        import sys
        self.assertEqual(get_template('vehicle-sale-fraud-plaint')['related_documents'], ['vehicle-sale-fraud-evidence'])
        self.assertEqual(get_template('vehicle-sale-fraud-evidence')['related_documents'], ['vehicle-sale-fraud-plaint'])
        body = '\n'.join(section for _, section in EXAMPLE)
        for phrase in ('SUMMARY OF EVIDENCE', 'sale agreement', 'LIST OF DOCUMENTS', 'search reports', 'LIST OF WITNESSES', 'LIST OF AUTHORITIES'):
            self.assertIn(phrase, body)
        subprocess.run([sys.executable, 'scripts/build_site.py'], check=True)
        for slug, other in [('vehicle-sale-fraud-plaint', 'vehicle-sale-fraud-evidence'), ('vehicle-sale-fraud-evidence', 'vehicle-sale-fraud-plaint')]:
            page = Path('_site/guides', slug + '.html').read_text()
            self.assertIn(other + '.html', page)
            self.assertIn('../templates/' + other + '.json', page)
            self.assertIn('../pdf/' + other + '.pdf', page)
            self.assertIn('SUMMARY OF EVIDENCE', page)
            self.assertIn('UGX 110,500,000', page)
            self.assertIn('Annexure F', page)
