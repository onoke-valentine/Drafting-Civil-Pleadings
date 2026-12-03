"""Anonymised illustration adapted from a private land-sale plaint."""
SECTIONS = [
 ('Caption', 'THE REPUBLIC OF UGANDA\nIN {{court}}\n(LAND DIVISION)\nCIVIL SUIT NO. {{case number}}\n\n{{plaintiff}} ........................ PLAINTIFF\nVERSUS\n{{defendant}} ........................ DEFENDANT\n\nPLAINT', 'Match the court, case number and party names to the actual filing and verify the appropriate court and division.'),
 ('Parties and claim', '1. The Plaintiff is {{plaintiff description}} and the address for service is {{plaintiff address}}.\n\n2. The Defendant is {{defendant description}} and service will be effected at {{defendant service details}}.\n\n3. The Plaintiff claims {{claim}}.', 'Identify each party, service particulars and the nature of the claim. Verify whether other interested parties must be joined.'),
 ('Purchase agreement', '4. The facts constituting the cause of action are:\n\n(a) {{land and agreement}}.\n(b) {{purchase price and deposit}}.\n(c) {{balance and completion terms}}.\n(d) {{transfer obligations}}.\n\n{{agreement annexures}}.', 'Identify the property and terms precisely from the genuine agreement. Attach authentic documents and any verified translation as annexures if appropriate.'),
 ('Mortgage and payment', '5. The Plaintiff alleges that {{mortgage discovery}}. {{search annexure}}.\n\n6. The parties allegedly agreed {{variation and mortgage release}}. {{lender annexure}}.\n\n7. The Plaintiff paid {{mortgage payment}}. {{payment annexure}}.', 'Separate the original agreement from any alleged oral variation. Verify the title search, lender position, payment and release status with actual records.'),
 ('Completion and breach', '8. The Plaintiff alleges {{completion attempts}}. {{completion annexure}}.\n\n9. The Defendant allegedly communicated {{cancellation}}. {{cancellation annexure}}.\n\n10. The Plaintiff contends {{breach and readiness}}.\n\n11. The Plaintiff alleges {{additional facts and loss}}.', 'Give a chronological account of actual communications, tender, alleged breach and loss. A party’s claim is not a finding, and a mortgage discharge must not be presumed.'),
 ('Notice and jurisdiction', '12. Notice or demand was {{notice details}}.\n\n13. The facts establishing jurisdiction are {{jurisdiction}}.', 'Verify notice requirements, limitation, venue and jurisdiction under current law and court practice.'),
 ('Prayer and close', 'WHEREFORE the Plaintiff prays for:\n\n(a) {{declaration}}.\n(b) {{specific performance and title relief}}.\n(c) {{damages}}.\n(d) {{costs and other relief}}.\n\nDATED at {{place and date}}.\n\n____________________________\nCOUNSEL FOR THE PLAINTIFF\n\nDRAWN AND FILED BY:\n{{filing details}}', 'State remedies and their factual and legal basis. Verify the availability of specific performance, title transfer, damages and any required parties.')]
EXAMPLE = [
 ('Caption', '''THE REPUBLIC OF UGANDA
IN THE HIGH COURT OF UGANDA HOLDEN AT [COURT STATION]
LAND DIVISION
CIVIL SUIT NO. [NUMBER] OF 2022

XXXX ................................ PLAINTIFF
VERSUS
YYYY ................................ DEFENDANT

PLAINT'''),
 ('Parties and claim', '''1. The Plaintiff is a female adult Ugandan of sound mind whose address for purposes of this suit shall be c/o MMMM Advocates, [address withheld].

2. The Defendant is a male adult Ugandan believed to be of sound mind. The Plaintiff's advocates undertake to effect service of court process on him.

3. The Plaintiff's claim against the Defendant is for breach of contract, an order of specific performance, general damages and costs of the suit.'''),
 ('Purchase, mortgage and completion', '''4. The cause of action arose as follows:

(a) By an agreement dated 25 February 2022, the Plaintiff purchased from the Defendant land developed with a house. The sale agreement and English translation are attached hereto and marked Annexures A and B respectively.
(b) The agreed purchase price was UGX 75,000,000. The Plaintiff paid UGX 10,000,000 on signing, with the balance of UGX 65,000,000 payable by 1 March 2022.
(c) The Defendant undertook to sign transfer forms and present the certificate of title upon payment of the balance. The Defendant did not disclose a mortgage on the title, which she discovered through a search. The search statement is attached hereto and marked Annexure C.
(d) The Plaintiff engaged the Defendant about the mortgage and he disclosed an outstanding loan charged against the title which he had not paid.
(e) The parties orally agreed that the outstanding loan would first be paid so that the mortgage could be released and the title made available before final payment of the purchase price. The Defendant introduced the Plaintiff to his lender, ZZZZ Ltd, on 28 February 2022. The lender's letter is attached hereto and marked Annexure D.
(f) The outstanding loan balance on 28 February 2022 was stated as UGX [figure unclear] (Thirty Million Shillings). The Plaintiff paid by electronic funds transfer on 1 March 2022 for the loan to be paid, the mortgage released and the title made available. The transfer is attached hereto and marked Annexure E.
(g) On 2 March 2022 the Plaintiff called and asked the Defendant to meet before the local council chairperson so that she could make final payment and receive the title, but he did not attend.
(h) Several calls were made but the Defendant refused or failed to attend so the transaction could be completed. The chairperson's letter dated 2 March 2022 is attached hereto and marked Annexure F.
(i) On 3 March 2022 the Plaintiff received a letter purporting to cancel the transaction for breach of contract. It is attached hereto and marked Annexure G.'''),
 ('Further allegations and prayer', '''5. The Plaintiff denies breach and avers that the Defendant breached the contract, while she was always ready and willing to pay the balance.

6. The Defendant was aware that he did not have the certificate of title and that it was subject to a running mortgage, but represented himself as ready to sign and hand over transfer forms and the title.

7. The Plaintiff did not act alone in paying the Defendant's UGX 30,000,000 loan for release of the mortgage and title. The Defendant was fully involved and introduced her to the lender.

8. The purported termination was not in good faith and was intended to defraud her, although she was ready and willing to honour her bargain.

9. The Plaintiff obtained a loan to purchase the land and is paying interest on it.

10. The Plaintiff contends that the Defendant has no defence and that she is in possession of the land and house.

11. Notice of intention to sue was served on the Defendant but ignored.

12. The cause of action arose within the jurisdiction of this Honourable Court.

WHEREFORE the Plaintiff prays for:
(a) A declaration that the Defendant breached the purchase agreement dated 25 February 2022.
(b) Specific performance and handover of title.
(c) General damages.
(d) Costs of the suit.

DATED at [place] this [day] of [month], 2022.

____________________________
COUNSEL FOR THE PLAINTIFF

DRAWN AND FILED BY:
MMMM Advocates, [address withheld]''')]
