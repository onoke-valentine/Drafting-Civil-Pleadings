"""Petition for liquidation of a company unable to pay its debts (Insolvency Act)."""

CAPTION_TEMPLATE = '''THE REPUBLIC OF UGANDA
IN THE HIGH COURT OF UGANDA AT {{court station}}
{{division}}
COMPANIES CAUSE NO. {{cause number}} OF {{year}}

{{petitioner}} .................................. PETITIONER
VERSUS
{{respondent}} .................................. RESPONDENT

'''
SECTIONS = [
 ('Caption', CAPTION_TEMPLATE + 'PETITION FOR LIQUIDATION\n(Under section 92 of the Insolvency Act and the applicable Insolvency Regulations)', 'Verify the cause number allocated, the division, the petitioner’s and respondent’s registration details and the exact statutory basis before issuing.'),
 ('Petitioner and respondent', 'The humble petition of {{petitioner}} states as follows:\n\n1. The Petitioner is a limited liability company incorporated in Uganda whose address of service is c/o {{petitioner counsel}}.\n\n2. The Respondent, {{respondent}}, is a company carrying on business at {{respondent registered office}}, was incorporated on {{incorporation date}}, and is unable to pay its debts.', 'Annex the company search and constitution extract; state the registered office accurately; do not allege insolvency without debt proof and statutory demand proof.'),
 ('Debt and unpaid consent judgment', '3. The Respondent is indebted to the Petitioner in the sum of UGX {{debt balance}}/= as the outstanding balance of the decretal sum under {{underlying consent judgment or decree}} entered on {{judgment date}}, plus costs of UGX {{costs}}/=.\n\n4. Part-payment of UGX {{amount paid}}/= was made, leaving the balance above.\n\n5. The Petitioner applied for execution, garnishee orders and further relief as set out in {{execution references}}; the debt remains unpaid.', 'Trace every figure from the judgment, receipts, execution applications and taxation record; attach the payment history and any admission of indebtedness.'),
 ('Statutory demand and default', '6. On {{statutory demand date}} the Petitioner served a statutory demand requiring payment of UGX {{demand sum}}/= as the outstanding balance plus costs, but the Respondent has failed, neglected or refused to pay the debt or any part of it and has not complied with the demand.\n\n7. The Respondent has defaulted on payments to other suppliers and is facing a multiplicity of suits and demands.', 'Attach a copy of the statutory demand and proof of service; verify the demand’s currency, form and any application to set it aside before presenting the petition.'),
 ('Insolvency assertion and prayers', '8. The Respondent has not, within the last five years, been declared insolvent, has not made a settlement with its creditors and has not entered administration.\n\n9. The Respondent is insolvent and unable to pay its debts.\n\n10. The Petitioner humbly prays that:\n\n(a) the court orders for the liquidation of the Respondent and makes such further orders as may be necessary and just;\n\n(b) the costs of this Petition be granted to the Petitioner.\n\nDated at {{place}} this {{day}} day of {{month}}, {{year}}.\n\n____________________________\n{{petitioner representative}}\n(PETITIONER)\n\nDRAWN AND FILED BY:\n{{filing details}}', 'Do not present inability to pay as proven merely by non-payment; attach accounts, demands, decrees, returned cheques or other recognized insolvency evidence; verify the current section and rules before filing.')]
CAPTION = '''THE REPUBLIC OF UGANDA
IN THE HIGH COURT OF UGANDA AT [STATION]
CIVIL DIVISION
COMPANIES CAUSE NO. [NUMBER] OF 20[YEAR]

AAAA LIMITED .................................. PETITIONER
VERSUS
BBBB LIMITED .................................. RESPONDENT

'''
EXAMPLE = [
 ('Caption', CAPTION + 'PETITION FOR LIQUIDATION\n(Under section 92 of the Insolvency Act and the applicable Insolvency Regulations)'),
 ('Petitioner and respondent', 'The humble petition of AAAA LIMITED states as follows:\n\n1. The Petitioner is a limited liability company incorporated in Uganda whose address of service is c/o [FIRM] Advocates.\n\n2. The Respondent, BBBB LIMITED, is a company carrying on business at [registered office], was incorporated on [date], and is unable to pay its debts.'),
 ('Debt and unpaid consent judgment', '3. The Respondent is indebted to the Petitioner in the sum of UGX [debt balance]/= as the outstanding balance of the decretal sum under a consent judgment entered on [date], plus costs of UGX [costs]/=.\n\n4. Part-payment of UGX [amount paid]/= was made, leaving the balance above.\n\n5. The Petitioner applied for execution, garnishee orders and further relief as set out in [execution references]; the debt remains unpaid.'),
 ('Statutory demand and default', '6. On [date] the Petitioner served a statutory demand requiring payment of UGX [demand sum]/= as the outstanding balance plus costs, but the Respondent has failed, neglected or refused to pay the debt or any part of it and has not complied with the demand.\n\n7. The Respondent has defaulted on payments to other suppliers and is facing a multiplicity of suits and demands.'),
 ('Insolvency assertion and prayers', '8. The Respondent has not, within the last five years, been declared insolvent, has not made a settlement with its creditors and has not entered administration.\n\n9. The Respondent is insolvent and unable to pay its debts.\n\n10. The Petitioner humbly prays that:\n\n(a) the court orders for the liquidation of the Respondent and makes such further orders as may be necessary and just;\n\n(b) the costs of this Petition be granted to the Petitioner.\n\nDated at [PLACE] this [day] day of [month], 20[year].\n\n____________________________\n[signature not executed]\n(PETITIONER)\n\nDRAWN AND FILED BY:\n[FIRM] Advocates, [address withheld]')]
