"""Render the Markdown guides to a static site for GitHub Pages."""
import re
import shutil
from html import escape
from pathlib import Path

import markdown

root = Path(__file__).resolve().parents[1]
source = root / 'docs'
target = root / '_site'
if target.exists():
    shutil.rmtree(target)
target.mkdir()
for path in source.rglob('*.md'):
    text = path.read_text(encoding='utf-8')
    # Local Markdown links must point to their rendered HTML counterparts.
    text = re.sub(r'(\]\((?!https?://|#)[^)]*?)\.md(?=\))', r'\1.html', text)
    title = text.splitlines()[0].lstrip('# ').strip()
    body = markdown.markdown(text, extensions=['fenced_code', 'tables'])
    output = target / path.relative_to(source).with_suffix('.html')
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(f'''<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)} | Civil pleadings</title>
<style>html{{color-scheme:light;background:#fff}}body{{font:16px/1.65 system-ui,sans-serif;max-width:70ch;margin:2rem auto;padding:0 1.25rem;color:#202b36;background:#fff}}a{{color:#075da5}}pre{{overflow:auto;background:#f7f7f7;padding:1rem}}h1,h2{{line-height:1.2}}li{{margin:.35em 0}}</style>
</head><body><main>{body}</main></body></html>''', encoding='utf-8')

# Publish the same structured records linked from each guide.
shutil.copytree(source / 'templates', target / 'templates')
