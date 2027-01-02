---
name: cocos-mini-game
description: 用 Cocos Creator 3.8+ 与 TypeScript 策划、开发、迁移和发布 2D 微信或抖音小游戏。适用于首关互动、批量扩关、重玩与存档迁移、收藏成就、场景透视、Blender 角色动作、车辆转向、风吹云叶、分层降雨与山雾、流水与半浸水、礁岸浪花与船舷反光、烟花与火焰、飞行动物与丁达尔光束、背景音乐与环境音量、好友转发与游戏圈按钮、激励广告、分包性能、真机排错、微信代码加固与提审。支持 AI 全程开发与已有项目局部优化，普通小程序页面和纯 Web 业务不适用。
---

# Cocos Creator 微信与抖音小游戏

先锁定用户要的结果、目标平台和现有工程。只做已请求的阶段。全程委托时由 AI 推进策划、素材、代码、测试与交付，让用户把时间用在创意、试玩和验收上。既有决定直接沿用。

策划与评审可只读。核对版本、政策和 SDK 需联网，构建需匹配版 Creator，平台联调需对应工具和设备。通用验包脚本用 Python 3.10+ 标准库，微信加固预检用 Node.js 22.18+ 内置模块。

## 从任务进入

| 当前请求 | 先读 | 交付边界 |
| --- | --- | --- |
| 只有主题、想找方向 | [趋势调研](references/trend-research.md)、[玩法提案](references/game-concept.md) | 2–3 个有实质区别的方案、证据、风险和一项推荐。玩法已定则跳过 |
| 新游戏、AI 全程开发、第一阶段计划 | [九阶段 AI 开发流程与立项模板](references/ai-production.md)、[技术选型](references/tech-stack.md) | 先给项目摘要、商业化取舍、首阶段清单。只要方案就停在方案 |
| 评估引擎、迁移 Canvas、升级工具链 | [技术选型](references/tech-stack.md)、[工程结构](references/project-structure.md) | 先核对原型和依赖，比较同一段玩法。只问选型不改代码 |
| PRD、进度、任务拆解 | [PRD 模板](references/prd-template.md)、[项目计划](references/project-planning.md)、[准备度](references/project-readiness-and-compliance.md) | 完整项目在 `docs/game/` 维护 PRD、progress、tasks 三份 Markdown。局部任务只更新受影响记录 |
| 首关吸引力、扩关、重复物品、重玩、计时、提示、徽章成就、存档位置或迁移 | [关卡与存档](references/level-design-and-saves.md) | 按稳定场景 ID 保留旧记录。先确认是咨询、调序还是改内容，不动真实玩家存档 |
| Blender 建模、动物独立行为、转身重影、步态和过桥穿模 | [模型与动作](references/blender-animation.md)、[支撑与遮挡](references/scene-contact.md) | 检查真实姿态、承重和完整轮廓。用可复现的资产接入游戏，区分离线渲染和 MCP 连通 |
| 溪流、瀑布、水面交互或流水动效提示词 | [流水动效](references/water-flow.md) | 只要提示词时给一段可复制文本。开发时按地形设计流向，用连续画面验收 |
| 降雨、山谷云雾、屋檐切云、岩石过水、礁岸浪花、船舷反光 | [天气与水面遮挡](references/weather-and-water.md) | 逐层定位静态残影和重复动效，分别验证运动区、遮挡边缘与静止区 |
| 水色、浅海、岸边白沫、半浸水、水下折射、像素沙滩或踩浪 | [水深、岸线与像素海滩](references/shore-and-underwater.md) | 先区分水下视角、近岸水面和角色交互。按需选择，不强制切换画风 |
| 烟花、礼花、通关庆典 | [实时烟花](references/fireworks.md) | 检查静态残影，验证升空、爆发、衰落和空场。仅需文案时不改工程 |
| 炊烟、蒸汽、篝火、炉火、动物呼吸或相关提示词 | [烟、火与动物呼吸](references/smoke-fire-breathing.md) | 先区分活动部位和固定参照物。按指定范围调整，只要提示词时不改工程 |
| 蝴蝶飞远再返回、飞鸟、流星、云层、树叶、风车、灯光与丁达尔现象 | [自然动效](references/nature-motion.md) | 按原画和景深确定前后关系，保护固定参照物 |
| 树叶简陋、叶片过细、植被突兀、背景拉扯、Blender 枝叶重建 | [植被分层与原画对照](references/foliage.md) | 先比静态轮廓，再查支点、光影和风动。分别验收空底景、静止合成与完整周期 |
| 好友分享、来访试玩、游戏圈原生入口与画布按钮 | [微信小游戏](references/wechat-mini-game.md) | 区分转发、朋友圈和游戏圈，隔离试玩进度，验证卡图、点击区、宿主叠层、冷启动与热恢复 |
| 贴纸摆放、空间透视、布褶与花纹、动物接地、车辆行驶与转弯 | [场景透视与接触](references/scene-contact.md) | 先找支撑面、遮挡和运动路径，再改图像与判定。保留已获得的进度 |
| 关卡、触控、其他动画、内存、黑屏 | [Cocos 实战](references/cocos-architecture.md)、[构建排错](references/build-and-validation.md) | 先复现，改动后在相同条件回归 |
| 美术、Sound 音效、免费商用素材、环境声、独立音量或无声 | [素材与音频](references/assets-and-audio.md) | 区分素材取得和实际播放来源。按需制作或核验许可，接入后验证各路声音、切关、打断与恢复 |
| SDK、复访、广告、服务端 | [平台适配](references/platform-adapter.md)，按需读 [IAA](references/iaa-ads.md)、[后端](references/backend-and-data.md) | 按目标实现，区分模拟与真实能力 |
| 同类问题全量检查、百关试玩、录制、性能与归档验证 | [批量验收](references/scene-regression.md) | 清点受影响场景，对照实际画面、输入、时序、内存和交付件，报告覆盖范围 |
| 微信 JS 加固、codeFortify、混淆水印、加固后映射或仅本地预检 | [加固流程](references/wechat-code-protection.md)、[只读检查器](scripts/check_fortify.cjs) | 仅本地时，外置配置、冻结原包并比较副本。未经授权不触发远程处理 |
| 构建、真机、上传、审核或发布 | [构建验证](references/build-and-validation.md)、[发布与运营](references/release-and-operations.md) | 交付可复现的目标包和分阶段证据，仅执行已授权的外部操作 |

