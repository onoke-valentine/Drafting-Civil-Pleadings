from pathlib import Path

path = Path('docs/index.md')
src = path.read_text(encoding='utf-8')

insertions = [
 # (anchor_line, entries to insert AFTER it)
 ("- [Petition (worked format)](guides/petition-civil.md) | Petition commencing special proceedings.\n",
  ["- [Plaint under summary procedure (recover bonded study-leave emoluments)](guides/summary-plaint-study-leave-bonding-refund.md) | Public university vs former assistant lecturer; study-leave bond breached; emoluments as money had and received (UGX 493,569,378/= as filed); Order 36 r.1 CPR; s.98 CPA; verifying affidavit."]),
 ("- [Written submissions (temporary injunction - destruction of evidence; customary inheritance)](guides/written-submissions-temporary-injunction-land.md) | Acholi customary tenure; 57 acres; tobacco band and trees under destruction; Order 41 rule 2 CPR; American Cyanamid; Article 37 Constitution; balance of convenience.\n",
  ["- [Written submissions (opposition to stay of execution - void power of attorney)](guides/opposition-stay-execution-power-of-attorney.md) | Same-day two-jurisdiction PoA; chamber summons instead of notice of motion; wrong law cited as filed; no substantial loss; MacFoy recorded as filed (verify); dismissal or terms."]),
 ("- [Summary of evidence (worked format)](guides/summary-of-evidence-additional.md) | Summary of evidence for case management.\n",
  ["- [Reply to written statement of defence and defence to counterclaim (loan - USD claim)](guides/reply-to-counterclaim-loan-mukono.md) | Guarantee; limitation continuously revived; cheques as security; approbate and reprobate; afterthought diagnosis; conjured-up agent; judgment for USD 160,000/= as filed.",
   "- [Reply to amended defence and defence to counterclaim (land paid for; amalgamation)](guides/reply-to-counterclaim-land-amalgamation.md) | Grant and consent agreement valid; consideration paid and witnessed; bona fide purchaser; amalgamation order; interest; RDC-chaired meeting."]),
 ("- [Witness statement (defamation - clinic operator; recorded utterances and translation)](guides/witness-statement-defamation-clinic.md) | Luganda utterances with English translation; video recording retained; reputational injury and loss of clients pleaded separately.\n",
  ["- [Witness statement (administrator of estate - fraudulent transfer of estate land)](guides/witness-statement-estate-land-fraud.md) | Letters of administration; search revealing transfer during intensive care; two sale agreements with anomalies; forged signature; particulars of fraud.",
   "- [Witness statement (plaintiff - rival claims; threatening-violence conviction)](guides/witness-statement-land-trespass-mediation.md) | Land bought 1997 (~11 decimals); 18 years' possession; consent withdrawal; Planner findings (no road reserve); criminal conviction recorded as filed."]),
 ("- [Affidavit in reply (customary land - bona fide occupants and customary heirship)](guides/affidavit-in-reply-customary-land.md) | 12-year pre-1995 possession; ssamba-man volunteer; coerced thumbprint; sale of 57 decimals.\n",
  ["- [Notice of motion (extract Summary Suit summons; set aside dismissal for non-service; reinstate)](guides/notice-of-motion-extract-summary-suit-summons.md) | Summary suit dismissed for non-service; former counsel’s failure; leave to serve process out of time; leave to extract summons on a summary plaint; costs in the cause; companion summary of evidence.",
   "- [Chamber summons (add necessary parties - land transactions)](guides/application-add-parties-land-sale.md) | Jinja; LRV title ~81 hectares; seller and his company joined as 2nd and 3rd defendants; O.1 r.10(2), O.6 r.19 CPR; s.98 CPA; connected suit; good faith; no prejudice.",
   "- [Chamber summons (permission to hold a single director’s meeting after death of the other director)](guides/company-single-director-meeting.md) | Two-director company; surviving minority; Companies Act Cap.106 ss.138, 284, 291 as filed; URSB registration direction; search report and death certificate annexed.",
   "- [Chamber summons (permission to hold a single member’s meeting after death of the majority shareholder)](guides/company-single-member-meeting.md) | 99/1 split; surviving director diverted rent to personal accounts; Companies Act Cap.106 as filed; URSB direction; search report and death notification annexed.",
   "- [Notice of motion (stay of execution - wrong mobile-money transfer)](guides/notice-of-motion-mobile-money-wrong-number.md) | Wrong-number transfer; operator reversed but re-credited the erroneous number; attachment of mattress and fridge; set-aside pending lis pendens; no source of income.",
   "- [Chamber summons (leave to appear and defend a summary suit)](guides/application-leave-to-defend-summary-suit.md) | WhatsApp service 8 Sept 2026 (unverified as filed); facility documentation varied by the produced loan agreement; good and arguable defence; conditional or unconditional leave; stay of execution.",
   "- [Notice of motion (ex parte) (release of mobile money blocked for suspected fraud)](guides/notice-of-motion-mobile-money-fraud-release.md) | Online investment scheme by respondent’s clients; lines blocked for suspected fraud; UGX 295,000/=; O.52 rr.1-2; s.98 CPA “Cap 71” as filed; ex parte order granting release; all identifiers masked.",
   "- [Affidavit in rejoinder (ex parte judgment - estate beneficiaries rejoin)](guides/affidavit-in-rejoinder-ex-parte-land-estate.md) | Direct beneficiaries suing through a PoA; estate properties pending Land Division interrogation; preliminary objections; fraud; Land Division plaint annexed as A as filed.",
   "- [Affidavit in reply (Workmen’s Compensation - insurer Third Party)](guides/affidavit-in-reply-workmens-compensation-third-party.md) | Policy covers course-of-employment injury; drivers declared UGX 550,000/= gross monthly (as filed); permanent total incapacity computed UGX 41,250,000/= plus UGX 5,000,000/= as assessed."]),
 ("- [Notice of motion for enforcement of fundamental human rights and freedoms](guides/human-rights-enforcement-motion.md)\n",
  ["- [Written submissions (judicial review - certiorari and prohibition of land-acquisition clearance)](guides/submissions-judicial-review-public-acquisition.md) | Administrators of an estate v Attorney General; impugned clearance and Land Sale and Purchase Agreement (UGX 189,000,000,000/= as filed); Wednesbury grounds; Art. 119(3), Art. 128(3); certiorari, prohibition, declarations, remittal, injunction; authorities recorded as filed.",
   "- [Index of authorities (judicial review - public land acquisition clearance)](guides/index-of-authorities-judicial-review-public-acquisition.md) | Ten authorities with page ranges (Millennium Tiles; Wednesbury; Dr Lam-Lagoro James; Balondemu; Kabagambe Asol; Ng Yuen Shiu; CSU; Geraldine Busuulwa Ssali; R v Gray); filed with the submissions on ECCMIS.",
   "- [Notice of motion (enforcement of fundamental rights - adolescent sexual and reproductive health services)](guides/notice-of-motion-adolescent-srh-consent.md) | Article 50 Constitution; Human Rights (Enforcement) Act, Cap.12 (as filed); declarations on mandatory parental consent (Articles 8A, 24, 34(3), 44(a), 45; Objective XIV(b)); s.4(1)(g) Children Act, Cap.62 (as filed); Ministry of Health guidelines order."]),
 ("- [Election petition (local government - declared results challenged)](guides/election-petition-local-government-results.md) | Woman Councillor; declaration forms 503/267 vs declared 740/337; tally alteration; forged signatures; substantial effect; stations withheld.\n",
  ["- [Written submissions (election petition - no jurisdiction: notice never served within time)](guides/election-petition-strike-out-submissions-no-jurisdiction.md) | Notice of presentation never served; Cap.138 seven-day rule as filed; substituted service cannot revive; dismissal by operation of law (O.5 r.1(3) CPR as filed); Rwabuganda and Bitamisi Namuddu recorded as filed (verify).",
   "- [Affidavit in rejoinder (election petition - substituted service of an expired notice)](guides/affidavit-in-rejoinder-election-petition-service.md) | No valid service at the known residence; substituted service is not an enlargement of time; ECCMIS upload is not service; Cap.138 and S.I. 141-2 numbering as filed.",
   "- [Affidavit in rejoinder (election petition - affidavits filed after the answers without leave)](guides/affidavit-in-rejoinder-election-petition-late-affidavits.md) | Impugned affidavits filed post-answers without leave or service; no retrospective regularisation; ECCMIS annexures; strike out and expunge.",
   "- [Written submissions (election petition - no reasonable cause of action; strike-out)](guides/written-submissions-election-petition-no-cause.md) | No particulars; precision of pleadings (Mithilesh Kumar; V.M. Singh, Indian persuasives as filed - verify); Electoral Commission original jurisdiction; amendment without leave; invalid translation certificate (Illiterates Protection Act as filed)."]),
]

count = 0
for anchor, entries in insertions:
    if anchor not in src:
        raise SystemExit(f'anchor not found: {anchor[:80]}')
    src = src.replace(anchor, anchor + '\n'.join(entries) + '\n', 1)
    count += len(entries)

path.write_text(src, encoding='utf-8')
print('index.md links added:', count)
