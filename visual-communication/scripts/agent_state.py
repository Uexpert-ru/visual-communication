#!/usr/bin/env python3
"""Local, version-bound workflow state. Consent evidence is asserted by the caller."""
import argparse
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
import sys

STATE = 'agent-state.json'


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def now():
    return datetime.now(timezone.utc).isoformat()


def artifact(path, manifest=False):
    path = path.resolve()
    record = {'path': str(path), 'manifest': manifest, 'sha256': digest(path)}
    if manifest:
        data = json.loads(path.read_text(encoding='utf-8'))
        files = data.get('files')
        if not isinstance(files, list) or not files or not all(isinstance(x, str) for x in files):
            raise ValueError('Manifest requires a nonempty files list of path strings')
        record['files'] = [{'path': str((path.parent / x).resolve()),
                            'sha256': digest((path.parent / x).resolve())} for x in files]
        if any(Path(x['path']) == path for x in record['files']):
            raise ValueError('Manifest cannot include itself')
        record['sha256'] = hashlib.sha256(json.dumps(record, sort_keys=True).encode()).hexdigest()
    return record


def unchanged(record):
    return artifact(Path(record['path']), record.get('manifest', False)) == record


def require_source(state):
    if not unchanged(state['source']):
        raise ValueError('Source changed: preserve this task and initialize a new source revision')


def require_approval(state, kind):
    approval = state['approvals'].get(kind)
    if not approval:
        raise ValueError(f'{kind} approval/explicit waiver is missing')
    target = approval['artifact_kind']
    record = state['artifacts'].get(target)
    if not record or not unchanged(record) or approval['sha256'] != record['sha256']:
        raise ValueError(f'{kind} approval is stale: reviewed artifact changed')


def check(state):
    require_source(state)
    stage = state['stage']
    if stage not in ('analysis', 'awaiting_plan_approval'):
        require_approval(state, 'plan')
    if stage in ('production', 'internal_review', 'awaiting_owner_review', 'accepted'):
        require_approval(state, 'pilot')
    if stage == 'accepted':
        require_approval(state, 'acceptance')
    for key in ('plan', 'pilot', 'final'):
        if key in state['artifacts'] and not unchanged(state['artifacts'][key]):
            raise ValueError(f'{key} changed; resubmit this revision before continuing')


def save(path, state, action):
    state['updated_at'] = now()
    state['history'].append({'at': state['updated_at'], 'action': action, 'stage': state['stage']})
    tmp = path.with_suffix('.tmp')
    tmp.write_text(json.dumps(state, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    tmp.replace(path)


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--task-dir', required=True, type=Path)
    sub = p.add_subparsers(dest='command', required=True)
    init = sub.add_parser('init')
    init.add_argument('--source', required=True, type=Path)
    init.add_argument('--style', required=True)
    init.add_argument('--output', required=True)
    sub.add_parser('status')
    for name in ('submit-plan', 'submit-pilot', 'submit-final'):
        cmd = sub.add_parser(name)
        cmd.add_argument('--file', required=True, type=Path)
    for name in ('approve', 'waive'):
        cmd = sub.add_parser(name)
        cmd.add_argument('--kind', required=True, choices=('plan', 'pilot', 'acceptance') if name == 'approve' else ('plan', 'pilot'))
        cmd.add_argument('--artifact-sha256', required=True)
        cmd.add_argument('--evidence', required=True, help='Actual user message locator/quote; never invented')
    adv = sub.add_parser('advance')
    adv.add_argument('--to', required=True, choices=('internal_review',))
    args = p.parse_args(argv)
    path = args.task_dir.resolve() / STATE
    if args.command == 'init':
        if path.exists():
            raise ValueError('State already exists; use status to resume')
        state = {'schema_version': 1, 'stage': 'analysis', 'style': args.style,
                 'output': args.output, 'source': artifact(args.source),
                 'artifacts': {}, 'approvals': {}, 'history': [], 'created_at': now()}
        path.parent.mkdir(parents=True, exist_ok=True)
    else:
        state = json.loads(path.read_text(encoding='utf-8'))
        require_source(state)
    command = args.command
    if command == 'status':
        try:
            check(state)
            blocked = None
        except (ValueError, OSError) as exc:
            blocked = str(exc)
        print(json.dumps({'stage': state['stage'], 'blocked': blocked,
                          'artifacts': {k: v['sha256'] for k, v in state['artifacts'].items()},
                          'approvals': list(state['approvals'])}, ensure_ascii=False))
        return 2 if blocked else 0
    if command == 'submit-plan':
        record = artifact(args.file)
        state['artifacts'] = {'plan': record}
        state['approvals'] = {}
        state['stage'] = 'awaiting_plan_approval'
    elif command == 'submit-pilot':
        require_approval(state, 'plan')
        if state['stage'] not in ('pilot', 'awaiting_pilot_approval', 'production', 'internal_review', 'awaiting_owner_review', 'accepted'):
            raise ValueError('Pilot requires an approved plan')
        record = artifact(args.file, True)
        state['artifacts'].pop('final', None)
        state['artifacts']['pilot'] = record
        state['approvals'].pop('pilot', None)
        state['approvals'].pop('acceptance', None)
        state['stage'] = 'awaiting_pilot_approval'
    elif command == 'submit-final':
        require_approval(state, 'plan')
        require_approval(state, 'pilot')
        if state['stage'] not in ('internal_review', 'awaiting_owner_review', 'accepted'):
            raise ValueError('Complete production and internal review before submitting final')
        state['artifacts']['final'] = artifact(args.file, True)
        state['approvals'].pop('acceptance', None)
        state['stage'] = 'awaiting_owner_review'
    elif command in ('approve', 'waive'):
        check(state)
        kind = args.kind
        is_waiver = command == 'waive'
        expected = {'plan': 'awaiting_plan_approval', 'pilot': 'pilot' if is_waiver else 'awaiting_pilot_approval',
                    'acceptance': 'awaiting_owner_review'}[kind]
        if state['stage'] != expected:
            raise ValueError(f'{kind} requires stage {expected}')
        target = 'plan' if is_waiver and kind == 'pilot' else ('final' if kind == 'acceptance' else kind)
        record = state['artifacts'][target]
        if not args.evidence.strip() or args.artifact_sha256 != record['sha256']:
            raise ValueError('Explicit evidence and exact reviewed artifact hash are required')
        state['approvals'][kind] = {'sha256': record['sha256'], 'artifact_kind': target,
                                    'evidence': args.evidence, 'waiver': is_waiver, 'at': now()}
        state['stage'] = {'plan': 'pilot', 'pilot': 'production', 'acceptance': 'accepted'}[kind]
    elif command == 'advance':
        check(state)
        if state['stage'] != 'production':
            raise ValueError('Internal review requires full production after approvals')
        state['stage'] = args.to
    save(path, state, command)
    print(json.dumps({'stage': state['stage'], 'state_file': str(path)}, ensure_ascii=False))
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (ValueError, OSError, KeyError) as exc:
        print(json.dumps({'error': str(exc)}, ensure_ascii=False), file=sys.stderr)
        sys.exit(2)
