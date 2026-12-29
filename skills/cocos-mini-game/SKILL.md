---
name: cocos-mini-game
description: 用 Cocos Creator 3.8+ 与 TypeScript 策划、开发、迁移和发布 2D 微信或抖音小游戏。适用于 AI 全程开发、技术选型、首关试玩、触控与音效打磨、分包性能、流量主激励广告、真机排错和提审准备。已有项目按需修改，普通小程序页面和纯 Web 业务不适用。
---

# Cocos Creator 微信与抖音小游戏

先锁定用户要的结果、目标平台和现有工程。只做已请求的阶段。全程委托时由 AI 推进策划、素材、代码、测试与交付，让用户把时间用在创意、试玩和验收上。既有决定直接沿用。

策划与评审可只读。核对版本、政策和 SDK 需联网，构建需匹配版 Creator，平台联调需对应工具和设备。可选的本地验包脚本使用 Python 3.10+ 标准库。

## 从任务进入

| 当前请求 | 先读 | 交付边界 |
| --- | --- | --- |
| 只有主题、想找方向 | [趋势调研](references/trend-research.md)、[玩法提案](references/game-concept.md) | 2–3 个有实质区别的方案、证据、风险和一项推荐。玩法已定则跳过 |
| 新游戏、AI 全程开发、第一阶段计划 | [九阶段 AI 开发流程与立项模板](references/ai-production.md)、[技术选型](references/tech-stack.md) | 先给项目摘要、商业化取舍、首阶段清单。只要方案就停在方案 |
| 评估引擎、迁移 Canvas、升级工具链 | [技术选型](references/tech-stack.md)、[工程结构](references/project-structure.md) | 先核对原型和依赖，比较同一段玩法。只问选型不改代码 |
| PRD、进度、任务拆解 | [PRD 模板](references/prd-template.md)、[项目计划](references/project-planning.md)、[准备度](references/project-readiness-and-compliance.md) | 完整项目在 `docs/game/` 维护 PRD、progress、tasks 三份 Markdown。局部任务只更新受影响记录 |
| 关卡、触控、动画、内存、黑屏 | [Cocos 实战](references/cocos-architecture.md)、[构建排错](references/build-and-validation.md) | 先复现，改动后在相同条件回归 |
| 美术、免费商用音效、静音、声音丢失 | [素材与音频](references/assets-and-audio.md) | 按场景检索免费商用音效，逐项核验许可。只推荐时提供作品链接，接入时再验证播放与静音 |
| SDK、复访、广告、服务端 | [平台适配](references/platform-adapter.md)，按需读 [IAA](references/iaa-ads.md)、[后端](references/backend-and-data.md) | 按目标实现，区分模拟与真实能力 |
| 构建、真机、上传、审核或发布 | [构建验证](references/build-and-validation.md)、[发布与运营](references/release-and-operations.md) | 交付可复现的目标包和分阶段证据，仅执行已授权的外部操作 |

涉及平台时再读 [微信](references/wechat-mini-game.md) 或 [抖音](references/douyin-mini-game.md)。用户说“小程序游戏”时检查实际应用类型、入口文件和后台类目。`game.js`、`game.json` 与小游戏 API 是线索，不能只凭 Canvas 判定。只做单端时不强加另一端。

## 开发顺序

1. **检查现状。** 读取项目说明、未提交改动、精确引擎版本、目录、启动场景、锁文件与工具。先复现现有玩法。保留用户改动、资源 UUID 和原版可玩入口。新项目按[目录规范](references/project-structure.md)选根目录。
2. **核对依据。** 通过[官方资料索引](references/official-docs.md)打开对应原文。涉及时效性的建议，在结论旁附官方链接、适用版本或宿主和核对日期。把实测、文档规定与建议分开。打不开就标明待核验。
3. **只确认会改变结果的事项。** 已有授权就继续。缺少 AppID、广告位或设备时并行做离线玩法、测试和可识别的开发模拟。外部上传、提审、付费、发布、修改线上配置各按授权范围执行。账号扫码与身份核验由用户完成。
4. **先跑通一局。** 从启动到真实输入、结算、重玩、恢复。对已确认的商业化从首阶段设计奖励和失败路径。验证首关后用第二关检验复用，再扩内容。不要为未来功能预建空模块。
5. **用结果驱动下一步。** 按任务实施、检验、记录、继续。完整项目同步 `docs/game/PRD.md`、`progress.md` 和 `tasks.md`。发现阻塞就标明恢复条件，推进不依赖它的工作。只在需求和风险确实变化时重新决策。

## 交付

先给可用结果和最短试玩方法，再报变更位置、复现步骤和已知限制。证据按 **逻辑测试 → 可玩构建 → 平台工具 → 真机 → 上传 → 过审 → 上线** 分层，分别写通过、失败、未执行或受阻。概念图不能当运行截图，模拟广告不能当真实收益，构建成功不能当上线。
