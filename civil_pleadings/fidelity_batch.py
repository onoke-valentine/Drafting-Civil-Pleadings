"""Masked source-informed illustrations, retaining pleading numbering and particulars."""

COURT = "THE REPUBLIC OF UGANDA\nIN THE CHIEF MAGISTRATES' COURT OF KAMPALA AT [COURT STATION]\nCIVIL SUIT NO. [NUMBER] OF 2022\n\n"
CLOSE = "DATED at [place] this [day] of [month], 2022.\n\n____________________________\nCOUNSEL FOR THE PLAINTIFF\n\nDRAWN AND FILED BY:\nMMMM Advocates, [address withheld]"

TRANSFER = [
 ('Caption', COURT + 'XXXX LTD ................................ PLAINTIFF\nVERSUS\n1. YYYY LTD\n2. ZZZZ\n3. NNNN ................................ DEFENDANTS\n\nPLAINT'),
 ('Parties and claim', '''1. The Plaintiff is a limited liability company incorporated under the laws of Uganda with capacity to sue and be sued. Its address for purposes of this suit shall be c/o MMMM Advocates, [address withheld].

2. The first Defendant is a limited liability company incorporated under the laws of Uganda with capacity to sue and be sued. The Plaintiff's advocates undertake to effect service of court process on it.

3. The second Defendant is a male adult Ugandan presumed to be of sound mind, the former chief executive officer of the first Defendant and a signatory to its bank account. The Plaintiff's advocates undertake to effect service of court process.

4. The third Defendant is a male adult Ugandan presumed to be of sound mind, the chairperson of the first Defendant and a co-signatory to its bank account. The Plaintiff's advocates undertake to effect service of court process.

5. The Plaintiff's claim against the Defendants jointly is for unjust enrichment and money had and received.'''),
 ('Facts', '''6. The facts giving rise to the Plaintiff's cause of action are as follows:

(a) On 21 October 2021 the Plaintiff's bankers, PPPP Bank, erroneously credited the account belonging to the first Defendant, held with QQQQ Bank, with UGX 30,187,940 (Thirty Million One Hundred and Eighty-Seven Thousand Nine Hundred and Forty Shillings). Account identifiers are withheld.

(b) The Plaintiff wrote to its bankers to reverse the transaction, but received no official response from them.

(c) The Plaintiff also wrote to the first Defendant's bankers bringing the error to their attention. A copy of the letter is attached as Annexure A.

(d) The Plaintiff was advised by the bank to engage the account signatories, being the second and third Defendants, to obtain consent to reverse the transaction.

(e) The Plaintiff consequently contacted the second and third Defendants as account signatories to engage them to order reversal.

(f) The Plaintiff avers that the engagements were futile, as the signatories refused to engage their bankers to reverse the transaction.

7. The Plaintiff avers and contends that the actions of the second and third Defendants amount to unjust enrichment from money had and received and prays that they be found liable.

8. The Defendants were served with demand letters but rejected receipt of them.

9. This matter arose within the jurisdiction of this Honourable Court.'''),
 ('Prayer and close', '''WHEREFORE the Plaintiff prays for judgment against the Defendants jointly and severally for:

(a) An order for repayment of the suit amount.
(b) Interest on the principal sum at a commercial rate of 25%.
(c) General damages of UGX 10,000,000.
(d) Exemplary damages.
(e) Costs of the suit.
(f) Any further remedy this Honourable Court may be pleased to grant.

'''+CLOSE)]

