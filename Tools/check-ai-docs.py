#!/usr/bin/env python3
"""Read-only checks for this template's AI docs/config. Python 3.11+, no Unity/network."""
import argparse
import json
import re
import subprocess
import sys
import tomllib
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
errors = []


def require(condition, message):
    if not condition:
        errors.append(message)


def local_file(base, relative, file_only=True):
    path = (base / relative).resolve()
    if not path.is_relative_to(ROOT):
        errors.append(f'Path outside project: {relative}')
        return None
    exists = path.is_file() if file_only else path.exists()
    require(exists, f'Missing target: {path.relative_to(ROOT)}')
    return path if exists else None


def frontmatter(path):
    text = path.read_text(encoding='utf-8')
    match = re.match(r'\A---\n(.*?)\n---\n', text, re.S)
    require(match is not None, f'Missing frontmatter: {path.relative_to(ROOT)}')
    if not match:
        return {}, text
    fields = {}
    for line in match[1].splitlines():
        if line.startswith(('name:', 'description:')):
            key, value = line.split(':', 1)
            value = value.strip()
            # Project adapters use plain or JSON-quoted single-line metadata.
            fields[key] = json.loads(value) if value.startswith('"') else value
    require(bool(fields.get('name')) and bool(fields.get('description')),
            f'Missing name/description: {path.relative_to(ROOT)}')
    return fields, text[match.end():].strip()


def tree_bytes(folder):
    return {str(p.relative_to(folder)): p.read_bytes()
            for p in folder.rglob('*') if p.is_file()}


def check_mcp_settings(staged):
    path = 'ProjectSettings/ProjectSettings.asset'
    if staged:
        # An Editor restore writes ignored DLLs and local defines. Only the index travels.
        settings = subprocess.check_output(
            ['git', 'show', ':' + path], cwd=ROOT, text=True, encoding='utf-8')
    else:
        settings = (ROOT / path).read_text(encoding='utf-8')
        if any((ROOT / 'Assets/Plugins/NuGet').rglob('*.dll')):
            return
    ready_flags = re.search(r'\bUNITY_MCP_(?:READY|DEPS_\d+)\b', settings)
    reason = ('Staged ProjectSettings contains local MCP restore flags.' if staged else
              'MCP ready flags are set but no NuGet DLLs exist.')
    require(not ready_flags, reason + ' Remove only UNITY_MCP_READY/UNITY_MCP_DEPS_* '
            'from the commit and let the plugin restore locally.')


