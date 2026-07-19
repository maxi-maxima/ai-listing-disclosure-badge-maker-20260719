import argparse
import datetime
import hashlib
import json
import sys

ALLOWED_RISKS = ('low', 'medium', 'high')


def badge(title, media, ai_used, edits, source='manual', risk='low'):
    payload = {
        'title': title,
        'media': media,
        'ai_used': ai_used,
        'edits': edits,
        'source': source,
        'risk': risk,
        'generated_at': datetime.datetime.utcnow().isoformat(timespec='seconds') + 'Z',
    }
    payload['disclosure_id'] = hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()[:16]
    payload['label'] = 'AI-assisted media disclosed' if ai_used else 'No AI media edits declared'
    payload['requires_review'] = ai_used and (risk in {'medium', 'high'} or len(edits) == 0)
    return payload


def _read_batch(path):
    with open(path, encoding='utf-8') as f:
        for line_no, line in enumerate(f, 1):
            if not line.strip():
                continue
            try:
                item = json.loads(line)
            except json.JSONDecodeError as exc:
                raise ValueError(f'line {line_no}: invalid JSONL input: {exc.msg}') from exc
            yield line_no, item


def _badge_from_item(item, line_no):
    if 'title' not in item:
        raise ValueError(f'line {line_no}: missing required field "title"')
    return badge(
        item['title'],
        item.get('media', []),
        bool(item.get('ai_used', False)),
        item.get('edits', []),
        item.get('source', 'batch'),
        item.get('risk', 'low'),
    )


def _print_markdown(b):
    print(f"# {b['label']}\n\nListing: {b['title']}\nDisclosure ID: `{b['disclosure_id']}`\n")
    print(f"Source: {b['source']}")
    print(f"Risk: {b['risk']}")
    print(f"Requires review: {'yes' if b['requires_review'] else 'no'}")
    for e in b['edits']:
        print(f'- AI edit: {e}')
    for m in b['media']:
        print(f'- Media: {m}')


def _print_csv(rows):
    print('disclosure_id,title,label,risk,requires_review,media_count,edit_count')
    for b in rows:
        title = str(b['title']).replace('"', '""')
        label = str(b['label']).replace('"', '""')
        print(
            f'{b["disclosure_id"]},"{title}","{label}",{b["risk"]},'
            f'{str(b["requires_review"]).lower()},{len(b["media"])},{len(b["edits"])}'
        )


def main(argv=None):
    p = argparse.ArgumentParser(description='Create disclosure badges for AI-assisted listing media')
    p.add_argument('--title')
    p.add_argument('--media', action='append', default=[])
    p.add_argument('--ai-used', action='store_true')
    p.add_argument('--edit', action='append', default=[])
    p.add_argument('--source', default='manual', help='origin of the listing metadata')
    p.add_argument('--risk', choices=ALLOWED_RISKS, default='low', help='review risk level for the disclosure')
    p.add_argument('--batch-jsonl', help='read one listing per JSONL row for bulk disclosure generation')
    p.add_argument('--format', choices=['json', 'jsonl', 'markdown', 'csv'], default='markdown')
    a = p.parse_args(argv)

    if a.batch_jsonl:
        rows = [_badge_from_item(item, line_no) for line_no, item in _read_batch(a.batch_jsonl)]
        if a.format == 'csv':
            _print_csv(rows)
        elif a.format == 'markdown':
            for idx, b in enumerate(rows):
                if idx:
                    print('\n---\n')
                _print_markdown(b)
        elif a.format == 'jsonl':
            for b in rows:
                print(json.dumps(b, sort_keys=True))
        else:
            print(json.dumps(rows, indent=2))
        return

    if not a.title:
        p.error('--title is required unless --batch-jsonl is used')
    b = badge(a.title, a.media, a.ai_used, a.edit, a.source, a.risk)
    if a.format in {'json', 'jsonl'}:
        print(json.dumps(b, indent=2 if a.format == 'json' else None, sort_keys=a.format == 'jsonl'))
        return
    if a.format == 'csv':
        _print_csv([b])
        return
    _print_markdown(b)


if __name__ == '__main__':
    try:
        main()
    except ValueError as exc:
        print(f'error: {exc}', file=sys.stderr)
        raise SystemExit(2)
