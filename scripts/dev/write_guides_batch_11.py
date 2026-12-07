# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, 'scripts/dev')
from guides_batch_11_data import GUIDES, REVIEW
from pathlib import Path

out = Path('docs/guides')
for slug, (title, directions, checklist) in GUIDES.items():
    lines = [f'# {title}', '', '## Drafting directions', '']
    lines += ['- ' + d for d in directions]
    lines += ['', '## Working checklist', '']
    lines += ['- [ ] ' + c for c in checklist]
    lines += ['', '<!-- illustration:start -->', '<!-- illustration:end -->', '', REVIEW, '']
    (out / (slug + '.md')).write_text('\n'.join(lines), encoding='utf-8')
print('guides written:', len(GUIDES))
