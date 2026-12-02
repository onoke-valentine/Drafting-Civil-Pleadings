"""Build a static, document-focused guide site for GitHub Pages."""
import json
import hashlib
import re
import shutil
import sys
from html import escape
from pathlib import Path

import markdown
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root))
from civil_pleadings.examples import example_values
from civil_pleadings.project_funds_defence import EXAMPLE as PROJECT_DEFENCE_EXAMPLE
from civil_pleadings.conditional_offer_defence import EXAMPLE as OFFER_DEFENCE_EXAMPLE
from civil_pleadings.employment_defamation import EXAMPLE as EMPLOYMENT_DEFAMATION_EXAMPLE
from civil_pleadings.utility_dispute import EXAMPLE as UTILITY_DISPUTE_EXAMPLE
from civil_pleadings.land_witness_example import LAND_WITNESS_WORKED
from civil_pleadings.land_witness_variants import NEIGHBOUR, COMMUNITY
from civil_pleadings.chattel_templates import SUMMONS_EXAMPLE, AFFIDAVIT_EXAMPLE
from civil_pleadings.family_source import PLAINT_EXAMPLE, EVIDENCE_EXAMPLE
from civil_pleadings.disability_source import EXAMPLE as DISABILITY_EXAMPLE
from civil_pleadings.vehicle_dispute import DEFENCE_EXAMPLE, REPLY_EXAMPLE, EVIDENCE_EXAMPLE as VEHICLE_EVIDENCE_EXAMPLE
from civil_pleadings.loan_dispute import EXAMPLE as LOAN_EXAMPLE
from civil_pleadings.wrongful_arrest import EXAMPLE as ARREST_EXAMPLE
from civil_pleadings.land_sale import EXAMPLE as LAND_SALE_EXAMPLE
from civil_pleadings.park_eviction import EXAMPLE as PARK_EXAMPLE
from civil_pleadings.estate_account import EXAMPLE as ESTATE_ACCOUNT_EXAMPLE
from civil_pleadings.property_rates import EXAMPLE as RATES_EXAMPLE
from civil_pleadings.batch_plaints import DATA as BATCH_PLAINTS
from civil_pleadings.templates import PATTERN
source = root / 'docs'
target = root / '_site'
if target.exists():
    shutil.rmtree(target)
target.mkdir()
shutil.copytree(source / 'templates', target / 'templates')
shutil.copytree(source / 'assets', target / 'assets')
records = {p.stem: json.loads(p.read_text(encoding='utf-8')) for p in sorted((source / 'templates').glob('*.json'))}
CSS_VERSION = hashlib.sha256((source / 'assets' / 'site.css').read_bytes()).hexdigest()[:12]
BANNER_VERSION = hashlib.sha256((source / 'assets' / 'legal-header.jpg').read_bytes()).hexdigest()[:12]
SOURCE = 'https://judiciary.go.ug/files/downloads/Civil%20Proceedings.pdf'
REPO = 'https://github.com/onoke-valentine/Drafting-Civil-Pleadings'
GROUPS = [
    ('Before filing', ['notice-intention-to-sue']),
    ('Starting a civil suit', ['plaint', 'plaint-evidence', 'summons-defence', 'summary-plaint', 'verifying-affidavit', 'summary-evidence', 'summary-summons', 'originating-summons']),
    ('Vehicle purchase disputes', ['vehicle-dispute-defence', 'vehicle-dispute-reply', 'vehicle-dispute-evidence']),
    ('Utility disputes', ['utility-billing-detention-plaint']),
    ('Project management disputes', ['project-funds-mismanagement-defence']),
    ('Employment offer disputes', ['conditional-offer-employment-defence']),
    ('Defamation disputes', ['employment-reference-defamation-plaint']),
    ('Compensation claims', ['disability-compensation-plaint', 'wrongful-arrest-plaint']),
    ('Further commercial and property disputes', ['mistaken-transfer-plaint', 'title-processing-plaint', 'truck-hire-guarantee-plaint', 'dishonoured-cheque-summary-plaint', 'coerced-vehicle-transfer-plaint']),
    ('Commercial and banking disputes', ['vehicle-sale-fraud-plaint', 'construction-guarantee-plaint', 'bank-title-negligence-plaint']),
    ('Local authority rates disputes', ['property-rates-recovery-plaint']),
    ('Estate administration disputes', ['estate-bank-account-plaint']),
    ('Business premises disputes', ['taxi-park-eviction-plaint']),
    ('Land sale disputes', ['land-sale-specific-performance']),
    ('Property investment disputes', ['family-investment-plaint', 'family-investment-evidence']),
    ('Banking and securities', ['chattel-originating-summons', 'chattel-supporting-affidavit', 'loan-dispute-plaint']),
    ('Responding and preparing for hearing', ['defence', 'defence-evidence', 'hearing-notice']),
    ('Witness statements', ['land-witness-statement', 'land-neighbour-witness', 'land-community-witness']),
    ('Service of court process', ['affidavit-service', 'substituted-service-motion', 'failed-service-affidavit']),
    ('Applications and supporting affidavits', ['leave-defend-motion', 'leave-defend-affidavit', 'default-judgment', 'set-aside-motion', 'set-aside-affidavit', 'reinstatement-motion', 'reinstatement-affidavit']),
]
assert {s for _, group in GROUPS for s in group} == set(records)


