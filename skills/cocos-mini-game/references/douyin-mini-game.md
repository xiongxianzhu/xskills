# 抖音小游戏

从[必接能力](https://developer.open-douyin.com/docs/resource/zh-CN/mini-game/guide/minigame/essential-skills)、[备案申报](https://developer.open-douyin.com/docs/resource/zh-CN/mini-game/guide/minigame/game-filing-application-works)和[Creator 抖音导出](https://docs.cocos.com/creator/3.8/manual/zh/editor/publish/publish-bytedance-mini-game.html)开始。按本次目标宿主和业务类型核对，普通小程序 API 不作为小游戏依据。

## 提前处理启动入口

- 当前必接清单要求小游戏接入侧边栏复访，内购游戏另查客服，允许自定义输入另查敏感词。将适用项纳入首次构建和提审清单。必接能力与额外奖励活动分别设计。
- 按[侧边栏复访指南](https://developer.open-douyin.com/docs/resource/zh-CN/mini-game/develop/guide/open-ability/Introduction-for-tech)，在 `game.js` 执行时同步注册一次 `tt.onShow`。用版本控制内的构建模板或幂等构建钩子接入，不能等首场景 `start`。保留引擎初始化，检查实际导出入口与二次构建无重复注入。
- 入口层缓存最近一次启动参数，业务就绪后消费。普通入口回来也要覆盖旧值。按当前官方字段组合判别来源，不能只看冷启动参数。探测 `tt.checkScene` 与 `tt.navigateToScene` 支持情况，在适用宿主显示能力。跳转成功不代表已经复访；若有奖励，再检查周期和领取记录。
- 测冷启动复访、普通启动后热复访、复访后普通启动、重复回前台、低版本不支持。回前台不能直接发广告奖励，详见 [IAA](iaa-ads.md)。

## 构建与性能

1. 目标 `bytedance-mini-game`，将实际输出目录导入[抖音开发者工具](https://developer.open-douyin.com/docs/resource/zh-CN/mini-game/develop/dev-tools/mini-app-developer-instrument)。核对 `project.config.json` 的 AppID 和 `game.json` 的方向。Creator 3.8.8 在缺少正式配置时可能导出 `testappId`，必须拦截。不要硬套微信工程特有字段。
2. [代码包](https://developer.open-douyin.com/docs/resource/zh-CN/mini-game/develop/guide/basic-function/subpackages/introduction)按主包、单分包、总量和是否开通虚拟支付复查。重度依赖才评估[游戏引擎插件](https://developer.open-douyin.com/docs/resource/zh-CN/mini-game/develop/guide/basic-function/game-plugin/game-engine-plugin)，核实 Creator、基础库和宿主支持，检查插件真实命中和低版本降级。比较首次启动耗时、下载量和异常率再决定。
3. 接入[启动分析](https://developer.open-douyin.com/docs/resource/zh-CN/mini-game/develop/guide/performance-optimization-both/performance-optimization/startup-performance/startup-scene-analysis)时，资源齐备且玩家首次可操作再上报一次 `tt.reportScene({sceneId: 7001})`。额外阶段按后台配置[自定义 ID](https://developer.open-douyin.com/docs/resource/zh-CN/mini-game/develop/api/javascript-api/data-analysis/tt-report-scene)，不要沿用微信的 ID。
4. 小游戏不依赖浏览器 DOM。录像、分享、广告和复访按宿主探测。分别测 iOS、Android 与声明支持的其他宿主，记录客户端、基础库和设备。不能以一个宿主的回调代表其他宿主。

## 提审

按[版本提审指引](https://developer.open-douyin.com/docs/resource/zh-CN/mini-game/guide/minigame/examineguide)做 IDE 预检，区分必接与建议项。上传授权后核对测试通道、版本和扫码实际命中的包，逐个目标宿主验收。提审前查自动发布开关。需灰度时不勾自动发布，先查是否已有线上版本、可用宿主、比例能否回调及自动转全量期限，安排复查时间。未经授权不改变任何线上状态。
