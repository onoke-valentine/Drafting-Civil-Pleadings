"""One-off: register batch #11 worked formats in worked_formats.py."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
path = ROOT / 'civil_pleadings' / 'worked_formats.py'
src = path.read_text(encoding='utf-8')

NEW = [
 ('notice-of-motion-extract-summary-suit-summons',
  'Notice of motion (set aside dismissal for non-service; reinstate; extract summons on a summary plaint)',
  'Plaintiff’s application in a summary suit dismissed for non-service: set aside the dismissal order, reinstate the suit, leave to effect court process out of time, leave to extract summons on a summary plaint for service on the respondent, and costs in the cause; supported by a companion affidavit and a summary of evidence. Advocate-drawn application; not court-issued. Carried from corpus folios P02-0123 and P02-0124 (duplicate copies).',
  'Notice of motion template only. Not legal advice and not a filed document; verify the procedural route (Order 52, sections 98 and 101 CPA as filed), the underlying summary suit, the service-out-of-time facts against the record, the fresh-summons direction and the current rules before filing; costs prayers must follow the event.'),
 ('summary-plaint-study-leave-bonding-refund',
  'Plaint under summary procedure (recovery of bonded study-leave emoluments)',
  'Public university established by an Act of Parliament sues a former assistant lecturer under Order 36 rule 1 CPR S.I. 71-1 and section 98 CPA: breach of a study-leave bonding agreement and recovery of emoluments paid during the leave period, claimed as money had and received (UGX 493,569,378/= as filed); the plaint incorporates a verifying affidavit. Advocate-drawn pleading; not court-issued.',
  'Pleading template only. Not legal advice and not a filed document; verify the summary-procedure route (Order 36 rule 1 CPR, section 98 CPA), jurisdiction (public body), the bonding-agreement terms and the computation of emoluments claimed before filing; the verifying affidavit must be sworn by an authorised officer before an authorised commissioner.'),
 ('election-petition-strike-out-submissions-no-jurisdiction',
  'Written submissions (election petition - strike out for no jurisdiction: notice never served within time)',
  'Successful party’s written submissions (local government election petition) for an order that the court has no jurisdiction: the petition and notice were never served within the prescribed period; substituted service cannot revive an expired notice; no extension was sought within the statutory window (Cap. 138 Local Governments Act seven-day rule as filed; S.I. 141-2 numbering as filed; section 5(3) Local Governments (Election Regulations) as filed); dismissal follows by operation of law (Order 5 rule 1(3) CPR as filed); authorities recorded as filed (Rwabuganda [2014] UGCA 102; Bitamisi Namuddu [2018] UGSC 53) - verify standing, currency and proposition against the official reports before citing. Applicant-drawn submissions; not court-issued.',
  'Written submissions template only. Not legal advice; every citation is recorded as filed and must be independently verified (Cap. 138 seven-day rule, S.I. 141-2 numbering, Order 5 rule 1(3) CPR, the Rwabuganda and Bitamisi Namuddu decisions) - do not cite them as settled law without verification; the submissions must rest on the record, not on extraneous matters.'),
 ('affidavit-in-rejoinder-election-petition-service',
  'Affidavit in rejoinder (election petition - substituted service of an expired notice)',
  'Applicant rejoins to the respondent’s affidavit in reply in an election petition service application: no valid service of the notice and petition at the known residence; substituted service does not enlarge time for service; ECCMIS filing is not service; Cap. 138 and S.I. 141-2 numbering as filed - verify before citing; authorities recorded as filed must be verified. Applicant-drawn; not court-issued.',
  'Affidavit template only. Not legal advice; verify the citation numbering as filed (Cap. 138; S.I. 141-2) and the service record line by line (ECCMIS annexures); substituted service is not enlargement of time; complete the jurat only before an authorised commissioner; authorities are recorded as filed - verify standing, currency and proposition before citing.'),
 ('application-add-parties-land-sale',
  'Chamber summons (add necessary parties; land transactions)',
  'Plaintiff in a land suit (Jinja High Court) applies by chamber summons under section 98 CPA, Order 1 rule 10(2) and Order 6 rule 19 CPR for orders adding the seller and his company as defendants: the claim concerns land comprised in a registered title (approximately 81 hectares as filed); the applicant entered the transactions in good faith for valuable consideration; their presence is necessary for the effectual and complete determination of all questions in controversy; joinder avoids multiplicity and conflicting findings; no prejudice if allowed. Applicant-drawn; not court-issued.',
  'Chamber summons template only. Not legal advice and not a filed document; verify the title reference and acreage against the title instrument, the connected-suit particulars, the affidavit annexures and the Order 1 rule 10(2)/Order 6 rule 19 CPR route (section 98 CPA) before filing; the registrar dates and seals, not the applicant.'),
 ('company-single-director-meeting',
  'Chamber summons (permission to hold a single director’s meeting after death of the other director)',
  'Surviving director/shareholder (minority) of a two-director company applies under section 98 CPA, sections 138(1)-(2), 284 and 291 of the Companies Act, Cap. 106 (as filed) and Order 38 rule 6(h) CPR (as filed) for permission to hold a single director’s meeting to pass resolutions for business continuity upon the death of the other director, and a direction that URSB register the resolution lawfully passed; search report and death certificate annexed. Applicant-drawn; not court-issued.',
  'Chamber summons template only. Not legal advice and not a filed document; verify the Companies Act, Cap. 106 section numbering as filed (138, 284 and 291) and Order 38 rule 6(h) CPR; attach the URSB search report and the death certificate; the registry lodges and fixes, the advocate never completes the registry block; verify there is no alternative mechanism before seeking this order.'),
 ('company-single-member-meeting',
  'Chamber summons (permission to hold a single member’s meeting after death of the majority shareholder)',
  'Surviving 1% shareholder applies under the same Companies Act and CPR provisions for permission to hold a single member’s meeting for business continuity upon the death of the 99% majority shareholder; the surviving director failed to run the company (rent allegedly diverted to personal accounts); direction to URSB to register the resolution; search report and death notification record annexed. Applicant-drawn; not court-issued.',
  'Chamber summons template only. Not legal advice and not a filed document; verify the Companies Act, Cap. 106 section numbering as filed and Order 38 rule 6(h) CPR; attach the URSB search report and death notification record; the mismanagement account must be evidenced, not alleged generally; the registry lodges and fixes, the advocate never completes the registry block.'),
 ('reply-to-counterclaim-loan-mukono',
  'Reply to written statement of defence and defence to counterclaim (loan - USD claim)',
  'Plaintiff joins issue on a defence in a loan-recovery suit and answers the defendants’ counterclaim: guarantee of the loan repayment; limitation continuously revived through a plethora of communications; cheques issued as security, not stale; approbate and reprobate; afterthought diagnosis; conjured-up agent; prayer - dismiss the defence and counterclaim; judgment for the claimed sum (USD 160,000/= as filed) or such amount as is proved; costs. Advocate-drawn; not court-issued.',
  'Pleading template only. Not legal advice and not a filed document; verify the joinder particulars, the limitation computation, the documentary record (acknowledgment, security, meeting note), the strict-proof demands and the current rules before filing; the reply is evidence-led - orient every rejoinder paragraph to a named document.'),
 ('reply-to-counterclaim-land-amalgamation',
  'Reply to amended defence and defence to counterclaim (land paid for; amalgamation)',
  'Plaintiff answers the amended defence and counterclaim: the plaint itself cross-referred to the letter of administration and the consent agreement; those documents are valid despite disputed signatures; subsequent consent proceedings are void in law; consideration paid to the administrator and witnessed; bona fide purchaser for value; amalgamation order sought; interest and costs. Advocate-drawn; not court-issued.',
  'Pleading template only. Not legal advice and not a filed document; verify the letter of administration, the consent agreement, the RDC-chaired meeting particulars, the amalgamation application status, the interest plea and the current rules before filing; advice-of-advocate clauses must disclose their source.'),
 ('notice-of-motion-mobile-money-wrong-number',
  'Notice of motion (stay of execution; wrong mobile-money transfer)',
  'Mobile-money customer applies under sections 98 and 33 CPA and Order 22 rules 23(1) and 22(1)(3) CPR (as filed) for orders setting aside an auction sale and the attachment of movable property (mattress and fridge) pending lis pendens; the transfer was to a wrong number on the same day; the operator reversed but re-credited the same erroneous number; the customer-care avenue remained unutilised before enforcement; the decretal sum cannot be raised. Applicant-drawn; not court-issued.',
  'Notice of motion template only. Not legal advice and not a filed document; verify the lis pendens status, the Order 22 rule numbers as filed, the warrant of attachment, the sale record and the customer-care trail; mask all telephone numbers and national identification numbers; costs prayers must follow the event.'),
 ('application-leave-to-defend-summary-suit',
  'Chamber summons (leave to appear and defend a summary suit)',
  'Defendant applies under Order 51 rule 6(2) and Order 52 rules 1 and 2 CPR and sections 96 and 98 CPA (as filed) for leave to appear and defend a summary suit (UGX 57,109,987/= as filed): WhatsApp “service” 8 September 2026; the loan agreement materially varies the facility documentation; triable issues; good and arguable defence; unconditional or conditional leave; stay of execution pending hearing; justice before technicalities; self-drawn example. Defendant-drawn; not court-issued.',
  'Chamber summons template only. Not legal advice and not a filed document; verify the service mode and date, the facility letter against the alleged loan agreement, the demand computation, the security offered and the current rules before filing; the good-and-arguable-defence threshold is assessed on the merits - do not overstate it.'),
 ('notice-of-motion-mobile-money-fraud-release',
  'Notice of motion (ex parte) (release of mobile money blocked for suspected fraud)',
  'Private mobile-money customer applies ex parte under Order 52 rules 1 and 2 CPR and section 98 CPA “Cap 71” as filed for release of UGX 295,000/= (as filed) fraudulently obtained through an online investment scheme by the respondent operator’s clients, the recipient lines being blocked for suspicion of fraud; the respondent advised the applicant to process a court order; the corpus also contains the ex parte order granting release; costs in the cause/no order as to costs as filed. Applicant-drawn; not court-issued.',
  'Notice of motion template only. Not legal advice and not a filed document; never reproduce the applicant’s NIN, phone numbers or the recipients’ phone numbers and names in any deliverable; verify the Communications Act title as filed, the “Cap 71” citation as filed, the transaction table against the screen shots and the current practice for ex parte orders before filing; the order discloses only what was applied for.'),
 ('opposition-stay-execution-power-of-attorney',
  'Written submissions (opposition to stay of execution - void power of attorney)',
  'Judgment creditor opposes the judgment debtors’ application for stay of execution pending appeal: the application is not properly before the court (chamber summons instead of notice of motion; wrong law cited as filed); the power of attorney executed in two jurisdictions on the same day for present use in Uganda is void (MacFoy v United Africa Co Ltd [1961] 3 All ER 224 (PC), as recorded as filed); no imminent threat and no substantial loss (Order 22; Order 52; Order 43 rule 4(3) CPR as filed); authorities recorded as filed - verify. Judgment-creditor-drawn; not court-issued.',
  'Written submissions template only. Not legal advice; verify the procedural route (notice of motion, not chamber summons, for stay of execution), the two-jurisdiction execution chronology (the same-day power of attorney), and every citation (Order 22, Order 52, Order 43 rule 4(3); MacFoy as recorded as filed) against the official reports and the current rules before citing or filing.'),
 ('affidavit-in-rejoinder-ex-parte-land-estate',
  'Affidavit in rejoinder (ex parte judgment; estate land; beneficiaries rejoin)',
  'A direct beneficiary of an estate, suing through a holder of a power of attorney, rejoins in an application to set aside an ex parte judgment: beneficiaries are direct beneficiaries of the estate; dealings in the estate properties are pending interrogation in the Land Division; preliminary objections; fraud; the Land Division plaint is annexed (Annexure “A” as filed); the deponent adopts and affirms the supporting affidavit. Applicant-drawn; not court-issued.',
  'Affidavit template only. Not legal advice; verify the grant, the power of attorney, the Land Division plaint (Annexure “A”), the fraud particulars and the ex parte record before filing; disclose the source of every paragraph deposed to on information and belief; complete the jurat only before an authorised commissioner; authorities are recorded as filed - verify.'),
 ('affidavit-in-rejoinder-election-petition-late-affidavits',
  'Affidavit in rejoinder (election petition - affidavits filed after the answers without leave)',
  'Applicant rejoins to the respondent’s affidavit in reply in an application (election miscellaneous application as filed) to strike out and expunge affidavits and attachments placed on the election-petition record after the answers were filed, without leave and without service (Local Governments Act, Cap. 138 and Parliamentary Elections (Election Petitions) Rules, S.I. 141-2 numbering and section references as filed); the matter not having been concluded, file with leave only. Applicant-drawn; not court-issued.',
  'Affidavit template only. Not legal advice; verify the Cap. 138 and S.I. 141-2 citations as filed, the impugned affidavits’ filing dates against the record, the absence of leave and service, and complete the jurat only before an authorised commissioner; ECCMIS upload is not service; authorities are recorded as filed - verify.'),
 ('written-submissions-election-petition-no-cause',
  'Written submissions (election petition - no reasonable cause of action; strike-out)',
  'Successful candidate and the Electoral Commission submit for strike-out: no reasonable cause of action disclosed - election-petition pleadings must be precise, specific and unambiguous (Mithilesh Kumar v R. Venkataraman; V.M. Singh v Feroze Varun Gandhi (Allahabad High Court) as recorded as filed, Indian persuasives only); no particulars; matters falling within the Electoral Commission’s jurisdiction; amendment without leave; the translation certificate invalid (Illiterates Protection Act); prayer - petition struck out with costs. Authorities recorded as filed - verify standing, currency and proposition before citing. Applicant-drawn; not court-issued.',
  'Written submissions template only. Not legal advice; the cited authorities are recorded as filed (Mithilesh Kumar 1987 AIR 2371; V.M. Singh, AIR 2012 (NOC) 394 (ALL.) - Indian persuasive decisions only) and must be verified against the official reports for standing, currency and proposition before citing; verify the Electoral Commission original-jurisdiction analysis and the Illiterates Protection Act certificate issue against the record; the submissions must rest on the pleadings, not extraneous matters.'),
 ('affidavit-in-reply-workmens-compensation-third-party',
  'Affidavit in reply (workmen’s compensation - insurer Third Party)',
  'Legal officer of the Third-Party insurer deposes to liability: the policy issued covers accidental bodily injury in the course of employment; premiums and compensation are based on declared salaries; drivers were declared at UGX 550,000/= gross monthly earnings (as filed); compensation for permanent total incapacity computed as sixty months plus one-quarter (UGX 550,000/= × 60 + ¼ = UGX 41,250,000/= plus UGX 5,000,000/= as filed); policy and staff schedule annexed as “A” and “B”. Third-Party-drawn; not court-issued.',
  'Affidavit template only. Not legal advice; verify the policy terms, the declared-salary schedule against the Return of Earnings, the computation (UGX 550,000/= × 60 + one-quarter as filed), the annexures (“A” policy, “B” staff schedule) and the Workmen’s Compensation Act provisions as filed; complete the jurat only before an authorised commissioner; do not overstate the award - present it as the Third Party’s assessment.'),
 ('index-of-authorities-judicial-review-public-acquisition',
  'Index of authorities (judicial review - public land acquisition clearance)',
  'Applicants’ index of authorities in a judicial review miscellaneous cause (Attorney General decision and administrative clearance concerning the proposed government acquisition of land): enumerated authorities with page references - Millennium Tiles (U) Limited v Kampala Tiles Market Limited (Misc. App. 472 of 2024 as filed); Associated Provincial Picture Houses Limited v Wednesbury Corporation [1947] 2 All ER 680; Dr Lam-Lagoro James v Muni University [2017] UGHCCD 85; Balondemu David v Law Development Centre [2016] UGHCCD 109; Kabagambe Asol & 2 Ors v Electoral Commission (CP 1 of 2006); Attorney General of Hong Kong v Ng Yuen Shiu [1983] 2 AC 629; Council of Civil Service Unions v Minister for the Civil Service [1985] AC 374; Geraldine Busuulwa Ssali HCMA 0116-2016; R v Gray [1900] 2 QB 36 - highlighted and filed on ECCMIS with the submissions. Applicant-drawn; not court-issued.',
  'Index template only. Not legal advice; every authority is recorded as filed and the page ranges index the bound bundle as filed - verify standing, currency and proposition of each authority against the official reports before relying on it; provide copies to the court and the other parties as directed; number and order must mirror the ECCMIS upload.'),
 ('submissions-judicial-review-public-acquisition',
  'Written submissions (judicial review - certiorari and prohibition of land-acquisition clearance)',
  'Applicants’ submissions in a judicial review miscellaneous cause (Administrators of the estate v the Attorney General): certiorari, prohibition, declarations, remittal and a permanent injunction in respect of the Attorney General’s clearance (as filed: reference and direction to the Accounting Officer to proceed with the Land Sale and Purchase Agreement; UGX 189,000,000,000/= consideration as filed): wrong provisions cured (sections 33/36 to 37/40 Judicature Act; Article 126(2)(e); Millennium Tiles as filed); Wednesbury grounds - illegality, irrationality, procedural impropriety (Dr Lam-Lagoro James v Muni University as filed); the grounds are disjunctive (Balondemu as filed); ultra vires, abuse of power, dictation; Article 119(3), Article 128(3), Article 8A; legitimate expectation; reliefs sought. Authorities recorded as filed - verify. Applicant-drawn; not court-issued.',
  'Written submissions template only. Not legal advice; every citation is recorded as filed (Millennium Tiles Misc. App. 472 of 2024; Dr Lam-Lagoro James v Muni University [2017] UGHCCD 85; Balondemu [2016] UGHCCD 109; Wednesbury [1947] 2 All ER 680) and must be verified against the official reports for standing, currency and proposition before citing; the consideration figure and clearance reference are as filed and must be re-verified against the impugned letter; the submissions must rest on the annexures, not extraneous matters.'),
 ('notice-of-motion-adolescent-srh-consent',
  'Notice of motion (enforcement of fundamental rights - adolescent sexual and reproductive health services)',
  'Two non-profit public-interest organisations apply under Article 50 of the Constitution (1995 as amended), sections 3(1) and 4(1)(a) of the Human Rights (Enforcement) Act, Cap. 12 (as filed), section 98 CPA and Rule 7(1) of the Judicature (Fundamental Rights and Freedoms) (Enforcement Procedure) Rules, 2019 for declarations that the mandatory requirement for parental consent to sexual and reproductive health services for emancipated and mature adolescents infringes the right to access health services (Articles 8A, 34(3), 45; Objective XIV(b)), the right to respect for human dignity (Articles 24 and 44(a)) and privacy (section 4(1)(g) Children Act, Cap. 62 as filed); and an order directing the Ministry of Health to formulate and disseminate guidelines; each party bears its own costs. Applicant-drawn; not court-issued.',
  'Notice of motion template only. Not legal advice and not a filed document; verify the enabling provisions and Cap. and rule numbering as filed (Human Rights (Enforcement) Act, Cap. 12; Enforcement Procedure Rules 2019; Children Act, Cap. 62), the classifications (mature 15-19; emancipated), the two applicants’ standing and incorporation annexures, and the current rules before filing; the affidavits must evidence each ground; do not overstate relief - costs each own is a deliberate public-interest stance.'),
 ('witness-statement-estate-land-fraud',
  'Witness statement (administrator of estate - fraudulent transfer of estate land)',
  'Administrator of an estate deposes as plaintiff in a land suit: grant of letters of administration (Administration Cause as filed); search of the suit land showing transfer into the name of the 2nd defendant and a minor while the deceased was in intensive care; two sale agreements dated years apart with anomalies (balance paid three years before purchase; equitable vs legal interest; vendor not registered proprietor; forged signature per the witness’s known specimens); fraudulent registration to be proved at trial; statement to be admitted into the record. Plaintiff-drawn; not court-issued.',
  'Witness statement template only. Not legal advice and not a filed document; verify the grant reference, the land description and acreage against the title search, the two agreements and the transfer forms (signature-comparison must rest on adduced evidence, not assertion), and the intensive-care chronology against the hospital records before filing; the statement is testimony - number paragraphs and anchor every fact to an annexure.'),
 ('witness-statement-land-trespass-mediation',
  'Witness statement (plaintiff - rival claims; criminal conviction; land bought 1997)',
  'Plaintiff deposes in a land dispute (chief magistrate’s court): suit land bought around February 1997 (approximately 11 decimals as filed); about 18 years’ uninterrupted possession until 2014; rival claim in 2014 (police referral); earlier suit by a third party withdrawn by consent (ownership acknowledged); government-office complaints; Physical Planner’s finding (no road reserve; no blockage); member of the rival group prosecuted and convicted of threatening violence (conviction recorded as filed); SD reference; subsequent trespass and destruction; untold mental anguish; statement to close. Source document headed as a mediation summary as filed - re-head only if the court so directs. Plaintiff-drawn; not court-issued.',
  'Witness statement template only. Not legal advice and not a filed document; verify the purchase date and parcel size against the purchase records, the consent withdrawal, the Planner’s findings, the SD reference and the conviction judgment; criminal guilt is not re-litigated - refer to the conviction as filed without argument; re-head the document only as the court directs; anchor every fact to the trial bundle.'),
]

slugs = [s for s, _, _, _ in NEW]
errors = []

imports_block = '\n'.join(f'from . import worked_{slug.replace("-", "_")}' for slug in slugs)
anchor = 'from . import worked_notice_of_motion_third_party_bank_disclosure\n'
if anchor not in src:
    raise SystemExit('import anchor not found')
src = src.replace(anchor, anchor + imports_block + '\n', 1)

slug_tail = " 'notice-of-motion-third-party-bank-disclosure']"
if slug_tail not in src:
    raise SystemExit('slug tail not found')
new_tail = (" 'notice-of-motion-third-party-bank-disclosure',\n"
            " 'notice-of-motion-extract-summary-suit-summons', 'summary-plaint-study-leave-bonding-refund',\n"
            " 'election-petition-strike-out-submissions-no-jurisdiction', 'affidavit-in-rejoinder-election-petition-service',\n"
            " 'application-add-parties-land-sale', 'company-single-director-meeting', 'company-single-member-meeting',\n"
            " 'reply-to-counterclaim-loan-mukono', 'reply-to-counterclaim-land-amalgamation',\n"
            " 'notice-of-motion-mobile-money-wrong-number', 'application-leave-to-defend-summary-suit',\n"
            " 'notice-of-motion-mobile-money-fraud-release', 'opposition-stay-execution-power-of-attorney',\n"
            " 'affidavit-in-rejoinder-ex-parte-land-estate', 'affidavit-in-rejoinder-election-petition-late-affidavits',\n"
            " 'written-submissions-election-petition-no-cause', 'affidavit-in-reply-workmens-compensation-third-party',\n"
            " 'index-of-authorities-judicial-review-public-acquisition', 'submissions-judicial-review-public-acquisition',\n"
            " 'notice-of-motion-adolescent-srh-consent', 'witness-statement-estate-land-fraud',\n"
            " 'witness-statement-land-trespass-mediation']")
src = src.replace(slug_tail, new_tail, 1)

# SECTIONS entries: insert before WORKED_FORMAT_SAFETY = {
sections_block = ''.join(f"    '{slug}': worked_{slug.replace('-', '_')}.SECTIONS,\n" for slug in slugs)
marker = 'WORKED_FORMAT_SAFETY = {\n'
if marker not in src:
    raise SystemExit('SECTIONS marker not found')
src = src.replace(marker, sections_block + marker, 1)

# SAFETY entries: insert before WORKED_FORMAT_TEMPLATES = {
safety_block = ''.join(f"    '{slug}': '{safety}',\n" for slug, _, _, safety in NEW)
marker = 'WORKED_FORMAT_TEMPLATES = {\n'
if marker not in src:
    raise SystemExit('SAFETY marker not found')
src = src.replace(marker, safety_block + marker, 1)

# TEMPLATES entries: insert before the final closing brace of the file
fields_map = {}
import importlib
import sys
sys.path.insert(0, str(ROOT))
pat = re.compile(r'\{\{([^{}]+)\}\}')
for slug in slugs:
    mod = importlib.import_module(f'civil_pleadings.worked_{slug.replace("-", "_")}')
    fields_map[slug] = list(dict.fromkeys(f for _, text, _ in mod.SECTIONS for f in pat.findall(text)))

def literal_list(items):
    return '[' + ',\n                       '.join(repr(i) for i in items) + ']'

templates_block = ''
for slug, title, description, _ in NEW:
    templates_block += (
        f"    '{slug}': {{\n"
        f"        'title': {title!r},\n"
        f"        'description': {description!r},\n"
        f"        'fields': {literal_list(fields_map[slug])},\n"
        f"    }},\n"
    )
src = src.rstrip('\n')
assert src.endswith('}')
src = src[:-1] + templates_block + '}\n'
path.write_text(src, encoding='utf-8')
print('worked_formats.py updated:', len(slugs), 'slugs')
