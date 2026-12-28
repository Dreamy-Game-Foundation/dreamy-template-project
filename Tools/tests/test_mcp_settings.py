import importlib.util
import os
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch


class McpSettingsTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        script = Path(__file__).resolve().parents[1] / 'check-ai-docs.py'
        spec = importlib.util.spec_from_file_location('check_ai_docs', script)
        self.checks = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(self.checks)
        self.checks.ROOT = self.root
        self.settings = self.root / 'ProjectSettings/ProjectSettings.asset'
        self.settings.parent.mkdir()
        self.dll = self.root / 'Assets/Plugins/NuGet/local.dll'
        self.dll.parent.mkdir(parents=True)

    def stage(self):
        # Keep Git commands inside the fixture even when launched with a custom index.
        env = patch.dict(os.environ, {k: v for k, v in os.environ.items()
                                     if not k.startswith('GIT_')}, clear=True)
        env.start()
        self.addCleanup(env.stop)
        subprocess.run(['git', 'init', '-q'], cwd=self.root, check=True)
        subprocess.run(['git', 'add', 'ProjectSettings/ProjectSettings.asset'],
                       cwd=self.root, check=True)

    def test_clone_without_dll_rejects_ready_flag(self):
        self.settings.write_text('    Android: SDK;UNITY_MCP_READY\n')
        self.checks.check_mcp_settings(staged=False)
        self.assertTrue(self.checks.errors)

    def test_local_dll_cannot_mask_staged_dependency_flag(self):
        self.settings.write_text('    iPhone: UNITY_MCP_DEPS_61;SDK\n')
        self.stage()
        self.dll.touch()
        self.checks.check_mcp_settings(staged=False)
        self.assertFalse(self.checks.errors)
        self.settings.write_text('    iPhone: SDK\n')
        self.checks.check_mcp_settings(staged=True)
        self.assertTrue(self.checks.errors)

    def test_local_restore_does_not_invalidate_clean_index(self):
        self.settings.write_text('    Standalone: SDK;MY_UNITY_MCP_READY\n')
        self.stage()
        self.settings.write_text('    Standalone: SDK;UNITY_MCP_READY;UNITY_MCP_DEPS_61\n')
        self.checks.check_mcp_settings(staged=True)
        self.assertFalse(self.checks.errors)
