"""Offline tests for the distributed Creator skill and its read-only CLI."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


SKILL = Path(__file__).resolve().parents[1] / 'skills' / 'cocos-mini-game'


class BuildTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name) / '小游戏 build'
        (self.root / 'src').mkdir(parents=True)
        (self.root / 'game.js').write_text('throw new Error("must not run")')
        self.write('game.json', {'deviceOrientation': 'portrait', 'subPackages': [{}]})
        self.write('project.config.json', {'appid': 'fixture-id'})
        self.settings = {'CocosEngine': '3.8.8', 'launch': {'launchScene': 'db://assets/Main.scene'},
                         'engine': {'platform': 'wechatgame', 'debug': False}}
        self.write('src/settings.json', self.settings)

    def write(self, filename, obj):
        (self.root / filename).write_text(json.dumps(obj), encoding='utf-8-sig')

    def check(self, *flags, target='wechatgame', code=0):
        proc = subprocess.run([sys.executable, str(SKILL / 'scripts/check_build.py'),
                               str(self.root), '--target', target, *flags],
                              capture_output=True, text=True)
        self.assertEqual(proc.returncode, code, proc.stderr or proc.stdout)
        self.assertNotIn('fixture-id', proc.stdout)
        return json.loads(proc.stdout)

    def test_candidate_and_wrong_export(self):
        result = self.check('--candidate', '--version', '3.8.8', '--orientation', 'portrait')
        self.assertEqual(result['declared_subpackages'], 1)
        self.assertEqual(result['errors'], [])
        self.assertEqual(result['directory_bytes_not_upload_size'],
                         sum(f.stat().st_size for f in self.root.rglob('*') if f.is_file()))
        self.check('--orientation', 'landscape', code=1)
        self.check('--version', '3.8.7', code=1)
        self.check(target='bytedance-mini-game', code=1)

    def test_placeholder_policy(self):
        for target, app in [('wechatgame', 'touristappid'), ('bytedance-mini-game', 'testappId')]:
            self.settings['engine']['platform'] = target
            self.write('src/settings.json', self.settings)
            self.write('project.config.json', {'appid': app})
            self.assertIn('AppID', self.check(target=target)['warnings'][0])
            self.assertIn('AppID', self.check('--candidate', target=target, code=1)['errors'][0])

    def test_invalid_or_partial_build(self):
        self.write('project.config.json', {'setting': {'urlCheck': False}, 'appid': 'fixture-id'})
        self.assertIn('URL', self.check('--candidate', code=1)['errors'][0])
        (self.root / 'game.json').write_text('{')
        self.write('src/settings.json', {'engine': None})
        (self.root / 'game.js').write_bytes(b'')
        result = self.check(code=1)
        self.assertTrue(any('game.js' in msg for msg in result['errors']))
        self.assertTrue(any('JSON' in msg for msg in result['errors']))

    def test_web_export(self):
        self.settings['engine'] = {'platform': 'web-mobile', 'debug': True}
        self.write('src/settings.json', self.settings)
        self.check(target='web-mobile', code=1)
        (self.root / 'index.html').write_text('<html></html>')
        self.assertTrue(self.check(target='web-mobile')['warnings'])
        self.check('--candidate', target='web-mobile', code=1)
