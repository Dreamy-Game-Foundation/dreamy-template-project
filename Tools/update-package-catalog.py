#!/usr/bin/env python3
"""Inspect package source; generate discovery metadata and source-linked quickstarts.

Usage: python3 Tools/update-package-catalog.py --sandbox /path/to/dreamy-package-sandbox
This inspects sources only. It never upgrades a compatibility or runtime test claim.
"""
import argparse
import hashlib
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--sandbox', type=Path, required=True)
args = parser.parse_args()
release_file = ROOT / 'docs/packages/release-preparation.json'
release_candidates = {
    item['package']: item
    for item in (json.loads(release_file.read_text()).get('packages', [])
                 if release_file.exists() else [])
}

def git(root, *arguments):
    result = subprocess.run(['git', *arguments], cwd=root, capture_output=True, text=True)
    return result.stdout.strip() if result.returncode == 0 else None

CAPABILITIES = {
    'core': ['services', 'eventbus', 'state-machine', 'pooling'],
    'assets': ['asset-loading', 'addressables'], 'audio': ['audio', 'music', 'sfx'],
    'dataconfig': ['json-config', 'typed-config'], 'datasave': ['save', 'persistence'],
    'ui': ['panels', 'popups', 'mvp'], 'feedback': ['vfx', 'haptics', 'feedback'],
    'feature': ['feature-contracts'], 'feature.economy': ['wallet', 'rewards', 'economy'],
    'feature.shop': ['shop'], 'feature.settings': ['settings'],
    'feature.daily-reward': ['daily', 'daily-reward'],
    'feature.missions': ['missions', 'quests'], 'feature.tutorial': ['tutorial'],
    'localization': ['localization', 'locale'], 'connectivity': ['connectivity'],
    'feature.progression': ['progression', 'xp'], 'feature.lucky-wheel': ['lucky-wheel'],
    'feature.battle-pass': ['battle-pass'], 'debugger': ['debugger'],
    'editor-tools': ['editor-tools', 'harness'],
}
PRIMARY = {
    'core': ['ServiceLocator', 'MyEventBus', 'AppTickService'],
    'assets': ['AssetLoader', 'AddressableLoader'], 'audio': ['AudioService'],
    'dataconfig': ['DataConfigService', 'DataConfigTable'], 'datasave': ['DatasaveService'],
    'ui': ['PanelManager'], 'feedback': ['FeedbackService', 'VfxService'],
    'feature': ['FeaturePresenter', 'FeatureId'], 'feature.economy': ['DatasaveResourceWallet'],
    'feature.shop': ['ShopInstaller', 'ShopModel'],
    'feature.settings': ['SettingsInstaller', 'SettingsModel'],
    'feature.daily-reward': ['DailyRewardInstaller', 'DailyRewardModel'],
    'feature.missions': ['MissionInstaller', 'MissionModel'],
    'feature.tutorial': ['TutorialInstaller', 'TutorialModel'],
    'localization': ['LocalizationService'], 'connectivity': ['ConnectivityService'],
    'feature.progression': ['ProgressionInstaller', 'ProgressionModel'],
    'feature.lucky-wheel': ['LuckyWheelInstaller', 'LuckyWheelModel'],
    'feature.battle-pass': ['BattlePassInstaller', 'BattlePassModel'],
    'debugger': ['DreamyDebug'], 'editor-tools': ['DreamyScreenshotWindow', 'DreamyBuildToolsWindow'],
}
METHOD = re.compile(r'^\s*public\s+(?:(?:static|async|virtual|override|sealed|abstract)\s+)*'
                    r'[\w.<>?,\[\]]+\s+(\w+)(?:<[^\n>]+>)?\s*\(', re.M)
