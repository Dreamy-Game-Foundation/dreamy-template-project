"""Validate tracked Unity inputs without opening the Editor or reading AI configuration."""
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def check_packages():
    manifest = json.loads((ROOT / 'Packages/manifest.json').read_text())['dependencies']
    lock = json.loads((ROOT / 'Packages/packages-lock.json').read_text())['dependencies']
    for name, version in manifest.items():
        entry = lock.get(name, {})
        if entry.get('depth') != 0 or entry.get('version') != version:
            raise ValueError(f'Missing or mismatched lock entry for {name}')
        if name.startswith('com.dreamy.'):
            prefix = f'https://github.com/Dreamy-Game-Foundation/{name}.git#'
            revision = version.removeprefix(prefix)
            commit = entry.get('hash', '')
            if (not version.startswith(prefix) or entry.get('source') != 'git'
                    or not re.fullmatch('[a-f0-9]{40}', commit)
                    or not (revision == commit or re.fullmatch(r'v\d+\.\d+\.\d+', revision))):
                raise ValueError(f'Invalid Dreamy Git pin for {name}')
            if (ROOT / 'Packages' / name / 'package.json').exists():
                raise ValueError(f'Embedded package shadows {name}')
    for name, entry in lock.items():
        missing = entry.get('dependencies', {}).keys() - lock.keys()
        if missing:
            raise ValueError(f'{name} has unresolved dependencies {sorted(missing)}')


def check_assets():
    paths = subprocess.check_output(['git', 'ls-files', '-z', '--', 'Assets'], cwd=ROOT)
    files = set(paths.decode().split('\0')) - {''}
    by_guid = {}
    for path in sorted(files):
        if not path.endswith('.meta'):
            if path + '.meta' not in files and not any(p.startswith(('.', '~')) or p.endswith('~')
                                                       for p in Path(path).parts):
                raise ValueError(f'Missing tracked metadata for {path}')
            continue
        match = re.search(r'^guid: ([0-9a-f]{32})$', (ROOT / path).read_text(), re.M)
        if not match:
            raise ValueError(f'Invalid GUID in {path}')
        guid = match[1]
        if guid in by_guid:
            raise ValueError(f'Duplicate GUID in {path} and {by_guid[guid]}.meta')
        by_guid[guid] = path[:-5]

    settings = (ROOT / 'ProjectSettings/EditorBuildSettings.asset').read_text()
    scenes = re.findall(r'- enabled: 1\s+path: (.+)\s+guid: (\w+)', settings)
    if not scenes or scenes[0][0] != 'Assets/_Project/Scenes/BootstrapScene.unity':
        raise ValueError('BootstrapScene must be the first enabled scene')
    if 'Assets/_Project/Scenes/MainScene.unity' not in dict(scenes):
        raise ValueError('MainScene must be enabled')
    for path, guid in scenes:
        if path not in files or by_guid.get(guid) != path:
            raise ValueError(f'Missing build scene or incorrect GUID for {path}')
    print(f'Validated dependencies, {len(by_guid)} asset GUIDs and {len(scenes)} enabled scenes.')


if __name__ == '__main__':
    try:
        check_packages()
        check_assets()
    except (ValueError, OSError, KeyError) as error:
        raise SystemExit(f'FAIL: {error}')
