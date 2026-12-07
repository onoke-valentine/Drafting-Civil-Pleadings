from pathlib import Path

path = Path('civil_pleadings/worked_formats.py')
src = path.read_text(encoding='utf-8')

slugs = ['notice-of-motion-extract-summary-suit-summons','summary-plaint-study-leave-bonding-refund',
 'election-petition-strike-out-submissions-no-jurisdiction','affidavit-in-rejoinder-election-petition-service',
 'application-add-parties-land-sale','company-single-director-meeting','company-single-member-meeting',
 'reply-to-counterclaim-loan-mukono','reply-to-counterclaim-land-amalgamation',
 'notice-of-motion-mobile-money-wrong-number','application-leave-to-defend-summary-suit',
 'notice-of-motion-mobile-money-fraud-release','opposition-stay-execution-power-of-attorney',
 'affidavit-in-rejoinder-ex-parte-land-estate','affidavit-in-rejoinder-election-petition-late-affidavits',
 'written-submissions-election-petition-no-cause','affidavit-in-reply-workmens-compensation-third-party',
 'index-of-authorities-judicial-review-public-acquisition','submissions-judicial-review-public-acquisition',
 'notice-of-motion-adolescent-srh-consent','witness-statement-estate-land-fraud',
 'witness-statement-land-trespass-mediation']

# 1. Extract the misplaced SECTIONS block (lines between the old dict close and WORKED_FORMAT_SAFETY)
sect_lines = [f"    '{slug}': worked_{slug.replace('-', '_')}.SECTIONS,\n" for slug in slugs]
sect_block = ''.join(sect_lines)
assert sect_block in src, 'SECTIONS block not found verbatim'
src = src.replace(sect_block, '', 1)

# Insert SECTIONS lines inside the dict, after the third-party-bank-disclosure entry
sect_anchor = "    'notice-of-motion-third-party-bank-disclosure': worked_notice_of_motion_third_party_bank_disclosure.SECTIONS,\n"
assert sect_anchor in src
src = src.replace(sect_anchor, sect_anchor + sect_block, 1)

# 2. Extract the misplaced SAFETY block (everything between the dict close and WORKED_FORMAT_TEMPLATES)
safety_lines = []
for line in src.splitlines(keepends=True):
    if line.startswith("    '") and "': '" in line and ('notice-of-motion-extract-summary-suit-summons' in line or True):
        pass
# simpler: find the known first/last safety entries and cut between them
start_marker = "    'notice-of-motion-extract-summary-suit-summons': 'Notice of motion template only."
end_marker = "    'witness-statement-land-trespass-mediation': 'Witness statement template only."
start = src.index(start_marker)
end = src.index(end_marker)
end = src.index('\n', end) + 1
safety_block = src[start:end]
src = src[:start] + src[end:]

# Insert SAFETY entries inside the dict, after the third-party-bank-disclosure SAFETY entry
safety_anchor = "    'notice-of-motion-third-party-bank-disclosure': 'Notice of motion template only. Not legal advice and not a filed document; verify the procedural basis (section 98 CPA, section 33 Judicature Act, Order 52 rules 1 and 3 CPR, sections 5 and 6 Evidence Act as cited), the scope (named accounts and fixed period only), the relevance and necessity of the records, and the bank’s designation for service before filing.',\n"
assert safety_anchor in src, 'safety anchor not found'
src = src.replace(safety_anchor, safety_anchor + safety_block, 1)

path.write_text(src, encoding='utf-8')
print('fixed')