def layout(title, body, prefix=''):
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="description" content="Illustrated drafting guides for Uganda civil proceedings."><title>{escape(title)} | Civil Pleadings Guide</title><link rel="stylesheet" href="{prefix}assets/site.css?v={CSS_VERSION}"></head><body><a class="skip" href="#content">Skip to content</a><header class="topbar"><div class="top-inner"><a class="brand" href="{prefix}index.html"><span class="brand-mark" aria-hidden="true">§</span><span><strong>CIVIL PLEADINGS</strong><small>Uganda drafting guide</small></span></a><nav class="topnav" aria-label="Main navigation"><a href="{prefix}index.html#guides">Explore guides</a><a href="{REPO}">For developers</a><a class="source" href="{SOURCE}">View source PDF ↗</a></nav></div></header><div class="illustrated-header" aria-hidden="true"><img src="{prefix}assets/legal-header.jpg?v={BANNER_VERSION}" alt="" width="1568" height="272"></div><main id="content">{body}</main><div class="shell"><footer class="footer"><span>Educational drafting support. Verify all law and court requirements.</span><span><a href="{SOURCE}">Judiciary source</a> &nbsp; · &nbsp; <a href="{REPO}">GitHub repository</a></span></footer></div></body></html>'''


art = '''<svg viewBox="0 0 500 260" role="img" aria-label="Line illustration of legal documents and scales"><circle cx="285" cy="130" r="115" fill="#f2f6fb"/><circle cx="283" cy="130" r="86" fill="none" stroke="#d4e2f0" stroke-width="1"/><path d="M65 212h370" stroke="#c7d9ea"/><rect x="101" y="49" width="171" height="158" rx="2" fill="#fff" stroke="#9bb7d2"/><rect x="112" y="39" width="171" height="158" rx="2" fill="#fff" stroke="#799dbf"/><path d="M139 72h76M139 90h115M139 102h115M139 114h92M139 142h115M139 154h101M139 166h73" stroke="#d1e0ee" stroke-width="2"/><path d="M229 69h24M229 76h24" stroke="#7397bc" stroke-width="2"/><path d="M356 62v126m-45-82 45-17 45 17m-45-17V74m-10-12h20m-49 44-19 43h38zm78 0-19 43h38zM330 195h52m-41-7h30" fill="none" stroke="#628db3" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><circle cx="356" cy="67" r="5" fill="#467db0"/><path d="M73 89h15M80 82v15M420 54h14M427 47v14M424 185h9M428.5 180v10" stroke="#729ec5"/></svg>'''


def home():
    categories = []
    count = 0
    for heading, slugs in GROUPS:
        cards = []
        for slug in slugs:
            count += 1
            item = records[slug]
            cards.append(f'''<a class="card" href="guides/{slug}.html" data-search="{escape((item['title'] + ' ' + item['purpose']).lower(), quote=True)}"><div class="card-top"><span class="card-icon" aria-hidden="true">▤</span><span>{count:02}</span></div><h4>{escape(item['title'])}</h4><p>{escape(item['purpose'])}</p><span class="card-bottom">VIEW GUIDE &nbsp; ↗</span></a>''')
        categories.append(f'<section class="guide-group"><div class="category"><h3>{escape(heading)}</h3></div><div class="grid">{"".join(cards)}</div></section>')
    return f'''<div class="shell"><section class="hero"><div class="hero-copy"><span class="eyebrow">A practical resource for civil proceedings</span><h1>Clearer drafting starts<br>with a good guide.</h1><p>Explore illustrated civil pleading formats, understand what belongs in each paragraph, and build a more confident first draft.</p></div><div class="hero-art">{art}</div></section><section id="guides"><div class="section-head"><div><span class="eyebrow">The drafting library</span><h2>Find a document guide</h2><p>{len(records)} formats, from the first notice to post-judgment applications.</p></div><label><span class="skip">Search guides</span><input class="search" id="search" type="search" placeholder="Search documents..." aria-label="Search document guides"></label></div><p id="empty" class="empty" role="status">No guides match your search. Try another term.</p>{''.join(categories)}</section><aside class="notice"><strong>A note before you begin.</strong> These illustrations are educational drafting aids, not legal advice or court-approved forms. Verify current Ugandan law, procedure, deadlines and court requirements with a qualified lawyer.</aside></div><script>const input=document.querySelector('#search');input.addEventListener('input',()=>{{const q=input.value.trim().toLowerCase();let count=0;document.querySelectorAll('.guide-group').forEach(group=>{{let n=0;group.querySelectorAll('.card').forEach(card=>{{const show=card.dataset.search.includes(q);card.hidden=!show;if(show){{n++;count++}}}});group.hidden=!n}});document.querySelector('#empty').style.display=count?'none':'block'}});</script>'''


def section_html(text, heading):
    match = re.search(r'^## ' + re.escape(heading) + r'\s*\n(.*?)(?=^## |\Z)', text, re.M | re.S)
    return markdown.markdown(match.group(1).strip()) if match else ''


def draft_text(text):
    # Escape before adding markup so data cannot inject HTML.
    return re.sub(r'\{\{([^{}]+)\}\}', lambda m: '<span class="placeholder">[' + escape(m.group(1)) + ']</span>', escape(text))


def example_text(text, values):
    # Only replace known fields once. Official execution remains uncompleted.
    filled = PATTERN.sub(lambda match: values.get(match.group(1), match.group(0)), text)
    filled = re.sub(r'\n\n\[(?:Set out|Address|Number|List|Identify).*?\]', '', filled)
    return escape(filled)


def make_pdf(slug, item):
    """Build a real, printable blank template rather than an official form."""
    output = target / 'pdf' / (slug + '.pdf')
    doc = SimpleDocTemplate(str(output), pagesize=A4, rightMargin=24*mm,
                            leftMargin=24*mm, topMargin=20*mm, bottomMargin=20*mm,
                            title=item['title'] + ' - illustrative template')
    style = ParagraphStyle('document', fontName='Times-Roman', fontSize=11, leading=16, spaceAfter=10)
    centre = ParagraphStyle('caption', parent=style, alignment=TA_CENTER, fontName='Times-Bold')
    warning = ParagraphStyle('warning', fontName='Helvetica', fontSize=8, leading=11, textColor=colors.HexColor('#444444'), spaceAfter=18)
    story = [Paragraph('ILLUSTRATIVE TEMPLATE ONLY. NOT AN OFFICIAL COURT FORM OR A COMPLETED DOCUMENT. Verify current law, requirements and facts before use.', warning)]
    for section in item['sections']:
        text = PATTERN.sub(lambda m: '[' + m.group(1) + ']', section['text'])
        # Paragraph provides wrapped, selectable text and respects deliberate line breaks.
        story.append(Paragraph(escape(text).replace('\n', '<br/>'), centre if section['heading'] == 'Caption' else style))
        story.append(Spacer(1, 2*mm))
    doc.build(story)


def guide(slug, item):
    text = (source / 'guides' / (slug + '.md')).read_text(encoding='utf-8')
    paper, notes, example = [], [], []
    values = example_values(slug)
    for idx, sec in enumerate(item['sections'], 1):
        paper.append(f'<div class="draft-section {"caption" if sec["heading"] == "Caption" else ""}"><a class="marker" href="#note-{idx}" aria-label="Read note {idx}">{idx}</a>{draft_text(sec["text"])}</div>')
        example.append(f'<div class="draft-section {"caption" if sec["heading"] == "Caption" else ""}">{example_text(sec["text"], values)}</div>')
        fields = ', '.join('[' + f + ']' for f in sec['fields'])
        notes.append(f'<div class="note" id="note-{idx}"><span class="note-num">{idx}</span><div><strong>{escape(sec["heading"])}</strong><p>{escape(sec["instruction"])}</p><small>↳ {escape(fields)}</small></div></div>')
    if slug == 'project-funds-mismanagement-defence':
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in PROJECT_DEFENCE_EXAMPLE]
    if slug == 'conditional-offer-employment-defence':
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in OFFER_DEFENCE_EXAMPLE]
    if slug in {'employment-reference-defamation-plaint', 'utility-billing-detention-plaint'}:
        variant = EMPLOYMENT_DEFAMATION_EXAMPLE if slug == 'employment-reference-defamation-plaint' else UTILITY_DISPUTE_EXAMPLE
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in variant]
    if slug == 'land-witness-statement':
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in LAND_WITNESS_WORKED]
    if slug in {'land-neighbour-witness', 'land-community-witness'}:
        variant = NEIGHBOUR if slug == 'land-neighbour-witness' else COMMUNITY
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in variant]
    if slug in {'chattel-originating-summons', 'chattel-supporting-affidavit'}:
        variant = SUMMONS_EXAMPLE if slug == 'chattel-originating-summons' else AFFIDAVIT_EXAMPLE
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in variant]
    if slug in {'family-investment-plaint', 'family-investment-evidence'}:
        variant = PLAINT_EXAMPLE if slug == 'family-investment-plaint' else EVIDENCE_EXAMPLE
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in variant]
    if slug == 'disability-compensation-plaint':
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in DISABILITY_EXAMPLE]
    if slug in {'vehicle-dispute-defence', 'vehicle-dispute-reply'}:
        variant = DEFENCE_EXAMPLE if slug == 'vehicle-dispute-defence' else REPLY_EXAMPLE
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in variant]
    if slug == 'loan-dispute-plaint':
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in LOAN_EXAMPLE]
    if slug == 'vehicle-dispute-evidence':
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in VEHICLE_EVIDENCE_EXAMPLE]
    if slug == 'wrongful-arrest-plaint':
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in ARREST_EXAMPLE]
    if slug == 'land-sale-specific-performance':
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in LAND_SALE_EXAMPLE]
    if slug == 'taxi-park-eviction-plaint':
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in PARK_EXAMPLE]
    if slug == 'estate-bank-account-plaint':
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in ESTATE_ACCOUNT_EXAMPLE]
    if slug == 'property-rates-recovery-plaint':
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in RATES_EXAMPLE]
    if slug in BATCH_PLAINTS:
        example = [f'<div class="draft-section {"caption" if heading == "Caption" else ""}">{escape(text)}</div>' for heading, text in BATCH_PLAINTS[slug]['example']]
    source_note = 'Adapted from an anonymised scanned witness statement. Names and direct identifiers are masked; OCR numbering requires verification.' if slug in {'land-witness-statement', 'land-neighbour-witness', 'land-community-witness'} else 'Adapted from the Judiciary examples, not an exact or official form.'
    source_resource = '<span class="source-private">Private source not published</span>' if slug in {'land-witness-statement', 'land-neighbour-witness', 'land-community-witness'} else f'<a href="{SOURCE}">Judiciary source PDF ↗</a>'
    example_note = 'Names, organisations and places are masked. The source OCR had conflicting numbering and out-of-order text, so this is a reorganised example, not a verified transcription. Relationships, dates and other details may still allow identification.' if slug in {'land-witness-statement', 'land-neighbour-witness', 'land-community-witness'} else 'Names and facts in this example are invented. Applicable law, deadlines and procedural eligibility require legal review. Court issuance, signatures and oaths must be completed by the proper person.'
    if slug in {'chattel-originating-summons', 'chattel-supporting-affidavit'}:
        source_note = 'Adapted from a private OCR source. Identifiers are masked and the annexure pages are not reproduced.'
        source_resource = '<span class="source-private">Private source not published</span>'
        example_note = 'Names, addresses and vehicle identifiers are masked. Dates and financial details may still identify the case. OCR figures and dates are inconsistent and must be checked against the private original. The annexures are not published.'
    if slug in {'family-investment-plaint', 'family-investment-evidence'}:
        source_note = 'Adapted from a private OCR source. Identifiers are masked and supporting records are not reproduced.'
        source_resource = '<span class="source-private">Private source not published</span>'
        example_note = 'Names and locations are masked, but financial and relationship details may still identify the case. OCR ordering and annexure labels need verification against the original. Attachments are not published.'
    if slug == 'project-funds-mismanagement-defence':
        source_note = 'Adapted from a private OCR-extracted defence; the original and project records are not published.'
        source_resource = '<span class="source-private">Private source not published</span>'
        example_note = 'Names and direct identifiers are masked, but retained amounts and facts may identify the matter. This is one party’s account, not findings. The plaint and audits were not reviewed; verify OCR, evidence and current law. Any references to attachments are illustrative; no annexures are included.'
    if slug == 'conditional-offer-employment-defence':
        source_note = 'Adapted from a private OCR-extracted defence; direct identifiers and private records are withheld.'
        source_resource = '<span class="source-private">Private source not published</span>'
        example_note = 'Names and direct identifiers are masked, but retained facts may identify the case. This is one party’s position, not a finding; the plaint was not reviewed. Check original documents, OCR, applicable law and annexure references. Medical details and references are not published; no annexures are included, despite the pleading wording.'
    if slug == 'utility-billing-detention-plaint':
        source_note = 'Structure informed by a private OCR plaint; original documents are not published.'
        source_resource = '<span class="source-private">Private source not published</span>'
        example_note = 'Names and locations are masked, but retained facts and amounts may identify the case. Allegations are not findings. Check OCR, bills, exact words, damages, jurisdiction and applicable law. Source documents are private.'
    if slug == 'employment-reference-defamation-plaint':
        source_note = 'Structure informed by a private OCR plaint; original documents are not published.'
        source_resource = '<span class="source-private">Private source not published</span>'
        example_note = 'Names and identifiers are masked, but retained facts and amounts may identify the case. Allegations are not findings; words are summarised, not quoted. The listed components total UGX 127,260,000, not the pleaded UGX 136,260,000; verify the source, calculation and annexure labels. Source documents and annexures are not included, despite the pleading wording.'
    if slug == 'disability-compensation-plaint':
        source_note = 'Adapted from a private OCR source. Identifying and sensitive details are withheld; supporting records are not reproduced.'
        source_resource = '<span class="source-private">Private source not published</span>'
        example_note = 'Names, dates, amounts and individual medical details are withheld. This is a condensed illustration, not a verified transcript. OCR text, annexure labels and the legal effect of the timing of the claim require checking against the private original and current law. Annexures are not included despite the pleading wording. Even masked facts may allow identification.'
    if slug in {'vehicle-dispute-defence', 'vehicle-dispute-reply'}:
        source_note = 'Adapted from a private OCR source. Identifiers are masked and receipts are not reproduced.'
        source_resource = '<span class="source-private">Private source not published</span>'
        example_note = 'Names, addresses and vehicle identifiers are masked, but retained transaction details may still identify the case. The pleadings contain opposing allegations, not findings. The source has inconsistent references to the plaint and the defence, and OCR ordering requires verification against the originals.'
    if slug == 'loan-dispute-plaint':
        source_note = 'Adapted from a private OCR source. Identifiers are masked and underlying records are not reproduced.'
        source_resource = '<span class="source-private">Private source not published</span>'
        example_note = 'Names and property identifiers are masked, but retained financial details may still identify the case. The source prayer states that the bank owes the borrower a sum, although its account allegations suggest a different meaning. Verify the original, interest, calculations and annexure labels. Allegations are not findings.'
    if slug == 'vehicle-dispute-evidence':
        source_note = 'Adapted from a private OCR source. Identifiers are masked and underlying records are not reproduced.'
        source_resource = '<span class="source-private">Private source not published</span>'
        example_note = 'Names, addresses and vehicle identifiers are masked. Disputed allegations are not findings. Check the OCR and authorities against the original and current law.'
    if slug == 'wrongful-arrest-plaint':
        source_note = 'Adapted from a private OCR source. Identifying details are withheld and the underlying records are not reproduced.'
        source_resource = '<span class="source-private">Private source not published</span>'
        example_note = 'Names, account and direct identifiers are masked, but retained facts may still identify the case. Allegations are not findings. The source uses inconsistent amounts and an unclear label for the later resignation letter. Verify the original, figures and annexure labels. Annexures are not reproduced.'
    if slug == 'land-sale-specific-performance':
        source_note = 'Adapted from a private OCR source. Identifiers are masked and underlying records are not reproduced.'
        source_resource = '<span class="source-private">Private source not published</span>'
        example_note = 'Names and property identifiers are masked, but retained financial and transaction details may still identify the case. The example contains allegations, not findings. The mortgage payment figure is unclear in the OCR. Verify the original, the title and mortgage status, and annexure labels. Annexures are not reproduced.'
    if slug == 'taxi-park-eviction-plaint':
        source_note = 'Adapted from a private OCR source. Identifiers are masked and underlying records are not reproduced.'
        source_resource = '<span class="source-private">Private source not published</span>'
        example_note = 'Names and locations are masked, but retained financial and factual details may still identify the matter. The account contains allegations, not findings. Special damages require particulars and proof; check the source ordering and annexure labels. Annexures are not reproduced.'
    if slug == 'estate-bank-account-plaint':
        source_note = 'Adapted from a private OCR source. Identifiers and underlying records are not reproduced.'
        source_resource = '<span class="source-private">Private source not published</span>'
        example_note = 'Names and account identifiers are masked, but retained facts may still identify the matter. The example contains allegations, not findings. The email date, grant, payment and annexure references must be verified against the original. Annexures are not reproduced.'
    if slug == 'property-rates-recovery-plaint':
        source_note = 'Adapted from a private OCR source. Identifiers and underlying records are not reproduced.'
        source_resource = '<span class="source-private">Private source not published</span>'
        example_note = 'The account contains allegations, not findings. The pleaded annual figure and rateable value do not reconcile; the statement and demand also differ from the claim. Verify the original, calculations, law and annexure labels. Retained facts may still identify the matter. Annexures are not reproduced.'
    if slug in BATCH_PLAINTS:
        source_note = 'Adapted from a private OCR source. Identifiers and underlying records are not reproduced.'
        source_resource = '<span class="source-private">Private source not published</span>'
        example_note = BATCH_PLAINTS[slug]['warning'] + ' Allegations are not findings; retained facts may still identify the matter. Referenced annexures are not included in the illustration.'
    return f'''<div class="shell guide-layout"><aside class="sidebar"><div class="sidebar-inner"><p class="label">In this guide</p><a href="#overview">Overview</a><a class="active" href="#draft">Document illustration</a><a href="#worked-example">Worked example</a><a href="#directions">Drafting directions</a><a href="#checklist">Working checklist</a><a href="#review">Final review</a><hr><p class="label">Resources</p><a href="../index.html#guides">← All document guides</a><a href="../pdf/{slug}.pdf" download>Download PDF template ↓</a><a href="../templates/{slug}.json">RAG JSON template ↗</a>{source_resource}</div></aside><article class="guide-main"><div class="breadcrumb"><a href="../index.html">Home</a> &nbsp; / &nbsp; <a href="../index.html#guides">Document guides</a> &nbsp; / &nbsp; {escape(item['title'])}</div><header class="guide-hero" id="overview"><span class="eyebrow">Document drafting guide</span><h1>{escape(item['title'])}</h1><p>{escape(item['purpose'])}</p><div class="guide-actions"><a class="btn primary" href="#draft">View illustrated draft ↓</a><a class="btn" href="../pdf/{slug}.pdf" download>Download PDF template ↓</a></div></header><section id="draft"><div class="preview-intro"><div><span class="eyebrow">A closer look</span><h2 class="guide-section-title">Document illustration</h2><p>{source_note} Follow the numbered markers to see what belongs in each part.</p></div><span class="preview-badge">Illustrative draft only</span></div><div class="workspace"><div class="paper" aria-label="Illustrative document draft"><div class="paper-label">Illustrative document · not for filing</div>{''.join(paper)}</div><aside class="notes" aria-label="Drafting annotations"><h3>Drafting notes</h3><p>Match each number to the document. Bracketed text identifies information to fill in.</p>{''.join(notes)}</aside></div></section><section id="worked-example"><div class="preview-intro"><div><span class="eyebrow">See it in context</span><h2 class="guide-section-title">Worked example</h2><p>See how a complete draft may read, alongside the annotated structure above.</p></div><span class="preview-badge">Worked example</span></div><div class="workspace example-workspace"><div class="paper" aria-label="Worked document"><div class="paper-label">Worked example</div>{''.join(example)}</div><aside class="notes"><h3>About this example</h3><p>{example_note}</p><p>Compare each paragraph with the numbered drafting notes above, then return to the blank PDF template.</p><a class="btn" href="../pdf/{slug}.pdf" download>Download PDF template ↓</a></aside></div></section><div class="guide-bottom"><section class="info-card" id="directions"><h2>Drafting directions</h2>{section_html(text, 'Drafting directions')}</section><section class="info-card" id="checklist"><h2>Working checklist</h2>{section_html(text, 'Working checklist')}</section><section class="info-card full" id="review"><h2>Before filing or service</h2>{section_html(text, 'Review before filing or service')}<p><strong>Important:</strong> This illustration is not an approved form or legal advice. Check current Ugandan law, court practice and all facts with a qualified lawyer. Court-issued documents and sworn statements require proper execution.</p></section></div></article></div>'''

(target / 'index.html').write_text(layout('Home', home()), encoding='utf-8')
(target / 'guides').mkdir()
(target / 'pdf').mkdir()
for slug, item in records.items():
    make_pdf(slug, item)
    (target / 'guides' / (slug + '.html')).write_text(layout(item['title'], guide(slug, item), '../'), encoding='utf-8')
