"""Update annotated guide illustrations and JSON exports from template records."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from civil_pleadings.catalog import TEMPLATES
from civil_pleadings.templates import get_template

out = ROOT / 'docs' / 'templates'
out.mkdir(exist_ok=True)
for slug in TEMPLATES:
    template = get_template(slug)
    (out / (slug + '.json')).write_text(json.dumps(template, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    guide = ROOT / 'docs' / 'guides' / (slug + '.md')
    text = guide.read_text(encoding='utf-8')
    start, end = '<!-- illustration:start -->', '<!-- illustration:end -->'
    if start in text:
        text = text[:text.index(start)] + text[text.index(end) + len(end):].lstrip('\n')
    parts = [start, '## Annotated document illustration', '',
             'This is a **schematic, unexecuted example**, not a prescribed form or a completed pleading. Replace each `{{field}}` only with supported case information; leave unknowns unresolved. Numbering and wording must be adapted to the actual case and current court requirements.', '',
             f'[Download the structured template](../templates/{slug}.json) for retrieval-assisted drafting.', '']
    for i, section in enumerate(template['sections'], 1):
        parts += [f'### {i}. {section["heading"]}', '', '```text', section['text'], '```', '', '→ **Fill / review:** ' + section['instruction'], '']
        if section['fields']:
            parts += ['→ **Placeholders:** ' + ', '.join('`{{' + field + '}}`' for field in section['fields']) + '.', '']
    parts += [end, '']
    marker = '## Review before filing or service'
    text = text.replace(marker, '\n'.join(parts) + '\n' + marker)
    guide.write_text(text, encoding='utf-8')