TITLE = [
 ('Caption', COURT + '1. XXXX BANK LTD\n2. YYYY ................................ PLAINTIFFS\nVERSUS\nZZZZ ................................ DEFENDANT\n\nPLAINT'),
 ('Parties and relief', '''1. The first Plaintiff is a body corporate with capacity to sue and be sued, operating as a duly licensed financial institution under the laws of Uganda, and the second Plaintiff is a male adult Ugandan. The Plaintiffs' address for purposes of this suit shall be c/o the legal department of XXXX Bank Ltd, [address withheld].

2. The Defendant is a body corporate with capacity to sue and be sued in its own name, sued through its subordinate land board. The Plaintiffs' advocates undertake to effect service of court process upon it.

3. The Plaintiffs claim:

(i) A declaration that the Defendant is in breach of its obligation to process and deliver a certificate of title to the suit land.
(ii) Specific performance requiring it to process and deliver the certificate of title immediately.
(iii) In the alternative, without prejudice to (ii), refund of UGX 9,340,000 paid for processing the title.
(iv) General damages for breach of contract from July 2018 to date.
(v) Punitive damages for recklessness and indifference.
(vi) Costs of the suit.
(vii) Interest on (ii) and (iv).'''),
 ('Facts', '''4. The facts giving rise to the Plaintiffs' cause of action are as follows:

(a) The second Plaintiff is the owner of land measuring 0.12 acres in Kampala, the suit land, and is a customer of the first Plaintiff. Specific land identifiers are withheld.
(b) In 2018 the Plaintiffs agreed that the first Plaintiff would facilitate the second Plaintiff's acquisition of a certificate of title, after which the title would be handed over to the first Plaintiff.
(c) The first Plaintiff wrote to the Defendant seeking the requirements for the second Plaintiff's acquisition of title. A copy is attached as Annexure A.
(d) The Defendant informed the first Plaintiff of the requirements and gave a timeline of three months to complete the process and deliver the title. A copy is attached as Annexure B.
(e) Pursuant to that communication, the first Plaintiff paid UGX 9,740,000 to the Defendant for premium, ground rent and title processing.
(f) The Plaintiffs waited for delivery, but after months without result the Defendant continued to delay, to their inconvenience and disappointment.
(g) The Plaintiffs demanded the title and wrote several demands to the Defendant without success. Copies are collectively attached as Annexure C.

5. Since the payments in 2018, the Defendant has never processed the certificate of title despite reminders. The Plaintiffs allege recklessness, indifference and high-handedness and claim punitive damages.

6. The Plaintiffs allege loss of business from the failure to process the title. The second Plaintiff alleges stress and anguish from the delay, for which the Plaintiffs claim general damages.

7. The first Plaintiff served a notice of intention to sue in December 2021, but alleges that the Defendant did nothing and gave no response. The Plaintiffs also seek punitive and aggravated damages. A copy is attached as Annexure D.

8. The cause of action arose in Kampala within the jurisdiction of this Court.'''),
 ('Prayer and close', '''WHEREFORE the Plaintiffs pray for:

(i) A declaration that the Defendant is in breach of its obligation to process and deliver a certificate of title to the suit land.
(ii) Specific performance requiring the Defendant to process and deliver the certificate of title immediately.
(iii) In the alternative, without prejudice to (ii), refund of UGX 9,740,000 paid for processing the certificate of title.
(iv) General damages of UGX 20,000,000 for mental anguish, stress, time and effort spent seeking performance from 2018 to date.
(v) Punitive damages of UGX 10,000,000 for the alleged recklessness, high-handedness and indifference.
(vi) Costs of the suit.
(vii) Interest on (iii), (iv) and (v).

'''+CLOSE.replace('COUNSEL FOR THE PLAINTIFF','COUNSEL FOR THE PLAINTIFFS').replace('MMMM Advocates','XXXX Bank Ltd, legal department'))]

HIRE = [
 ('Caption', COURT + 'XXXX ................................ PLAINTIFF\nVERSUS\n1. YYYY LTD\n2. ZZZZ ................................ DEFENDANTS\n\nPLAINT'),
 ('Parties and claim', '''1. The Plaintiff is a male adult Ugandan of sound mind whose address for purposes of this suit shall be c/o MMMM Advocates, [address withheld].

2. The first Defendant is a company duly incorporated under the laws of Uganda. The Plaintiff's advocates undertake to effect service of court process on it.

3. The second Defendant is a male adult Ugandan presumed to be of sound mind and a guarantor of the first Defendant. The Plaintiff's advocates undertake to effect service of court process on him.

4. The Plaintiff's claim against the Defendants jointly and severally is for:
(a) A declaration that the Defendant is in breach of contract.
(b) Recovery of UGX 3,080,000 as special damages.
(c) General damages.
(d) Interest on (b) and (c) at 24% per annum from the date of the cause of action until payment in full.
(e) Costs of the suit.'''),
 ('Facts and particulars', '''5. The facts constituting the Plaintiff's cause of action arose as follows:

(a) By a memorandum of understanding entered into by the parties on 23 May 2021, the Plaintiff hired out his truck to the first Defendant for use in the garbage collection business. A copy is attached as Annexure A. The registration number is withheld.
(b) The memorandum between the Plaintiff and first Defendant commenced on 25 May 2021, when the Defendant immediately began using the truck.
(c) Under the memorandum the first Defendant was to pay the Plaintiff UGX 1,300,000 every two weeks.
(d) The money was to be deposited in the Plaintiff's bank account. Account identifiers are withheld.
(e) Under the contract, failure to pay on time and to keep the truck in good form would amount to a fundamental breach and could lead to cancellation.

6. The first Defendant took and used the truck and allegedly refused or ignored payment totalling UGX 3,080,000, claimed as special damages.

PARTICULARS OF SPECIAL DAMAGES

UGX 3,080,000 being the amount due to the Plaintiff. Annexure B is a notice acknowledging the debt.

7. The Plaintiff contends that the second Defendant guaranteed the debt of the first Defendant, a company in which he has shares, and is equally liable to pay it.

8. The Plaintiff alleges psychological torture and economic loss because the truck was returned in bad shape and unable to carry out any activity. The Plaintiff claims general damages. Photographs of the truck on its return are attached as Annexure C.

9. The Plaintiff also prays for interest on the above sums.

10. The Defendants were issued a notice of intention to sue but have not paid.

11. The cause of action arose within the jurisdiction of this Honourable Court.'''),
 ('Prayer and close', '''WHEREFORE the Plaintiff prays for judgment against the Defendants for:

(a) A declaration that the Defendants breached the contract with the Plaintiff.
(b) An order for payment of UGX 3,080,000 by the Defendants.
(c) General damages.
(d) Interest at 24% from the date of the cause of action until payment in full.
(e) Costs of the suit.

'''+CLOSE)]