SKIP = {'Equals', 'GetHashCode', 'ToString', 'Dispose', 'Reset', 'Tick'}
manifest = json.loads((ROOT / 'Packages/manifest.json').read_text())['dependencies']
records = []
for package_file in sorted((args.sandbox / 'LocalPackages').glob('com.dreamy.*/package.json')):
    source = package_file.parent
    package = json.loads(package_file.read_text())
    suffix = package['name'].removeprefix('com.dreamy.')
    commit = git(source, 'rev-parse', 'HEAD')
    # Some packages are plain sandbox folders rather than independent Git repos.
    own_repo = git(source, 'rev-parse', '--show-toplevel') == str(source.resolve())
    if not own_repo:
        commit = None
    status = git(source, 'status', '--porcelain') if own_repo else 'source-folder'
    assemblies = []
    for path in sorted(source.rglob('*.asmdef')):
        relative = path.relative_to(source).as_posix()
        if any(part.startswith(('Tests', 'Samples')) for part in path.relative_to(source).parts):
            continue
        data = json.loads(path.read_text())
        assemblies.append({'name': data['name'], 'path': relative,
                           'editorOnly': data.get('includePlatforms') == ['Editor']})
    candidates = []
    files = [p for p in source.rglob('*.cs')
             if not any(x.startswith(('Tests', 'Samples', '.git')) for x in p.relative_to(source).parts)]
    for type_name in PRIMARY.get(suffix, []):
        for path in sorted(files):
            if path.stem != type_name:
                continue
            for match in METHOD.finditer(path.read_text(errors='replace')):
                if match[1] in SKIP or match[1].startswith('TryParse') or match[1] == 'Start':
                    continue
                entry = {'symbol': type_name + '.' + match[1],
                         'source': path.relative_to(source).as_posix()}
                if not any(x['symbol'] == entry['symbol'] for x in candidates):
                    candidates.append(entry)
    if not candidates:
        for path in sorted(files):
            for match in METHOD.finditer(path.read_text(errors='replace')):
                if match[1] in SKIP:
                    continue
                candidates.append({'symbol': path.stem + '.' + match[1],
                                   'source': path.relative_to(source).as_posix()})
                break
            if len(candidates) >= 4:
                break
    candidates = candidates[:5]
    content = hashlib.sha256()
    for path in sorted(files + list(source.rglob('*.asmdef')) + [package_file]):
        content.update(path.relative_to(source).as_posix().encode())
        content.update(path.read_bytes())
    record = {
        'id': package['name'], 'capabilities': CAPABILITIES.get(suffix, []),
        'sourceVersion': package['version'], 'unity': package.get('unity'),
        'repository': 'https://github.com/Dreamy-Game-Foundation/' + package['name'],
        'sourceCommit': commit, 'sourceModified': bool(status),
        'sourceFingerprint': content.hexdigest(), 'sourceStatus': 'observed-source',
        'compatibilityStatus': 'not-verified-for-template',
        'installed': manifest.get(package['name']), 'license': package.get('license'),
        'dependencies': package.get('dependencies', {}), 'assemblies': assemblies,
        'samplePaths': [x['path'] for x in package.get('samples', [])],
        'quickstart': package['name'] + '.md', 'operations': candidates,
    }
    if package['name'] in release_candidates:
        candidate = release_candidates[package['name']]
        record['localReleaseCandidate'] = {
            'version': candidate['version'], 'commit': candidate['commit'],
            'publicationStatus': candidate['publicationStatus'],
            'evidence': 'release-preparation.json',
        }
    records.append(record)
    intro = ('## Dùng nhanh\n\n'
             'Bản đồ API đọc từ source; xem signature tại file được dẫn trước khi gọi. '
             'Các thao tác dưới đây không thay thế hướng dẫn tích hợp hoặc bằng chứng runtime.\n\n')
    intro += '\n'.join('- [`' + c['symbol'] + '`](' + c['source'] + ')' for c in candidates) + '\n\n'
    intro += '**Asmdef:** ' + ', '.join('`' + a['name'] + '`' for a in assemblies) + '.\n\n'
    intro += '**Dependency:** ' + ', '.join('`' + k + '` ≥ ' + v
                                        for k, v in record['dependencies'].items()) + '.\n\n'
    intro += ('Cài dependency trước khi import sample. Khởi tạo tại composition root, '
              'truyền dependency xuống consumer; owner giải phóng subscription/tác vụ/handle khi kết thúc. '
              'Đọc README đầy đủ để chọn integration/sample đúng owner.\n')
    readme = source / 'README.md'
    text = readme.read_text() if readme.exists() else '# ' + package.get('displayName', package['name']) + '\n'
    start, end = '<!-- DREAMY-QUICKSTART:START -->', '<!-- DREAMY-QUICKSTART:END -->'
    block = start + '\n' + intro + end
    if start in text:
        text = re.sub(re.escape(start) + r'.*?' + re.escape(end), lambda _: block, text, flags=re.S)
    else:
        heading, _, rest = text.partition('\n')
        text = heading + '\n\n' + block + '\n' + rest
    readme.write_text(text)
    # Template pages link to the observed source revision; local patches are explicit.
    page = '# ' + package.get('displayName', package['name']) + '\n\n'
    page += f"Source version `{package['version']}`; commit `{commit or 'not an independent repository'}`. "
    page += 'Trạng thái: observed-source; chưa phải chứng nhận tương thích runtime.\n\n'
    page += intro
    page = re.sub(r'\]\(([^)]+\.cs)\)',
                  lambda m: '](' + record['repository'] + '/blob/' + (commit or 'main') + '/' + m[1] + ')', page)
    page += '\nThay đổi local chưa publish có thể khác commit liên kết; khi đó đọc source sandbox và catalog fingerprint.\n\n'
    page += '[Package README](' + record['repository'] + ') · [Quy trình package-first](../agents/package-first.md)\n'
    output = ROOT / 'docs/packages' / record['quickstart']
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(page)
    target_readme = ROOT / 'Packages' / package['name'] / 'README.md'
    if target_readme.exists():
        old = target_readme.read_text()
        if start in old:
            old = re.sub(re.escape(start) + r'.*?' + re.escape(end), lambda _: block, old, flags=re.S)
        else:
            heading, _, rest = old.partition('\n')
            old = heading + '\n\n' + block + '\n' + rest
        target_readme.write_text(old)

(ROOT / 'docs/packages/catalog.json').write_text(json.dumps({
    'schemaVersion': 1, 'observedOn': '2026-12-03',
    'policy': 'Discovery only. Verify installed source, compatibility and tests before API claims.',
    'owner': 'Dreamy-Game-Foundation',
    'registry': {'status': 'not-planned', 'reason': 'GitHub private + pinned manifest presets selected'},
    'packages': records,
}, indent=2, ensure_ascii=False) + '\n')
print(f'Generated discovery catalog and source-linked quickstarts for {len(records)} packages.')
