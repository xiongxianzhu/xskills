// Read-only, offline checks for a Cocos Creator 3.8 WeChat game export.
// Built-in Node modules only. Never start the IDE, evaluate a game or contact a service.
'use strict'
const fs = require('node:fs')
const path = require('node:path')
const { Script } = require('node:vm')
const { createHash } = require('node:crypto')

const configName = 'code.fortify.config.json'
const sensitive = /-----BEGIN [A-Z ]*PRIVATE KEY-----|\[\s*private_key\s*\]|["']?(?:appsecret|private_key)["']?\s*[:=]\s*["'][^'"]{12,}/i
const sha = data => createHash('sha256').update(data).digest('hex')
function requireThat(ok, message) {
  if (!ok) throw new Error(message)
}
function regular(file) {
  const st = fs.lstatSync(file)
  requireThat(st.isFile() && !st.isSymbolicLink(), '需要普通文件，拒绝链接或特殊文件')
  return fs.readFileSync(file)
}
function parse(bytes, name) {
  try {
    const data = JSON.parse(bytes.toString('utf8').replace(/^\uFEFF/, ''))
    if (data && typeof data === 'object' && !Array.isArray(data)) return data
  } catch {}
  throw new Error(name + ' 必须是有效的 JSON 对象')
}
function safePath(name) {
  requireThat(typeof name === 'string' && name.length && !/[\\:"*?<>|\x00-\x1f]/.test(name)
    && name.split('/').every(s => s && !/[\s.]$/.test(s) && s !== '..' && s !== '.'),
    '文件路径必须是使用 / 的相对路径，禁止回退、绝对路径和通配符')
  return name
}
function inventory(dir) {
  const root = path.resolve(dir)
  const files = new Map(), seen = new Set()
  function visit(folder, prefix) {
    const st = fs.lstatSync(folder)
    requireThat(st.isDirectory() && !st.isSymbolicLink(), '拒绝链接目录或不存在的构建目录')
    for (const name of fs.readdirSync(folder).sort()) {
      const rel = safePath(prefix + name)
      requireThat(!seen.has(rel.toLowerCase()), '存在仅大小写不同的同名文件')
      seen.add(rel.toLowerCase())
      const file = path.join(folder, name)
      const info = fs.lstatSync(file)
      requireThat(!info.isSymbolicLink() && (info.isFile() || info.isDirectory()), '拒绝链接或特殊文件 ' + rel)
      requireThat(!/^(?:\.git|\.env(?:\..*)?|\.npmrc|id_(?:rsa|ed25519)(?:\..*)?|project\.private\.config\.json|.*\.(?:pem|key|p12|pfx|jks|keystore))$/i.test(name),
        '导出中含本机配置或疑似密钥文件，请移出候选副本后复查 ' + rel)
      if (info.isDirectory()) visit(file, rel + '/')
      else files.set(rel, file)
    }
  }
  visit(root, '')
  return files
}
function targets(config, files) {
  const list = new Map()
  function allowed(obj, keys) {
    requireThat(obj && typeof obj === 'object' && !Array.isArray(obj)
      && Object.keys(obj).every(k => keys.includes(k)), '配置含当前检查器无法识别的选项，请对照官方插件复核')
  }
  function add(names, field, val) {
    requireThat(Array.isArray(names), field + ' 的 files 应为数组')
    for (const name of names) {
      safePath(name)
      requireThat(name.endsWith('.js') && files.has(name), '目标必须是包内真实的 .js 文件 ' + name)
      if (!list.has(name)) list.set(name, { path: name, level: 0, watermark: false })
      const row = list.get(name)
      requireThat(!row[field], '同一文件重复指定了 ' + field + ' ' + name)
      row[field] = val
    }
  }
  // The current developer-tools template also emits two disabled sections.
  // Recognise their empty lists, never silently approve additional targets.
  const unused = ['plugin_protect', 'anti_inject', 'platform_lock']
  allowed(config, [...unused, 'watermark', 'obfuscation'])
  for (const key of unused) {
    if (!Object.hasOwn(config, key)) continue
    allowed(config[key], ['name', 'files'])
    const names = config[key].files
    requireThat(Array.isArray(names) && names.length === 0, '本检查器只核对混淆与水印，无法验证额外防护项 ' + key)
  }
  if ('watermark' in config) {
    allowed(config.watermark, ['name', 'files'])
    add(config.watermark.files, 'watermark', true)
  }
  if ('obfuscation' in config) {
    allowed(config.obfuscation, ['name', 'tasks'])
    requireThat(Array.isArray(config.obfuscation.tasks), '缺少 obfuscation.tasks')
    for (const task of config.obfuscation.tasks) {
      allowed(task, ['level', 'files'])
      requireThat([1, 2, 3].includes(task.level), '混淆等级必须为数字 1、2 或 3')
      add(task.files, 'level', task.level)
    }
  }
  requireThat(list.size, '未指定任何加固目标')
  return list
}
function validMap(data, depth = 0) {
  if (depth > 4 || data?.version !== 3) return false
  if (Array.isArray(data.sections)) {
    return data.sections.length > 0 && data.sections.every(s => validMap(s?.map, depth + 1))
  }
  return Array.isArray(data.sources) && data.sources.some(s => typeof s === 'string' && s.trim())
    && typeof data.mappings === 'string' && /[A-Za-z0-9+/]/.test(data.mappings)
}
function reviewSyntax(bytes, row, after, warnings) {
  const text = bytes.toString('utf8')
  requireThat(text.trim().length, '加固目标为空 ' + row.path)
  try {
    // Compile as a classic script; never call runInContext or import the export.
    new Script(text, { filename: row.path, displayErrors: false })
  } catch {
    throw new Error('无法按普通 JS 脚本解析，请核对目标和构建格式 ' + row.path)
  }
  if (after) return
  // These are conservative text signals, not a full dependency or TDZ analysis.
  const count = re => (text.match(re) || []).length
  row.evalOrWithText = count(/\b(?:eval|with)\s*\(/g)
  row.nameReads = count(/\.\s*name\b|\[\s*['"]name['"]\s*\]/g)
  row.reflectText = count(/\.\s*toString\s*\(|\bgetOwnPropertyDescriptor\s*\(/g)
  if (row.evalOrWithText) warnings.push(row.path + ' 命中 eval 或 with 字样，请逐处区分代码、注释和字符串')
  if (row.nameReads || row.reflectText) warnings.push(row.path + ' 需要区分普通数据字段和对函数名、类名、函数源码的依赖')
  if (row.watermark && bytes.length < 20 * 1024) warnings.push(row.path + ' 小于约 20 KB，请确认水印是否被平台忽略')
  if (/^(?:cocos-js\/|src\/|(?:web|engine)-adapter\.js$|game\.js$)/.test(row.path)) {
    warnings.push(row.path + ' 可能是引擎或入口，先确认是否需要处理')
  }
}
function inspect(root, configPath, baseline = null) {
  const warnings = [], files = inventory(root)
  function read(name) {
    requireThat(files.has(name), '缺少构建文件 ' + name)
    return regular(files.get(name))
  }
  const config = regular(configPath), configHash = sha(config)
  requireThat(!sensitive.test(config.toString('utf8')), '配置不应包含密钥')
  if (files.has(configName)) {
    requireThat(sha(read(configName)) === configHash, '导出目录内的加固配置与指定配置不同')
    warnings.push('包内已有加固配置。加载官方插件时，编译或上传可能触发远程加固')
  }
  const chosen = targets(parse(config, configName), files)
  const game = parse(read('game.json'), 'game.json')
  const project = parse(read('project.config.json'), 'project.config.json')
  const settings = parse(read('src/settings.json'), 'src/settings.json')
  requireThat(read('game.js').length > 0 && project.compileType === 'game' && settings.engine?.platform === 'wechatgame',
    '请选择实际的 Creator 微信小游戏导出目录')
  requireThat(settings.engine.debug === false && !!settings.launch?.launchScene, '未确认正式模式或入口场景')
  requireThat(typeof project.appid === 'string' && /^wx[0-9a-f]{16}$/i.test(project.appid),
    'AppID 缺失或格式异常，预检不验证账号归属')
  requireThat(project.setting?.urlCheck !== false, '候选包关闭了域名校验')
  requireThat(game.subpackages == null || game.subPackages == null, '存在两份分包配置，请复核导出')
  const packs = game.subpackages ?? game.subPackages ?? []
  requireThat(Array.isArray(packs), '无法读取分包配置')
  const groups = packs.map(p => {
    requireThat(typeof p?.root === 'string', '分包路径无效')
    const prefix = safePath(p.root.replace(/\/$/, ''))
    const single = prefix.endsWith('.js')
    const entry = single ? prefix : prefix + '/game.js'
    requireThat(files.has(entry) && read(entry).length, '分包入口缺失或为空 ' + prefix)
    return { root: prefix, single, bytes: 0 }
  })
  const hashes = Object.create(null)
  let raw = 0, main = 0, maps = 0, js = 0, delta = 0
  const modules = []
  for (const [name, file] of files) {
    const bytes = regular(file)
    if (/\.(?:[mc]?js|json|txt|ts|map|ini|conf|config|env|yaml|yml|xml|log|toml)$/i.test(name) || !bytes.subarray(0, 1024).includes(0)) {
      const s = bytes.toString('utf8')
      requireThat(!sensitive.test(s),
        '疑似内嵌密钥，未输出内容，请手工排查 ' + name)
      if (/\.js$/i.test(name)) {
        js++
        const count = (s.match(/System\.register\(["']chunks:\/\/\/_virtual\/[^"']+\.ts["']/g) || []).length
        if (count) modules.push({ path: name, count, targeted: chosen.has(name) })
      }
    }
    raw += bytes.length
    if (name === configName) continue
    hashes[name] = sha(bytes)
    if (name.endsWith('.js.map')) { maps += bytes.length; continue }
    const found = groups.filter(g => g.single ? g.root === name : name.startsWith(g.root + '/'))
    requireThat(found.length <= 1, '存在重叠分包路径 ' + name)
    if (found.length) found[0].bytes += bytes.length
    else main += bytes.length
    const row = chosen.get(name)
    if (!row) continue
    row.bytes = bytes.length
    row.sha256 = hashes[name]
    reviewSyntax(bytes, row, !!baseline, warnings)
    if (baseline) {
      const map = name + '.map'
      requireThat(validMap(parse(read(map), map)), '映射未通过基本格式检查 ' + map)
      row.mapBytes = fs.statSync(files.get(map)).size
    } else if (files.has(name + '.map')) {
      warnings.push('加固前已有同名映射，请核对来源和保密范围 ' + name)
    }
  }
  requireThat(groups.every(g => g.bytes > 0), '存在空分包')
  if (!baseline && modules.some(m => !m.targeted)) warnings.push('另有未选中的 TS 注册模块，请区分业务代码与框架代码')
  if (baseline) {
    requireThat(baseline.format === 1 && baseline.configHash === configHash &&
      baseline.files && typeof baseline.files === 'object' && !Array.isArray(baseline.files)
      && Number.isSafeInteger(baseline.payloadBytes) && baseline.payloadBytes > 0
      && Object.keys(baseline.files).length && Object.values(baseline.files).every(d => /^[a-f0-9]{64}$/.test(d)),
      '基线与配置不匹配')
    const old = baseline.files
    for (const name of new Set([...Object.keys(old), ...Object.keys(hashes)])) {
      safePath(name)
      const target = chosen.has(name)
      const related = name.endsWith('.js.map') && chosen.has(name.slice(0, -4))
      if (target || related) {
        requireThat(!target || Object.hasOwn(old, name), '目标不存在于原包 ' + name)
        requireThat(old[name] !== hashes[name], '目标脚本或配套映射未更新 ' + name)
      } else requireThat(old[name] === hashes[name], '非目标文件增删或变化 ' + name)
    }
    delta = raw - maps - (files.has(configName) ? config.length : 0) - baseline.payloadBytes
    requireThat(Number.isSafeInteger(delta), '基线缺少体积信息')
  }
  const payloadBytes = raw - maps - (files.has(configName) ? config.length : 0)
  const report = {
    mode: baseline ? 'post-compare' : 'offline-preflight',
    verification: '仅本地检查，不验证平台加固状态、账号权限、实际上传体积和运行效果',
    creator: settings.CocosEngine, orientation: game.deviceOrientation,
    totalFiles: files.size, javascriptFiles: js, directoryBytes: raw, payloadBytes,
    mainBytes: main, subpackages: groups, mapBytes: maps,
    targets: Array.from(chosen.values()), modules, warnings
  }
  if (baseline) report.deltaBytes = delta
  return { report, baseline: { format: 1, configHash, configInGame: files.has(configName), payloadBytes, files: hashes } }
}
function confirmBaseline(actual, expected) {
  requireThat(expected?.format === 1 && actual.configHash === expected.configHash &&
    actual.configInGame === expected.configInGame &&
    actual.payloadBytes === expected.payloadBytes && expected.files &&
    Object.keys(actual.files).length === Object.keys(expected.files).length &&
    Object.entries(actual.files).every(([name, value]) => expected.files[name] === value),
    '原包与基线不一致，请从可信的同一批次重新准备')
}
module.exports = { inspect, parse, regular, configName, confirmBaseline }
if (require.main === module) {
  const [root, config, flag, snapshot, ...extra] = process.argv.slice(2)
  if (!root || !config || extra.length || (flag !== undefined && !(
    (['--before','--after'].includes(flag) && snapshot) || (flag === '--snapshot' && !snapshot)
  ))) {
    console.error('用法  node check_fortify.cjs <微信导出目录> <配置文件> [--snapshot | --before <原包基线> | --after <原包基线>]')
    process.exitCode = root === '--help' ? 0 : 2
  } else try {
    const frozen = snapshot ? parse(regular(snapshot), 'baseline.json') : null
    const result = inspect(root, config, flag === '--after' ? frozen : null)
    if (flag === '--before') confirmBaseline(result.baseline, frozen)
    console.log(JSON.stringify(flag === '--snapshot' ? result.baseline : result.report, null, 2))
  } catch (err) {
    console.error('本地检查未通过  ' + err.message)
    process.exitCode = 1
  }
}
