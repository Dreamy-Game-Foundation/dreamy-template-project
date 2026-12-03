#!/usr/bin/env python3
"""Preview/merge a pinned Dreamy manifest preset. No network, Unity or lock edits."""
import argparse
import json
import os
from pathlib import Path
import sys
import tempfile
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]


def merge(manifest, dependencies, replacements, transport, packages_dir):
    if not isinstance(manifest, dict) or not isinstance(dependencies, dict):
        raise ValueError('Manifest and preset must be JSON objects')
    current = manifest.get('dependencies', {})
    if not isinstance(current, dict):
        raise ValueError('Manifest dependencies must be an object')
    unknown = replacements - dependencies.keys()
    if unknown:
        raise ValueError('Replacement is outside preset: ' + ', '.join(sorted(unknown)))
    for registry in manifest.get('scopedRegistries', []):
        for scope in registry.get('scopes', []):
            if scope == 'com.dreamy' or scope.startswith('com.dreamy.'):
                raise ValueError('Review/remove the old Dreamy registry scope before using Git presets')

    embedded = {}
    for path in packages_dir.glob('*/package.json'):
        package = json.loads(path.read_text())
        if not isinstance(package, dict) or not isinstance(package.get('name'), str):
            raise ValueError('Invalid embedded package identity: ' + str(path))
        embedded[package['name']] = path.parent.name

    updated = dict(current)
    changes, conflicts = [], []
    for name, original in dependencies.items():
        if not isinstance(original, str) or original.startswith('file:'):
            raise ValueError('Preset contains an invalid/local dependency: ' + name)
        if '.git' in original and not urlsplit(original).fragment:
            raise ValueError('Preset contains an unpinned Git dependency: ' + name)
        value = original
        if transport == 'ssh' and name.startswith('com.dreamy.'):
            prefix = 'https://github.com/Dreamy-Game-Foundation/'
            if not value.startswith(prefix):
                raise ValueError('Unexpected Dreamy repository URL: ' + name)
            value = 'ssh://git@github.com/Dreamy-Game-Foundation/' + value[len(prefix):]
        if name in embedded:
            raise ValueError('Embedded package would shadow the preset: ' + name +
                             ' (folder: ' + embedded[name] + ')')
        if name in current and current[name] != value and name not in replacements:
            conflicts.append(name)
        elif current.get(name) != value:
            updated[name] = value
            changes.append(('replace' if name in current else 'add', name))
    if conflicts:
        raise ValueError('Dependency conflicts: ' + ', '.join(conflicts) +
                         '. Review each source/version; use --replace PACKAGE for deliberate changes.')
    return dict(manifest, dependencies=updated), changes


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--preset', choices=['foundation', 'ui', 'economy'], required=True)
    parser.add_argument('--project', type=Path, required=True)
    parser.add_argument('--transport', choices=['https', 'ssh'], default='https')
    parser.add_argument('--replace', action='append', default=[], metavar='PACKAGE')
    parser.add_argument('--apply', action='store_true', help='Write manifest; default is preview only')
    args = parser.parse_args()
    target = args.project.resolve() / 'Packages/manifest.json'
    if not target.is_file():
        raise ValueError('Target Unity project has no Packages/manifest.json')
    if args.apply and (args.project.resolve() / 'Temp/UnityLockfile').exists():
        raise ValueError('Close the target Unity Editor before applying a package preset')
    original = target.read_bytes()
    manifest = json.loads(original)
    preset = json.loads((ROOT / 'docs/packages/manifest-presets' / (args.preset + '.json')).read_text())
    result, changes = merge(manifest, preset['dependencies'], set(args.replace), args.transport, target.parent)
    for action, name in changes:
        print(action + ': ' + name)
    if not changes:
        print('No changes; selected dependencies already match.')
        return
    if not args.apply:
        print('Preview only. Re-run with --apply to write the manifest; lock is left to Unity.')
        return
    if target.read_bytes() != original:
        raise ValueError('Manifest changed during preview; retry after reviewing the new contents')
    payload = (json.dumps(result, ensure_ascii=False, indent=2) + '\n').encode()
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(dir=target.parent, prefix='.dreamy-manifest-', delete=False) as stream:
            temporary = Path(stream.name)
            stream.write(payload)
        temporary.chmod(target.stat().st_mode & 0o777)
        os.replace(temporary, target)
    finally:
        if temporary and temporary.exists():
            temporary.unlink()
    print('Manifest updated. Open Unity to resolve; commit its manifest and lock after verification.')


if __name__ == '__main__':
    try:
        main()
    except (OSError, ValueError, TypeError, KeyError) as exception:
        print('FAIL: ' + str(exception), file=sys.stderr)
        raise SystemExit(1)