CHEQUE = [
 ('Caption', COURT + 'XXXX ................................ PLAINTIFF\nVERSUS\nYYYY ................................ DEFENDANT\n\nPLAINT BY SUMMARY SUIT\n(Under Order 36, Civil Procedure Rules)'),
 ('Parties and claim', '''1. The Plaintiff is a male adult Ugandan citizen of sound mind, whose address for purposes of this suit shall be c/o MMMM Advocates, [address withheld].

2. The Defendant is a female adult Ugandan presumed to be of sound mind. The Plaintiff's advocates undertake to effect service of court process on the Defendant.

3. The Plaintiff brings this suit against the Defendant for recovery of UGX 6,400,000 as money outstanding from a friendly loan advance, interest and costs of the suit.'''),
 ('Facts', '''4. The facts giving rise to the cause of action are as follows:

(a) On or about July 2021 the Defendant approached the Plaintiff and requested a friendly loan of UGX 5,400,000 (Six Million Four Hundred Thousand Shillings). The Plaintiff gave the Defendant the money and she issued him a bank cheque dated 3 August 2021, payable after one month, and dated it 3 August 2027.

(b) The Defendant did not pay as promised. When the Plaintiff banked the cheque it was dishonoured due to insufficient funds in the Defendant's account. A statement of dishonour and photocopy of the cheque are attached as Annexure A. The Defendant was notified of the dishonour.

(c) The Defendant also gave the Plaintiff a photocopy of the logbook for her motor vehicle. A photocopy is attached as Annexure B. The registration number is withheld.

(d) The whole sum advanced to the Defendant is said to remain due and outstanding.

5. The Plaintiff contends that money meant to be repaid in one month has not been paid as agreed and remains outstanding at filing.

6. The Plaintiff alleges inconvenience, breach of trust and breach of agreement due to non-payment and prays for interest.

7. The Plaintiff alleges that non-payment prevented him from using his money and claims interest at a commercial rate from default until payment in full.

8. The Plaintiff alleges that the Defendant is indebted in the suit claim and has no valid defence.

9. The cause of action arose in Kampala within this Court's jurisdiction.'''),
 ('Prayer and close', '''WHEREFORE the Plaintiff prays for judgment against the Defendant for:

(i) Recovery of UGX 6,400,000.
(ii) Interest at court rate from filing until payment in full.
(iii) Costs of the suit.

'''+CLOSE)]

