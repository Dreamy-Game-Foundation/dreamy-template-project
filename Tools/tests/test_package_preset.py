"""Manifest mutation regressions; temporary projects only, no Unity/network."""
import json
from pathlib import Path
import runpy
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / 'Tools/apply-package-preset.py'
MERGE = runpy.run_path(str(SCRIPT))['merge']


class PackagePresetTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory(prefix='dreamy-preset-check-')
        self.addCleanup(self.temporary.cleanup)
        self.project = Path(self.temporary.name) / 'Game with spaces'
        self.packages = self.project / 'Packages'
        self.packages.mkdir(parents=True)
        self.path = self.packages / 'manifest.json'
        self.manifest = {
            'dependencies': {'com.unity.test-framework': '1.6.0'},
            'scopedRegistries': [{'name': 'OpenUPM', 'url': 'https://package.openupm.com',
                                  'scopes': ['com.ivanmurzak']}],
            'testables': ['com.game.tests']}
        self.path.write_text(json.dumps(self.manifest))
        self.lock = self.packages / 'packages-lock.json'
        self.lock.write_text('{"keep":"Unity owns this"}\n')
        self.deps = json.loads((ROOT / 'docs/packages/manifest-presets/economy.json').read_text())['dependencies']

    def cli(self, *arguments):
        return subprocess.run([sys.executable, str(SCRIPT), '--preset', 'economy',
                               '--project', str(self.project), *arguments], capture_output=True, text=True)

    def test_preview_does_not_write_and_apply_preserves_unrelated_settings_and_lock(self):
        before = {p.name: p.read_bytes() for p in self.packages.iterdir()}
        self.assertEqual(self.cli().returncode, 0)
        self.assertEqual(before, {p.name: p.read_bytes() for p in self.packages.iterdir()})
        result = self.cli('--apply')
        self.assertEqual(result.returncode, 0, result.stderr)
        after = json.loads(self.path.read_text())
        self.assertEqual(after['testables'], self.manifest['testables'])
        self.assertEqual(after['scopedRegistries'], self.manifest['scopedRegistries'])
        self.assertEqual(after['dependencies'], dict(self.manifest['dependencies'], **self.deps))
        self.assertEqual(self.lock.read_bytes(), before['packages-lock.json'])
        self.assertEqual(set(p.name for p in self.packages.iterdir()), set(before))
        first = self.path.read_bytes()
        self.assertEqual(self.cli('--apply').returncode, 0)
        self.assertEqual(self.path.read_bytes(), first)

    def test_conflict_fails_without_write_and_only_explicit_replacement_is_allowed(self):
        self.manifest['dependencies']['com.dreamy.core'] = 'file:my-core'
        self.path.write_text(json.dumps(self.manifest))
        before = self.path.read_bytes()
        self.assertNotEqual(self.cli('--apply').returncode, 0)
        self.assertEqual(self.path.read_bytes(), before)
        result = self.cli('--apply', '--replace', 'com.dreamy.core')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(self.path.read_text())['dependencies']['com.dreamy.core'], self.deps['com.dreamy.core'])

    def test_ssh_changes_only_dreamy_urls_and_keeps_pins(self):
        result, _ = MERGE(self.manifest, self.deps, set(), 'ssh', self.packages)
        for name, value in self.deps.items():
            expected = value.replace('https://github.com/', 'ssh://git@github.com/', 1) if name.startswith('com.dreamy.') else value
            self.assertEqual(result['dependencies'][name], expected)

    def test_embedded_package_cannot_be_silently_shadowed(self):
        for folder in ('com.dreamy.ui', 'CustomUI'):
            with self.subTest(folder=folder):
                embedded = self.packages / folder
                embedded.mkdir()
                (embedded / 'package.json').write_text('{"name":"com.dreamy.ui"}')
                try:
                    before = self.path.read_bytes()
                    result = self.cli('--apply')
                    self.assertNotEqual(result.returncode, 0)
                    self.assertIn('Embedded package', result.stderr)
                    self.assertEqual(self.path.read_bytes(), before)
                finally:
                    (embedded / 'package.json').unlink()
                    embedded.rmdir()

    def test_old_dreamy_registry_scope_is_rejected(self):
        self.manifest['scopedRegistries'][0]['scopes'].append('com.dreamy')
        with self.assertRaisesRegex(ValueError, 'registry scope'):
            MERGE(self.manifest, self.deps, set(), 'https', self.packages)

    def test_open_editor_is_rejected_before_write(self):
        (self.project / 'Temp').mkdir()
        (self.project / 'Temp/UnityLockfile').touch()
        before = self.path.read_bytes()
        result = self.cli('--apply')
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('Close the target Unity Editor', result.stderr)
        self.assertEqual(self.path.read_bytes(), before)

    def test_unknown_replacements_and_unpinned_or_local_presets_fail(self):
        for deps, replacements in ((self.deps, {'com.game.unrelated'}),
                                   ({'com.dreamy.core': 'file:local'}, set()),
                                   ({'com.dreamy.core': 'https://github.com/org/core.git'}, set())):
            with self.subTest(deps=deps, replacements=replacements), self.assertRaises(ValueError):
                MERGE(self.manifest, deps, replacements, 'https', self.packages)
        for manifest in ([], {'dependencies': []}):
            with self.subTest(manifest=manifest), self.assertRaises(ValueError):
                MERGE(manifest, self.deps, set(), 'https', self.packages)


if __name__ == '__main__':
    unittest.main()
