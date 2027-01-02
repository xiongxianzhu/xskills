"""Offline tests for the distributed Creator skill and its read-only CLI."""
import json
from pathlib import Path
import shutil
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

class CocosReferenceTests(unittest.TestCase):
    def test_real_examples_have_unique_names_and_assertions(self):
        definitions = json.loads((SKILL / 'evals/evals.json').read_text(encoding='utf-8'))
        self.assertEqual(definitions['skill_name'], SKILL.name)
        rows = definitions['evals']
        for key in ('id', 'eval_name'):
            self.assertEqual(len(rows), len({item[key] for item in rows}))
        self.assertEqual({item['should_trigger'] for item in rows}, {True, False})
        for item in rows:
            self.assertTrue(item['prompt'].strip())
            self.assertTrue(item['expected_output'].strip())
            self.assertTrue(item['assertions'] and all(a.strip() for a in item['assertions']))


@unittest.skipUnless(shutil.which('node'), 'Node.js is required for local JS export checks')
class FortifyTests(unittest.TestCase):
    """Only synthetic files, no launch, remote service or account."""

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        base = Path(temp.name)
        self.root = base / '导出 copy'
        self.target = 'assets/main/index.js'
        self.config = base / 'code.fortify.config.json'
        self.snapshot = base / 'baseline.json'
        self.plan = {'obfuscation': {'tasks': [{'level': 3, 'files': [self.target]}]},
                     'watermark': {'files': [self.target]}, 'plugin_protect': {'files': []}}
        self.identity = 'wx0123456789abcdef'
        self.write_config()
        self.put('game.js', 'throw new Error("entry was executed")')
        self.put('game.json', {'deviceOrientation': 'portrait', 'subpackages': [{'root': 'sub/art/'}]})
        self.put('sub/art/game.js', 'void 0')
        self.put('project.config.json', {'compileType': 'game', 'appid': self.identity,
                                         'setting': {'urlCheck': True}})
        self.put('src/settings.json', {'CocosEngine': '3.8.8', 'launch': {'launchScene': 'scene'},
                                       'engine': {'platform': 'wechatgame', 'debug': False}})
        self.put(self.target, 'throw new Error("game ran"); /* eval( */')

    def write_config(self):
        self.config.write_text(json.dumps(self.plan), encoding='utf-8-sig')

    def put(self, name, data):
        file = self.root / name
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_text(data if isinstance(data, str) else json.dumps(data), encoding='utf-8')

    def check(self, *args, code=0):
        proc = subprocess.run(['node', str(SKILL / 'scripts/check_fortify.cjs'),
                               str(self.root), str(self.config), *map(str, args)],
                              capture_output=True, encoding='utf-8', timeout=15)
        self.assertEqual(proc.returncode, code, proc.stderr or proc.stdout)
        self.assertNotIn(self.identity, proc.stdout + proc.stderr)
        self.assertNotIn('FAKE_CREDENTIAL_FOR_TESTS', proc.stdout + proc.stderr)
        if code:
            self.assertFalse(proc.stdout)
            return proc.stderr
        return json.loads(proc.stdout)

    def freeze(self):
        frozen = self.check('--snapshot')
        self.snapshot.write_text(json.dumps(frozen), encoding='utf-8-sig')
        return frozen

    def test_offline_inventory_and_inactive_config(self):
        report = self.check()
        self.assertEqual(report['targets'][0]['evalOrWithText'], 1)
        self.assertEqual(report['mainBytes'] + report['subpackages'][0]['bytes'], report['payloadBytes'])
        self.assertTrue(report['warnings'])
        self.assertFalse(self.freeze()['configInGame'])
        self.check('--before', self.snapshot)
        self.assertFalse((self.root / self.config.name).exists())
        shutil.copyfile(self.config, self.root / self.config.name)
        self.check('--before', self.snapshot, code=1)

    def test_untrusted_paths_invalid_plans_and_sensitive_input(self):
        for value in ['../other.js', '/oops.js', 'C:/game.js', 'missing.js', '*.js', 'file.ts']:
            self.plan['obfuscation']['tasks'][0]['files'] = [value]
            self.write_config()
            self.check(code=1)
        self.plan['obfuscation']['tasks'] = [{'level': 1, 'files': [self.target]}] * 2
        self.write_config()
        self.check(code=1)
        self.plan['obfuscation']['tasks'] = [{'level': 4, 'files': [self.target]}]
        self.write_config()
        self.check(code=1)
        self.plan['obfuscation']['tasks'] = []
        self.write_config()
        self.put('secret/id_rsa.conf', 'FAKE_CREDENTIAL_FOR_TESTS')
        self.assertIn('密钥', self.check(code=1))
        (self.root / 'secret/id_rsa.conf').unlink()
        self.put('game.js', 'const appsecret = "FAKE_CREDENTIAL_FOR_TESTS"')
        self.assertIn('密钥', self.check(code=1))

    def test_frozen_export_and_fresh_map_required(self):
        self.freeze()
        self.check('--after', self.snapshot, code=1)
        self.put(self.target + '.map', {'version': 3, 'sources': ['a.js'], 'mappings': 'AAAA'})
        self.check('--after', self.snapshot, code=1)
        self.put(self.target, 'void 42')
        self.check('--before', self.snapshot, code=1)
        after = self.check('--after', self.snapshot)
        self.assertEqual(after['mode'], 'post-compare')
        self.assertGreater(after['mapBytes'], 0)
        self.put('sub/art/game.js', 'void 123')
        self.assertIn('非目标', self.check('--after', self.snapshot, code=1))

    def test_only_empty_additional_platform_controls_are_allowed(self):
        for key in ['anti_inject', 'platform_lock']:
            self.plan[key] = {'files': []}
            self.write_config()
            self.assertEqual(len(self.check()['targets']), 1)
            self.plan[key]['files'] = [self.target]
            self.write_config()
            self.assertIn('额外防护项', self.check(code=1))
            self.plan[key]['files'] = []

    def test_preexisting_map_cannot_be_reused(self):
        self.put(self.target + '.map', {'version': 3, 'sources': ['a.js'], 'mappings': 'AAAA'})
        self.freeze()
        self.put(self.target, 'void 43')
        self.assertIn('未更新', self.check('--after', self.snapshot, code=1))
        self.put(self.target + '.map', {'version': 3, 'sources': [], 'mappings': ''})
        self.assertIn('映射', self.check('--after', self.snapshot, code=1))
