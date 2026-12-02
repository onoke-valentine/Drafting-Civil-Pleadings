"""Run with python -m civil_pleadings."""
import argparse
import json
import sys
from pathlib import Path

from .catalog import TEMPLATES
from .templates import get_template, render


def check(template, data):
    """Return missing catalogue fields; presence is not legal sufficiency."""
    if template not in TEMPLATES:
        raise ValueError(f"Unknown template: {template}")
    if not isinstance(data, dict):
        raise ValueError("Input must be a JSON object mapping field names to values")
    def present(value):
        if value is None or isinstance(value, bool):
            return False
        if isinstance(value, str):
            return bool(value.strip())
        if isinstance(value, (list, dict)):
            return bool(value)
        return isinstance(value, (int, float))
    return [field for field in TEMPLATES[template]['fields'] if not present(data.get(field))]


def main(argv=None):
    parser = argparse.ArgumentParser(description='Drafting prompts only; not legal advice.')
    sub = parser.add_subparsers(dest='command', required=True)
    sub.add_parser('list', help='List available templates')
    show = sub.add_parser('show', help='Show required checklist fields')
    show.add_argument('template', choices=TEMPLATES)
    validate = sub.add_parser('check', help='Check a JSON object for missing fields')
    validate.add_argument('template', choices=TEMPLATES)
    validate.add_argument('file', type=Path)
    template = sub.add_parser('template', help='Export a structured RAG-ready template as JSON')
    template.add_argument('template', choices=TEMPLATES)
    draft = sub.add_parser('render', help='Fill known fields; leave unknown placeholders in place')
    draft.add_argument('template', choices=TEMPLATES)
    draft.add_argument('file', type=Path)
    args = parser.parse_args(argv)
    if args.command == 'list':
        for slug, entry in TEMPLATES.items():
            print(f"{slug}: {entry['title']}")
        return 0
    if args.command == 'show':
        print(json.dumps(TEMPLATES[args.template], indent=2, ensure_ascii=False))
        return 0
    if args.command == 'template':
        print(json.dumps(get_template(args.template), indent=2, ensure_ascii=False))
        return 0
    try:
        data = json.loads(args.file.read_text(encoding='utf-8'))
        if args.command == 'render':
            print(render(args.template, data))
            return 0
        missing = check(args.template, data)
    except (OSError, UnicodeError, json.JSONDecodeError, ValueError) as exc:
        print(f'Error: {exc}', file=sys.stderr)
        return 2
    print(json.dumps({'template': args.template, 'missing': missing,
                      'notice': 'Presence only; not legal advice or a filing-readiness determination.'}, indent=2))
    return 1 if missing else 0


if __name__ == '__main__':
    sys.exit(main())
