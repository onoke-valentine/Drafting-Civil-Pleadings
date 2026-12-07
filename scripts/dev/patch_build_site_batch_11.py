from pathlib import Path

path = Path('scripts/build_site.py')
src = path.read_text(encoding='utf-8')

subs = [
 ("('Judicial review and human rights proceedings', ['judicial-review-notice-motion', 'human-rights-enforcement-motion']),",
  "('Judicial review and human rights proceedings', ['judicial-review-notice-motion', 'human-rights-enforcement-motion', 'submissions-judicial-review-public-acquisition', 'index-of-authorities-judicial-review-public-acquisition', 'notice-of-motion-adolescent-srh-consent']),"),
 ("'plaint-parking-access-control', 'specially-endorsed-plaint',",
  "'plaint-parking-access-control', 'summary-plaint-study-leave-bonding-refund', 'specially-endorsed-plaint',"),
 ("'written-submissions-temporary-injunction-land', 'submissions-in-reply',",
  "'written-submissions-temporary-injunction-land', 'opposition-stay-execution-power-of-attorney', 'election-petition-strike-out-submissions-no-jurisdiction', 'written-submissions-election-petition-no-cause', 'submissions-in-reply',"),
 ("'reply-to-counterclaim', 'counterclaim',",
  "'reply-to-counterclaim', 'reply-to-counterclaim-loan-mukono', 'reply-to-counterclaim-land-amalgamation', 'counterclaim',"),
 ("('Witness statements', ['witness-statement-civil', 'witness-statement-negligence-retail', 'witness-statement-investigating-officer', 'witness-statement-defamation-clinic']),",
  "('Witness statements', ['witness-statement-civil', 'witness-statement-negligence-retail', 'witness-statement-investigating-officer', 'witness-statement-defamation-clinic', 'witness-statement-estate-land-fraud', 'witness-statement-land-trespass-mediation']),"),
 ("'notice-of-motion-third-party-bank-disclosure', 'chamber-summons-injunction-swearing-in']),",
  "'notice-of-motion-third-party-bank-disclosure', 'chamber-summons-injunction-swearing-in', 'notice-of-motion-extract-summary-suit-summons', 'application-add-parties-land-sale', 'company-single-director-meeting', 'company-single-member-meeting', 'notice-of-motion-mobile-money-wrong-number', 'application-leave-to-defend-summary-suit', 'notice-of-motion-mobile-money-fraud-release', 'affidavit-in-rejoinder-ex-parte-land-estate', 'affidavit-in-reply-workmens-compensation-third-party', 'affidavit-in-rejoinder-election-petition-service', 'affidavit-in-rejoinder-election-petition-late-affidavits']),"),
]

for old, new in subs:
    if src.count(old) != 1:
        raise SystemExit(f'anchor not unique/found ({src.count(old)}): {old[:70]}')
    src = src.replace(old, new, 1)

path.write_text(src, encoding='utf-8')
print('build_site.py patched')