涉及平台时再读 [微信](references/wechat-mini-game.md) 或 [抖音](references/douyin-mini-game.md)。用户说“小程序游戏”时检查实际应用类型、入口文件和后台类目。`game.js`、`game.json` 与小游戏 API 是线索，不能只凭 Canvas 判定。只做单端时不强加另一端。

## 开发顺序

1. **检查现状。** 读取项目说明、未提交改动、精确引擎版本、目录、启动场景、锁文件与工具。先复现现有玩法。保留用户改动、资源 UUID 和原版可玩入口。新项目按[目录规范](references/project-structure.md)选根目录。
2. **核对依据。** 通过[官方资料索引](references/official-docs.md)打开对应原文。涉及时效性的建议，在结论旁附官方链接、适用版本或宿主和核对日期。把实测、文档规定与建议分开。打不开就标明待核验。
3. **只确认会改变结果的事项。** 已有授权就继续。缺少 AppID、广告位或设备时并行做离线玩法、测试和可识别的开发模拟。远程加固、外部上传、提审、付费、发布、修改线上配置各按授权范围执行。账号扫码与身份核验由用户完成。
4. **先跑通一局。** 从启动到真实输入、结算、重玩、恢复。对已确认的商业化从首阶段设计奖励和失败路径。验证首关后用第二关检验复用，再扩内容。不要为未来功能预建空模块。
5. **用结果驱动下一步。** 按任务实施、检验、记录、继续。完整项目同步 `docs/game/PRD.md`、`progress.md` 和 `tasks.md`。发现阻塞就标明恢复条件，推进不依赖它的工作。只在需求和风险确实变化时重新决策。

## 交付

只问位置、建议或提示词时，直接回答所问内容。实施任务先给可用结果和最短验证方法，再报变更位置、复现步骤和已知限制。证据按 **逻辑测试 → 可玩构建 → 平台工具 → 真机 → 上传 → 过审 → 上线** 分层，分别写通过、失败、未执行或受阻。概念图不能当运行截图，模拟广告不能当真实收益，构建成功不能当上线。