VEHICLE = [
 ('Caption', "THE REPUBLIC OF UGANDA\nIN THE MAGISTRATE'S COURT OF KAMPALA\nHOLDEN AT [COURT STATION]\nCIVIL SUIT NO. [NUMBER] OF 2022\n\nXXXX ................................ PLAINTIFF\nVERSUS\nYYYY ................................ DEFENDANT\n\nPLAINT"),
 ('Parties and relief', '''1. The Plaintiff is a male adult Ugandan of sound mind whose address for service is c/o MMMM Advocates, [address withheld].

2. The Defendant is a male adult Ugandan presumed to be of sound mind. The Plaintiff's advocates undertake to serve court process on him.

3. The Plaintiff claims recovery of his car from the Defendant, alleging that the Defendant obtained physical possession illegally through coercion and duress. Vehicle registration details are withheld.

4. The Plaintiff seeks orders that the Defendant relinquish physical possession of the car, declarations that the Plaintiff lawfully owns it and that the Defendant fraudulently acquired it, general damages and costs.'''),
 ('Facts', '''5. The facts constituting the cause of action are as follows:

(a) Sometime in July 2021, ZZZZ and NNNN approached the Plaintiff, saying they had won a contract to transport construction machines from Uganda to Rwanda, and requested use of his US dollar account for the transportation money.
(b) The Plaintiff agreed and gave them his US dollar account details at PPPP Bank on a promise of commission. Account identifiers are withheld.
(c) Shortly thereafter USD 8,000 was wired to the account. The Plaintiff withdrew it and handed it to ZZZZ and NNNN.
(d) In October 2021, the Plaintiff received a call from persons requesting a business meeting. He agreed and met them at a shopping centre, where plain-clothed persons arrested him and detained him at a police station.
(e) Those persons, whom the Plaintiff says he later learned were police officers, told him to pay the USD 8,000 received in his account in July 2021.
(f) The Plaintiff says he remained in police custody for six days and was released on an order from investigative officers, who told him that the State Attorney was unwilling to prosecute the matter.
(g) On 12 November 2021, the Plaintiff alleges that plain-clothed persons identifying themselves as military intelligence officers kidnapped him from a fuel station.
(h) One of those persons, QQQQ, identified himself as the complainant in the earlier matter.
(i) The Plaintiff alleges he was taken to an ungazetted detention facility, commonly known as a safe house, and detained for almost 14 days.
(j) At the facility, the Plaintiff was told to call his wife to bring his car as security for the USD 8,000 received in his account.
(k) The Plaintiff alleges that he was tortured and denied access to his relatives and lawyers.
(l) The Plaintiff called his wife, who brought the car together with his brother-in-law.
(m) The Plaintiff alleges that QQQQ and others ordered him at gunpoint to sign a transfer form bearing the Defendant's name, saying that the Defendant had already paid QQQQ UGX 25,000,000 directly.
(n) The Plaintiff says that because of the torture and treatment in custody, and to secure his freedom, he agreed and executed the transfer forms naming the Defendant as transferee.
(o) The Plaintiff says he was released after executing the forms and left the car at the facility against his will.'''),
 ('Subsequent events and particulars', '''(p) After release, the Plaintiff asked the Chief Licensing Officer to cancel the application to transfer the vehicle's registration from his name to the Defendant's, but received no response. A copy of the request is attached as Annexure A.
(q) The Plaintiff says that on 22 November 2022, through his lawyers, he complained to the Resident State Attorney of kidnap, torture and inhuman crimes. The complaint is attached as Annexure B.
(r) The Plaintiff obtained an order on 16 December 2021 from a Chief Magistrates Court for reinstatement of his name on the vehicle registration book. A copy is attached as Annexure C.
(s) The Plaintiff notified the Uganda Revenue Authority of the order and paid the required fees. His name was reinstated on the registration book, a copy of which is attached as Annexure D.
(t) The Plaintiff says he has sought physical possession of the car from the Defendant since reinstatement, but without success.

PARTICULARS OF FRAUD

(a) Alleged fraudulent transfer of the registration book into the Defendant's name without the Plaintiff's approval.
(b) Alleged fraudulent physical possession of the chattel without legal possession.

PARTICULARS OF DURESS

(a) Forced execution of the transfer documents at gunpoint.
(b) Beatings, intimidation and threats of the Plaintiff by security operatives during ungazetted custody to effect the transfer.
(c) Forced surrender of physical possession of the chattel as a precondition for release from detention.

6. The car is valued at UGX 20,000,000, which the Plaintiff says is within the jurisdiction of this Court.

7. The cause of action arose within the jurisdiction of this Honourable Court.'''),
 ('Prayer and close', '''WHEREFORE the Plaintiff prays for judgment against the Defendant for:

(i) An order requiring the Defendant to relinquish physical possession of the car to the Plaintiff.
(ii) A declaration that the car is lawfully owned by the Plaintiff.
(iii) A declaration that the Defendant fraudulently acquired and obtained the car.
(iv) General damages.
(v) Costs.

'''+CLOSE)]
