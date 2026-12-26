"""Collect only public revision metadata. Never check out or execute product files."""
import argparse
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
SNAPSHOT = ROOT / 'docs/.vitepress/snapshot.json'
FEATURE = 'feat/moon-screen-version-catalog'
DEPLOY = 'feat/bundle-moon-receive-and-clean-restart'
VERSION = r'\d{1,5}\.\d{1,5}\.\d{1,5}(?:-[A-Za-z0-9.-]{1,48})?'
TAG = re.compile(r'v?' + VERSION + r'(?:\+[A-Za-z0-9.-]{1,32})?')
OID = re.compile(r'[a-f0-9]{40}')


class SyncError(Exception):
    """Only fixed messages are safe to send to a public job log."""


def git(directory, *arguments, allowed=(0,)):
    try:
        result = subprocess.run(
            ['git', '-C', str(directory), *arguments], capture_output=True, timeout=420,
            env={**os.environ, 'GIT_TERMINAL_PROMPT': '0', 'LC_ALL': 'C'}
        )
    except (OSError, subprocess.TimeoutExpired):
        raise SyncError('Git unavailable or timed out.') from None
    if result.returncode not in allowed:
        raise SyncError('Git failed during ' + arguments[0] + '. Verify access and retry.')
    return result


def read_git(directory, *arguments):
    return git(directory, *arguments).stdout.decode('utf8').strip()


def check_name(name):
    if not re.fullmatch(r'[\w./+@-]{1,180}', name) or re.search(
        r'(?:github_pat_|gh[pousr]_|(?:\d{1,3}\.){3}\d{1,3}|[a-f0-9]{32,}|@.*\.)',
        name, re.I
    ):
        raise SyncError('Review an unsupported or sensitive ref name in the product repository.')


def remote_state(repo):
    output = read_git(ROOT, 'ls-remote', '--symref', repo, 'HEAD', 'refs/heads/*', 'refs/tags/*')
    default = None
    heads = {}
    tags = {}
    peeled = {}
    for line in output.splitlines():
        value, ref = line.split('\t', 1)
        if ref == 'HEAD':
            if value.startswith('ref: refs/heads/'):
                default = value.removeprefix('ref: refs/heads/')
            continue
        if not OID.fullmatch(value):
            raise SyncError('Unexpected revision identifier.')
        if ref.startswith('refs/heads/'):
            name = ref.removeprefix('refs/heads/')
            check_name(name)
            heads[name] = value
        elif ref.startswith('refs/tags/'):
            name = ref.removeprefix('refs/tags/').removesuffix('^{}')
            if TAG.fullmatch(name):
                check_name(name)
                (peeled if ref.endswith('^{}') else tags)[name] = value
    if not default or default not in heads or 'main' not in heads:
        raise SyncError('Default branch or main missing. Keeping the last published snapshot.')
    # Include tag objects as well as peeled commits to detect re-created annotated tags.
    raw = json.dumps([default, heads, tags, peeled], sort_keys=True).encode()
    return default, heads, {**tags, **peeled}, hashlib.sha256(raw).hexdigest()[:24]


def read_blob(db, sha, filename):
    spec = sha + ':' + filename
    if not read_git(db, 'ls-tree', sha, '--', filename):
        return ''
    if int(read_git(db, 'cat-file', '-s', spec)) > 131072:
        raise SyncError('Unexpected size of version metadata.')
    return read_git(db, 'cat-file', 'blob', spec)


def version_at(db, sha):
    source = read_blob(db, sha, 'lib/version.dart')

    def field(name, pattern):
        match = re.search(r"\bkMoonScreen" + name + r"""\s*=\s*['"](""" + pattern + r""")['"]""", source)
        return match[1] if match else None

    version = field('Version', VERSION)
    build = field('BuildNumber', r'[0-9]{1,16}')
    date = field('BuildDate', r'[0-9]{4}[.-][0-9]{2}[.-][0-9]{2}')
    pub = read_blob(db, sha, 'pubspec.yaml')
    entry = re.search(
        rf"""(?m)^version:[ \t]*['"]?({VERSION})(?:\+([0-9]{{1,16}}))?['"]?[ \t]*(?:#.*)?$""", pub
    )
    if not source and entry and entry[1] != '1.0.0':
        version, build = entry.groups()
    if version:
        check_name(version)
    consistent = None
    if source and entry:
        consistent = bool(version and version == entry[1] and build == entry[2])
    return {'version': version, 'build': build, 'date': date, 'consistent': consistent}


def counts(db, left, right):
    return list(map(int, read_git(db, 'rev-list', '--left-right', '--count', left+'...'+right).split()))


def compare(db, heads, left, right):
    x, y = heads[left], heads[right]
    a, b = counts(db, x, y)
    base = git(db, 'merge-base', x, y, allowed=(0, 1)).stdout.strip()
    conflicts = None
    if base:
        result = git(db, 'merge-tree', '--write-tree', '--name-only', '--no-messages', '-z',
                     x, y, allowed=(0, 1))
        conflicts = len([value for value in result.stdout.split(b'\0')[1:] if value])
        if bool(conflicts) != bool(result.returncode):
            raise SyncError('Unexpected merge-tree format.')
    return dict(left=left, right=right, base=base[:7].decode() or None,
                a=a, b=b, conflicts=conflicts)


