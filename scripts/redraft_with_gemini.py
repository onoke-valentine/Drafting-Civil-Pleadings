#!/usr/bin/env python3
"""AI-redraft an anonymised part-02 pleading with the Gemini API.

One filing at a time, per the standing direction. For every page in
docs/guides/ (the filings moved there from docs/corpus/) that still carries the
machine-normalised OCR body (a fenced
```text block), this script:

1. sends the anonymised text to the Gemini API with a strict instruction;
2. replaces the fenced block with the model's plain-text redraft; and
3. marks the page caption as AI-redrafted.

It never prints, logs or writes the API key. The key is read from the
environment variable GEMINI_API_KEY (or --key-file for a local untracked
file). Nothing is committed by this script; review the diff, then commit.

Usage:
    export GEMINI_API_KEY=...          # do NOT paste this into the repo
    python3 scripts/redraft_with_gemini.py --limit 1          # one filing
    python3 scripts/redraft_with_gemini.py --limit 25 --sleep 2
    python3 scripts/redraft_with_gemini.py --dry-run          # show what would run
    python3 scripts/redraft_with_gemini.py --force            # redo AI-redrafted pages
"""
import argparse
import json
import os
import re
import sys
import time
import urllib.request
import urllib.error

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAGES = ROOT / 'docs' / 'guides'

OLD_NOTE = "_Plain text, normalised from the OCR of the filed document so it can be read as it was filed. Identifiers remain withheld; the facts, chronology, amounts, issues and dates are unchanged. This is a drafting-structure reference, not legal advice._"
NEW_NOTE = "_AI-redrafted from the OCR of the filed document into clean plain text (Gemini). Identifiers remain withheld; the facts, chronology, amounts, issues and dates are unchanged. This is a drafting-structure reference, not legal advice._"

PROMPT = """You are redrafting a court filing from OCR-damaged text into clean, readable plain text.

STRICT RULES:
- Keep every fact, name-token, date, amount and legal reference exactly as it is. Do not invent identifiers, parties, case numbers, dates, statutes, grounds or relief.
- All identifiers in the text are already replaced by bracketed tokens such as [NAME], [CASE-NUMBER], [LAW-FIRM], [PHONE], [ADDRESS], [ACCOUNT-NUMBER], [EMAIL], [SEAL], [PLATE]. Keep them exactly as they are. Never restore, guess or expand them.
- Fix OCR spelling, spacing and line breaks; restore sensible paragraphs, lists and structure (caption, heading, parties, body, prayer, signature/lodgment block).
- Keep illegible or doubtful fragments as [illegible] or with a trailing "(sic)" rather than guessing.
- Do not add a title, summary, footer, explanation or markdown fences. Output ONLY the redrafted document text.
- Provision citations that are present (e.g. Order 6 Rule 30, Cap 23, SI 71-1) are public law and may be kept.

OCR TEXT OF THE FILING:
---
{body}
---"""

fence = re.compile(r'```text\n(.*?)\n```', re.S)

def page_body(text):
    m = fence.search(text)
    return m.group(1) if m else None

def call_gemini(api_key, model, body, timeout=120):
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
    payload = {
        "contents": [{"parts": [{"text": PROMPT.format(body=body)}]}],
        "generationConfig": {"temperature": 0.1, "maxOutputTokens": 8192},
    }
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode('utf-8'),
        headers={'Content-Type': 'application/json', 'x-goog-api-key': api_key},
        method='POST',
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        data = json.loads(resp.read().decode('utf-8'))
    parts = data.get('candidates', [{}])[0].get('content', {}).get('parts', [])
    out = ''.join(p.get('text', '') for p in parts).strip()
    if not out:
        raise RuntimeError(f'empty response: {json.dumps(data)[:300]}')
    return out

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--limit', type=int, default=0, help='stop after N pages (0 = all)')
    ap.add_argument('--model', default='gemini-2.5-flash', help='Gemini model id')
    ap.add_argument('--sleep', type=float, default=1.0, help='seconds to wait between requests')
    ap.add_argument('--dry-run', action='store_true', help='list pages that would be processed and exit')
    ap.add_argument('--force', action='store_true', help='redo pages already marked AI-redrafted')
    ap.add_argument('--key-file', help='read the API key from this local file instead of GEMINI_API_KEY')
    args = ap.parse_args()

    api_key = None
    if not args.dry_run:
        if args.key_file:
            api_key = Path(args.key_file).read_text(encoding='utf-8').strip()
        else:
            api_key = os.environ.get('GEMINI_API_KEY')
        if not api_key:
            sys.exit('Set GEMINI_API_KEY (or pass --key-file). Never commit the key.')

    done = failed = 0
    for page in sorted(PAGES.glob('eccmis-p02-*.md')):
        text = page.read_text(encoding='utf-8')
        already = 'AI-redrafted' in text
        if already and not args.force:
            continue
        body = page_body(text)
        if body is None:
            continue  # empty scans and hand-redrafted pages carry no fence
        if args.dry_run:
            print('would redraft', page.name, f'({len(body)} bytes)')
            continue
        print('redrafting', page.name, flush=True)
        try:
            redrafted = call_gemini(api_key, args.model, body)
        except urllib.error.HTTPError as e:
            failed += 1
            print(f'  FAILED HTTP {e.code}: {e.read().decode("utf-8", "replace")[:200]}')
            continue
        except Exception as e:
            failed += 1
            print(f'  FAILED: {e}')
            continue
        new_text = text.replace(OLD_NOTE, NEW_NOTE, 1)
        new_text = fence.sub(lambda m: redrafted, new_text, count=1)
        page.write_text(new_text, encoding='utf-8')
        done += 1
        if args.limit and done >= args.limit:
            break
        time.sleep(args.sleep)
    print(f'done: {done}  failed: {failed}')

if __name__ == '__main__':
    main()
