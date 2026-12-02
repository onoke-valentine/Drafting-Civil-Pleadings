"""Anonymised illustration adapted from a private land-sale plaint."""
SECTIONS = [
 ('Caption', 'THE REPUBLIC OF UGANDA\nIN {{court}}\n(LAND DIVISION)\nCIVIL SUIT NO. {{case number}}\n\n{{plaintiff}} ........................ PLAINTIFF\nVERSUS\n{{defendant}} ........................ DEFENDANT\n\nPLAINT', 'Match the court, case number and party names to the actual filing and verify the appropriate court and division.'),
 ('Parties and claim', '1. The Plaintiff is {{plaintiff description}} and the address for service is {{plaintiff address}}.\n\n2. The Defendant is {{defendant description}} and service will be effected at {{defendant service details}}.\n\n3. The Plaintiff claims {{claim}}.', 'Identify each party, service particulars and the nature of the claim. Verify whether other interested parties must be joined.'),
 ('Purchase agreement', '4. The facts constituting the cause of action are:\n\n(a) {{land and agreement}}.\n(b) {{purchase price and deposit}}.\n(c) {{balance and completion terms}}.\n(d) {{transfer obligations}}.\n\n{{agreement annexures}}.', 'Identify the property and terms precisely from the genuine agreement. Attach authentic documents and any verified translation as annexures if appropriate.'),
 ('Mortgage and payment', '5. The Plaintiff alleges that {{mortgage discovery}}. {{search annexure}}.\n\n6. The parties allegedly agreed {{variation and mortgage release}}. {{lender annexure}}.\n\n7. The Plaintiff paid {{mortgage payment}}. {{payment annexure}}.', 'Separate the original agreement from any alleged oral variation. Verify the title search, lender position, payment and release status with actual records.'),
 ('Completion and breach', '8. The Plaintiff alleges {{completion attempts}}. {{completion annexure}}.\n\n9. The Defendant allegedly communicated {{cancellation}}. {{cancellation annexure}}.\n\n10. The Plaintiff contends {{breach and readiness}}.\n\n11. The Plaintiff alleges {{additional facts and loss}}.', 'Give a chronological account of actual communications, tender, alleged breach and loss. A party’s claim is not a finding, and a mortgage discharge must not be presumed.'),
 ('Notice and jurisdiction', '12. Notice or demand was {{notice details}}.\n\n13. The facts establishing jurisdiction are {{jurisdiction}}.', 'Verify notice requirements, limitation, venue and jurisdiction under current law and court practice.'),
 ('Prayer and close', 'WHEREFORE the Plaintiff prays for:\n\n(a) {{declaration}}.\n(b) {{specific performance and title relief}}.\n(c) {{damages}}.\n(d) {{costs and other relief}}.\n\nDATED at {{place and date}}.\n\n____________________________\nCOUNSEL FOR THE PLAINTIFF\n\nDRAWN AND FILED BY:\n{{filing details}}', 'State remedies and their factual and legal basis. Verify the availability of specific performance, title transfer, damages and any required parties.')]
EXAMPLE=[('Caption', '''THE REPUBLIC OF UGANDA
IN THE HIGH COURT OF UGANDA AT [COURT STATION]
(LAND DIVISION)
CIVIL SUIT NO. [NUMBER] OF [YEAR]

XXXX ........................................ PLAINTIFF
VERSUS
YYYY ........................................ DEFENDANT

PLAINT'''),('Parties and claim', '''1. The Plaintiff is an adult whose address for service is c/o MMMM Advocates, [address withheld].

2. The Defendant is an adult. The Plaintiff’s advocates undertake to effect service.

3. The Plaintiff claims breach of contract, specific performance, general damages and costs.'''),('Purchase and mortgage', '''4. The Plaintiff alleges that:

(a) The Plaintiff purchased land developed with a house from the Defendant under a written agreement. A copy of the agreement and its English translation are referred to as Annexures A and B. The property identifiers and dates are withheld.
(b) The agreed price was UGX 75,000,000. The Plaintiff paid UGX 10,000,000 on signing, leaving UGX 65,000,000 payable by the agreed date.
(c) The Defendant undertook to sign transfer forms and present the title upon payment of the balance. The Plaintiff says a title search revealed a mortgage that had not been disclosed. The search statement is referred to as Annexure C.
(d) The Defendant allegedly explained that a loan remained outstanding. The Plaintiff says the parties orally agreed to pay off the loan first so that the mortgage could be released and the title made available before payment of the remaining purchase price. A letter from the lender is referred to as Annexure D.
(e) The Plaintiff says the Defendant introduced the Plaintiff to the lender and that UGX 30,000,000 was paid by electronic transfer to clear the loan. The transfer is referred to as Annexure E. The mortgage release and title position must be verified independently.'''),('Completion and alleged breach', '''5. The Plaintiff alleges that the Defendant failed to attend a proposed meeting to receive the final payment and hand over title, despite several calls. A local official’s letter is referred to as Annexure F.

6. The Plaintiff says the Defendant sent a letter purporting to cancel the transaction for breach. That letter is referred to as Annexure G.

7. The Plaintiff denies breaching the agreement and says the Plaintiff was ready and willing to pay the remaining balance. The Plaintiff alleges that the Defendant knew the title was subject to a mortgage and was involved in arranging payment of the loan.

8. The Plaintiff further alleges that the cancellation was not in good faith, that a loan was obtained to fund the purchase and that the Plaintiff is in possession of the land and house.'''),('Notice and prayer', '''9. The Plaintiff says notice of intention to sue was served but ignored. The Plaintiff says the cause of action arose within the jurisdiction of this court.

WHEREFORE the Plaintiff prays for:
(a) A declaration that the Defendant breached the purchase agreement.
(b) Specific performance and handover of title.
(c) General damages.
(d) Costs.

DATED at [place] this [day] of [month], [year].

____________________________
COUNSEL FOR THE PLAINTIFF

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]''')]