def check(staged_mcp=False):
    selection = json.loads((ROOT / '.agents/toolkit-source.json').read_text())
    wanted = set(selection['defaultSkills'])
    source, target = ROOT / '.agents/skills', ROOT / '.claude/skills'
    for folder in (source, target):
        actual = {p.parent.name for p in folder.glob('*/SKILL.md')}
        require(actual == wanted, f'Skill selection differs: {folder.relative_to(ROOT)}')
        nested = {p.relative_to(folder).parts[0] for p in folder.rglob('SKILL.md')}
        require(nested == wanted, f'Unexpected nested skill: {folder.relative_to(ROOT)}')
    for name in sorted(wanted):
        path = local_file(source, name + '/SKILL.md')
        if path:
            metadata, _ = frontmatter(path)
            require(metadata.get('name') == name, f'Skill name differs: {name}')
        require(tree_bytes(source / name) == tree_bytes(target / name),
                f'Claude copy differs: {name}; run Tools/sync-ai-skills.py')
    require({p.name for p in target.iterdir() if p.is_dir()} == wanted,
            'Unexpected Claude skill directory; review instead of deleting user files')

    guides = ROOT / 'docs/agents/optional-skills'
    require({p.parent.name for p in guides.glob('*/GUIDE.md')} == set(selection['optionalGuides']),
            'Optional guide selection differs')
    require(not list(guides.rglob('SKILL.md')), 'Optional docs contain a discoverable SKILL.md')
    for path in selection['conventions'] + list(selection['consolidatedRules'].values()):
        local_file(ROOT, path)

    config = tomllib.loads((ROOT / '.codex/config.toml').read_text())
    roles = config.get('agents', {})
    require(set(roles) == set(selection['agents']), 'Native agent registration differs')
    native_paths, claude_paths = set(), set()
    for name, role in roles.items():
        path = local_file(ROOT / '.codex', role['config_file'])
        if not path:
            continue
        native_paths.add(path)
        native = tomllib.loads(path.read_text())
        require(native.get('name') == name, f'Native role name differs: {name}')
        adapter = local_file(ROOT / '.claude/agents', path.stem + '.md')
        if adapter:
            claude_paths.add(adapter)
            metadata, body = frontmatter(adapter)
            require(metadata.get('name') == name.replace('_', '-'), f'Claude role name differs: {name}')
            require(metadata.get('description') == native.get('description') and
                    body == native.get('developer_instructions', '').strip(),
                    f'Claude role instructions differ: {name}')
    require({p.resolve() for p in (ROOT / '.codex/agents').glob('*.toml')} == native_paths,
            'Unregistered native role file')
    require({p.resolve() for p in (ROOT / '.claude/agents').glob('*.md')} == claude_paths,
            'Unregistered Claude role file')

    for name, server in config.get('mcp_servers', {}).items():
        require(bool(server.get('url')) != bool(server.get('command')),
                f'MCP server {name} needs exactly one transport: url or command')
    claude = json.loads((ROOT / '.mcp.json').read_text())['mcpServers']['ai-game-developer']
    require(claude.get('type') == 'http' and
            claude.get('url') == config['mcp_servers']['ai-game-developer'].get('url'),
            'Claude/Codex Unity MCP endpoints differ')

    check_mcp_settings(staged_mcp)

    catalog = json.loads((ROOT / 'docs/packages/catalog.json').read_text())['packages']
    ids = [p['id'] for p in catalog]
    require(len(set(ids)) == len(ids), 'Duplicate package IDs in discovery catalog')
    for package in catalog:
        local_file(ROOT / 'docs/packages', package['quickstart'])
    release = json.loads((ROOT / 'docs/packages/release-preparation.json').read_text())
    candidates = {p['package']: p for p in release['packages']}
    for package in catalog:
        candidate = package.get('localReleaseCandidate')
        if candidate:
            recorded = candidates.get(package['id'], {})
            require(all(candidate.get(k) == recorded.get(k) for k in ('version', 'commit', 'publicationStatus')),
                    f'Local release metadata differs: {package["id"]}')
    pinned = json.loads((ROOT / 'docs/packages/preset-sources.json').read_text())
    packages = ROOT / 'Packages'
    manifest = json.loads((packages / 'manifest.json').read_text())['dependencies']
    lock = json.loads((packages / 'packages-lock.json').read_text())['dependencies']
    installed = {p['id']: p['installed'] for p in catalog if p.get('installed')}
    for path in packages.glob('*/package.json'):
        name = json.loads(path.read_text())['name']
        require(not name.startswith('com.dreamy.'), f'Embedded Dreamy package in template: {path}')
    for name in sorted(set(manifest) | set(lock) | set(installed)):
        if not name.startswith('com.dreamy.'):
            continue
        url = manifest.get(name, '')
        entry = lock.get(name, {})
        pin = pinned['packages'].get(name, {})
        revision = urlsplit(url).fragment
        require(url.startswith(f'https://github.com/Dreamy-Game-Foundation/{name}.git#') and
                revision in (pin.get('resolvedCommit'), 'v' + pin.get('version', '')) and
                url == installed.get(name) == pin.get('url') == entry.get('version'),
                f'Dreamy Git pin differs across manifest, lock, catalog or source snapshot: {name}')
        require(entry.get('source') == 'git' and entry.get('depth') == 0 and
                re.fullmatch(r'[a-f0-9]{40}', entry.get('hash', '')) and
                entry['hash'] == pin.get('resolvedCommit') and
                entry.get('dependencies') == pin.get('dependencies'),
                f'Dreamy lock source, commit or dependencies differ: {name}')
    presets = {}
    for path in (ROOT / 'docs/packages/manifest-presets').glob('*.json'):
        dependencies = json.loads(path.read_text())['dependencies']
        presets[path.stem] = dependencies
        for name, value in dependencies.items():
            require(not value.startswith('file:'), f'Local machine dependency in shared preset: {name}')
            if '.git' in value:
                revision = urlsplit(value).fragment
                require(bool(re.fullmatch(r'(?:[a-f0-9]{40}|v?\d+\.\d+\.\d+(?:[-+][A-Za-z0-9.-]+)?)', revision)),
                        f'Preset needs a commit or version tag, not a branch: {name}')
                pinned_source = pinned['packages'].get(name, {})
                require(pinned_source.get('url') == value, f'Pinned source snapshot differs: {path.stem}/{name}')
                require(bool(re.fullmatch(r'[a-f0-9]{40}', pinned_source.get('resolvedCommit', ''))),
                        f'Missing resolved Git revision: {name}')
                required = set(pinned_source.get('dependencies', {})) | set(pinned.get('extraConsumerRequirements', {}).get(name, []))
                for dependency in required:
                    if not dependency.startswith('com.unity.') or dependency in pinned.get('extraConsumerRequirements', {}).get(name, []):
                        require(dependency in dependencies,
                                f'Missing explicit Git/consumer dependency: {path.stem}/{name} -> {dependency}')
    require(set(presets) == {'foundation', 'ui', 'economy'}, 'Unexpected package preset selection')
    for smaller, larger in (('foundation', 'ui'), ('ui', 'economy')):
        require(all(presets[larger].get(k) == v for k, v in presets[smaller].items()),
                f'Preset dependency/pin drift: {smaller} -> {larger}')

    # Check repository-local inline Markdown links, ignoring examples in code fences.
    documents = {ROOT / p for p in ('AGENTS.md', 'CLAUDE.md', 'README.md')}
    for folder in (ROOT / 'docs', source, target):
        documents.update(folder.rglob('*.md'))
    for path in sorted(documents):
        text = re.sub(r'(?ms)^(`{3,}|~{3,})[^\n]*\n.*?^\1[^\n]*$', '', path.read_text())
        for raw in re.findall(r'\]\((<[^>]+>|[^)]+)\)', text):
            link = urlsplit(raw.strip('<>'))
            if link.scheme or link.netloc or not link.path:
                continue
            local_file(path.parent, unquote(link.path), file_only=False)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--staged-mcp', action='store_true',
                        help='Check MCP defines in the Git index. Other checks use the working tree.')
    args = parser.parse_args()
    try:
        check(args.staged_mcp)
    except (OSError, ValueError, KeyError, TypeError, subprocess.CalledProcessError) as exception:
        errors.append(f'Cannot inspect AI documentation/config: {exception}')
    if errors:
        for error in errors:
            print('FAIL:', error, file=sys.stderr)
        raise SystemExit(1)
    print('PASS: AI docs links, skill/agent copies, MCP transports and catalog references.')
    print('Structural checks only; no Unity, network, model calls or file changes.')