def revision(record):
    return (('v' + record['version'] + ' · ') if record['version'] else '') + record['sha']


def changes(previous, current):
    if not previous:
        return [f"首次收录 {len(current['branches'])} 条远端分支和 {len(current['tags'])} 个版本标签。"]
    lines = []
    for key, label in [('branches', '分支'), ('tags', '标签')]:
        before = {row['name']: row for row in previous[key]}
        after = {row['name']: row for row in current[key]}
        for name, row in after.items():
            old = before.get(name)
            if not old:
                lines.append(f'新增{label} {name} · {revision(row)}')
            elif revision(old) != revision(row):
                lines.append(f'{label} {name} 从 {revision(old)} 更新至 {revision(row)}')
        for name in sorted(before.keys() - after.keys()):
            lines.append(f'移除{label} {name} · 原为 {revision(before[name])}')
    if previous['defaultBranch'] != current['defaultBranch']:
        lines.append('默认分支改为 ' + current['defaultBranch'])
    return lines or ['远端引用或版本元数据已更新。']


def collect(db, default, heads, tags, reference_id, previous):
    metadata = {oid: version_at(db, oid) for oid in set(heads.values()) | set(tags.values())}
    branches = []
    order = [default, 'main', FEATURE, DEPLOY]
    names = sorted(heads, key=lambda n: (order.index(n) if n in order else len(order), n))
    for name in names:
        oid = heads[name]
        behind, ahead = counts(db, heads[default], oid)
        branches.append(dict(name=name, sha=oid[:7], ahead=ahead, behind=behind, **metadata[oid]))

    def sort_tag(name):
        numbers = re.match(r'v?(\d+)\.(\d+)\.(\d+)', name)
        return (*map(int, numbers.groups()), '-' not in name, name)

    labels = [dict(name=name, sha=tags[name][:7], version=metadata[tags[name]]['version'])
              for name in sorted(tags, key=sort_tag, reverse=True)]
    pairs = [('main', FEATURE), ('main', DEPLOY), (FEATURE, DEPLOY)]
    comparisons = [compare(db, heads, l, r) for l, r in pairs if l in heads and r in heads]
    data = dict(defaultBranch=default, branches=branches, tags=labels, comparisons=comparisons,
                sourceId=reference_id)
    same = previous and all(previous.get(k) == v for k, v in data.items())
    run = os.environ.get('MOON_CAPTURE_RUN')
    if same and (not run or previous.get('captureRun')):
        return previous
    if run:
        if not re.fullmatch('[1-9][0-9]{0,19}', run):
            raise SyncError('Invalid workflow run number.')
        data['captureRun'] = run
    data['updatedAt'] = datetime.now(timezone.utc).isoformat(timespec='seconds').replace('+00:00', 'Z')
    data['changes'] = ([f'云端首次核对完成，{len(branches)} 条分支和 {len(labels)} 个版本标签与原记录一致。']
                       if same else changes(previous, data))
    return data


def synchronize(repo, output, force=False):
    before = remote_state(repo)
    old = json.loads(output.read_text(encoding='utf8')) if output.is_file() else None
    first_cloud = os.environ.get('MOON_CAPTURE_RUN') and old and not old.get('captureRun')
    if old and old.get('sourceId') == before[-1] and not force and not first_cloud:
        return False

    temp = os.environ.get('RUNNER_TEMP') or None
    with tempfile.TemporaryDirectory(prefix='moon-source-', dir=temp, ignore_cleanup_errors=True) as tmp:
        db = Path(tmp)
        git(db, 'init', '--bare', '--quiet')
        git(db, 'remote', 'add', 'origin', repo)
        git(db, 'fetch', '--no-recurse-submodules', '--quiet', '--no-tags',
            '--filter=blob:limit=262144', 'origin', 'refs/heads/*:refs/heads/*', 'refs/tags/*:refs/tags/*')
        data = collect(db, *before, old)
        if remote_state(repo) != before:
            raise SyncError('Source moved during collection. Retry with a fresh view.')
    if old == data:
        return False
    output.parent.mkdir(parents=True, exist_ok=True)
    temp_file = output.with_suffix('.tmp')
    temp_file.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf8', newline='\n')
    temp_file.replace(output)
    return True


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--source', default='git@github.com:zhangmumu903-web/moon-screen.git')
    parser.add_argument('--output', type=Path, default=SNAPSHOT)
    parser.add_argument('--force', action='store_true', help='Recalculate even when source references match')
    args = parser.parse_args()
    try:
        changed = synchronize(args.source, args.output, args.force)
    except SyncError as exc:
        sys.exit(str(exc))
    except Exception:
        sys.exit('Unable to prepare a safe public snapshot. Check the source privately.')
    print('Snapshot updated.' if changed else 'No revision changes.')
    if os.getenv('GITHUB_OUTPUT'):
        with open(os.environ['GITHUB_OUTPUT'], 'a', encoding='utf8') as output:
            output.write(f'changed={str(changed).lower()}\n')
