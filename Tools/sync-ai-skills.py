#!/usr/bin/env python3
"""Generate portable Claude skill copies from the installed Codex skill source."""
import argparse
import json
import shutil
from pathlib import Path

root = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--check', action='store_true')
args = parser.parse_args()
source, target = root / '.agents/skills', root / '.claude/skills'
errors = []
selection = json.loads((root / '.agents/toolkit-source.json').read_text())
managed_names = set(selection['defaultSkills']) | set(selection['optionalGuides'])
source_names = {p.name for p in source.iterdir() if (p / 'SKILL.md').is_file()}
if source_names != set(selection['defaultSkills']):
    raise SystemExit('Installed default skills differ from toolkit-source.json.')
# Remove only obsolete copies managed by this project; preserve unknown additions.
if target.exists():
    for destination in sorted(target.iterdir()):
        if destination.name in source_names or not destination.is_dir():
            continue
        if destination.name not in managed_names:
            errors.append('unmanaged Claude skill: ' + destination.name)
        elif args.check:
            errors.append('obsolete generated skill: ' + destination.name)
        else:
            shutil.rmtree(destination)
for skill in sorted(source.iterdir()):
    if not (skill / 'SKILL.md').is_file():
        continue
    destination = target / skill.name
    for path in skill.rglob('*'):
        if not path.is_file():
            continue
        copy = destination / path.relative_to(skill)
        if args.check:
            if not copy.is_file() or copy.read_bytes() != path.read_bytes():
                errors.append(str(copy.relative_to(root)))
        else:
            copy.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(path, copy)
    if destination.exists():
        for copy in destination.rglob('*'):
            if copy.is_file() and not (skill / copy.relative_to(destination)).is_file():
                if args.check:
                    errors.append('stale generated file: ' + str(copy.relative_to(root)))
                else:
                    copy.unlink()
if errors:
    raise SystemExit('\n'.join(errors))
print('Claude skill copies match installed sources.' if args.check else 'Claude skill copies generated.')
