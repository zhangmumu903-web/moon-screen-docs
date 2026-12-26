"""Offline integration tests using only disposable Git repositories."""
import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

import collect


class RevisionSync(unittest.TestCase):
    def setUp(self):
        folder = self.enterContext(tempfile.TemporaryDirectory(dir=os.getenv('RUNNER_TEMP')))
        self.repo = Path(folder).resolve()
        self.out = self.repo / 'snapshot.json'
        environment = {k: v for k, v in os.environ.items() if not k.startswith('GIT_')}
        self.enterContext(patch.object(os, 'environ', {
            **environment,
            'GIT_ALLOW_PROTOCOL': 'file', 'GIT_CONFIG_GLOBAL': os.devnull,
            'GIT_CONFIG_NOSYSTEM': '1', 'RUNNER_TEMP': str(self.repo)
        }))
        self.enterContext(patch.object(collect, 'ROOT', self.repo))
        self.git('init', '-q', '-b', 'main')
        self.git('config', 'user.name', 'Fixture')
        self.git('config', 'user.email', 'private@example.invalid')
        (self.repo / 'lib').mkdir()
        self.first = self.commit_version('2.0.0')

    def git(self, *args):
        return subprocess.check_output(['git', *args], cwd=self.repo, env=os.environ,
                                       encoding='utf8').strip()

    def commit_version(self, version):
        source = ("// PRIVATE_SOURCE\n"
                  f"const String kMoonScreenVersion = '{version}';\n"
                  "const String kMoonScreenBuildNumber = '42';\n")
        (self.repo / 'lib/version.dart').write_text(source, encoding='utf8')
        (self.repo / 'pubspec.yaml').write_text(f'version: {version}+42\n', encoding='utf8')
        self.git('add', '--', 'lib/version.dart', 'pubspec.yaml')
        self.git('commit', '-qm', 'PRIVATE_COMMIT')
        return self.git('rev-parse', 'HEAD')

    def sync(self):
        self.assertTrue(collect.synchronize(self.repo.as_uri(), self.out))
        raw = self.out.read_text(encoding='utf8')
        self.assertNotRegex(raw, r'PRIVATE_|private@example|version\.dart|[a-f0-9]{40}')
        return json.loads(raw)

    def test_branch_and_version_lifecycle(self):
        self.sync()
        branch = 'feat/工时'
        self.git('branch', branch)
        added = self.sync()
        self.assertEqual(added['branches'][1]['name'], branch)
        self.assertIn(branch, added['changes'][0])
        self.git('switch', '-q', branch)
        second = self.commit_version('2.0.1')
        self.git('switch', '-q', 'main')
        updated = self.sync()['branches'][1]
        self.assertEqual((updated['sha'], updated['version'], updated['ahead']),
                         (second[:7], '2.0.1', 1))
        self.assertTrue(updated['consistent'])
        self.git('branch', '-qD', branch)
        removed = self.sync()
        self.assertEqual([r['name'] for r in removed['branches']], ['main'])
        self.assertIn(branch, removed['changes'][0])

    def test_annotated_tag_and_idempotence(self):
        self.git('tag', '-a', 'v2.0.0', '-m', 'PRIVATE_TAG')
        second = self.commit_version('2.0.1')
        self.assertEqual(self.sync()['tags'][0]['sha'], self.first[:7])
        self.git('tag', '-fa', 'v2.0.0', '-m', 'PRIVATE_TAG', second)
        moved = self.sync()['tags'][0]
        self.assertEqual((moved['sha'], moved['version']), (second[:7], '2.0.1'))
        before = self.out.read_bytes()
        for force in (False, True):
            self.assertFalse(collect.synchronize(self.repo.as_uri(), self.out, force=force))
            self.assertEqual(self.out.read_bytes(), before)
        self.git('tag', '-d', 'v2.0.0')
        self.assertEqual(self.sync()['tags'], [])

    def test_cloud_provenance_is_stable_until_a_change(self):
        self.sync()
        with patch.dict(os.environ, MOON_CAPTURE_RUN='112'):
            self.assertEqual(self.sync()['captureRun'], '112')
        before = self.out.read_bytes()
        with patch.dict(os.environ, MOON_CAPTURE_RUN='113'):
            self.assertFalse(collect.synchronize(self.repo.as_uri(), self.out, force=True))
            self.assertEqual(self.out.read_bytes(), before)
            self.commit_version('2.0.2')
            self.assertEqual(self.sync()['captureRun'], '113')

    def test_rejected_version_preserves_snapshot(self):
        self.sync()
        before = self.out.read_bytes()
        self.commit_version('2.0.1-192.0.2.45')
        with self.assertRaises(collect.SyncError) as error:
            collect.synchronize(self.repo.as_uri(), self.out)
        self.assertNotIn('192.0.2.45', str(error.exception))
        self.assertEqual(self.out.read_bytes(), before)

    def test_rejected_name_preserves_snapshot(self):
        self.sync()
        before = self.out.read_bytes()
        self.git('branch', 'feat/PRIVATE_unsafe@example.invalid')
        with self.assertRaises(collect.SyncError) as error:
            collect.synchronize(self.repo.as_uri(), self.out)
        self.assertNotIn('PRIVATE_', str(error.exception))
        self.assertEqual(self.out.read_bytes(), before)


if __name__ == '__main__':
    unittest.main()
