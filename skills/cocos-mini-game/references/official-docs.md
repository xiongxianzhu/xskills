# 官方资料索引

本索引基础资料核对于 2026-12-29，后续单独复核的条目另列日期。实际接入和送审时，按任务重新打开对应原文。构建问题看匹配版本的 Creator 手册，准入、包体、广告、隐私和审核以对应**小游戏**文档及当前账号后台为准。不要用普通小程序、小游戏以外的应用类型、另一宿主或旧引擎教程补空缺。

## 怎样给出有依据的建议

1. 核对页面标题、产品、适用版本、发布日期或更新时间、最低基础库、宿主限制。HTTP 200 也可能只是导航、登录页或“页面不存在”。深链失效时从同平台目录重找。检索摘要只作线索。
2. 把决定性的链接放在结论旁。记录「核对日期｜环境/账号类型｜官方原文｜对本项目的影响｜还需实测什么」。有冲突时保留差异和适用条件，优先专项规则，不能确认就标待核验。不要把本次观察日期当成规则生效日期。
3. 示例：已有 Canvas 原型可以评估继续使用[微信激励视频接口](https://developers.weixin.qq.com/minigame/dev/api/ad/wx.createRewardedVideoAd.html)。改用 Creator 主要改变[构建和资源管理](https://docs.cocos.com/creator/3.8/manual/zh/editor/publish/publish-wechatgame.html)，流量主资格另在[广告指南](https://developers.weixin.qq.com/minigame/dev/guide/open-ability/ad/ad.html)和账号后台核对。根据项目实测再评估迁移。

## Cocos Creator

| 任务 | 优先阅读 |
| --- | --- |
| 版本与脚本 | [正式下载与更新日志](https://www.cocos.com/creator-download) · [tsconfig](https://docs.cocos.com/creator/3.8/manual/zh/scripting/tsconfig.html) · [模块规范](https://docs.cocos.com/creator/3.8/manual/zh/scripting/modules/spec.html) |
| 交互与音效 | [节点事件](https://docs.cocos.com/creator/3.8/manual/zh/engine/event/event-node.html) · [全局输入](https://docs.cocos.com/creator/3.8/manual/zh/engine/event/event-input.html) · [AudioSource](https://docs.cocos.com/creator/3.8/manual/zh/audio-system/audiosource.html) |
| 加载与内存 | [Asset Bundle](https://docs.cocos.com/creator/3.8/manual/zh/asset/bundle.html) · [释放管理](https://docs.cocos.com/creator/3.8/manual/zh/asset/release-manager.html) · [纹理压缩](https://docs.cocos.com/creator/3.8/manual/zh/asset/compress-texture.html) |
| 渲染与性能 | [UI 合批](https://docs.cocos.com/creator/3.8/manual/zh/ui-system/components/engine/ui-batch.html) · [动态图集](https://docs.cocos.com/creator/3.8/manual/zh/advanced-topics/dynamic-atlas.html) · [Profiler 适用范围](https://docs.cocos.com/creator/3.8/manual/zh/advanced-topics/profiler.html) |
| 构建与导出 | [命令行构建](https://docs.cocos.com/creator/3.8/manual/zh/editor/publish/publish-in-command-line.html) · [微信](https://docs.cocos.com/creator/3.8/manual/zh/editor/publish/publish-wechatgame.html) · [抖音](https://docs.cocos.com/creator/3.8/manual/zh/editor/publish/publish-bytedance-mini-game.html) |

## 微信小游戏

| 任务 | 优先阅读 |
| --- | --- |
| 好友转发 | [小游戏转发指南](https://developers.weixin.qq.com/minigame/dev/guide/open-ability/share/share.html) · [主动拉起](https://developers.weixin.qq.com/minigame/dev/api/share/wx.shareAppMessage.html) · [自定义菜单卡片](https://developers.weixin.qq.com/minigame/dev/api/share/wx.onShareAppMessage.html) · [最近进入参数](https://developers.weixin.qq.com/minigame/dev/api/base/app/life-cycle/wx.getEnterOptionsSync.html) · [画布截图](https://developers.weixin.qq.com/minigame/dev/api/render/canvas/Canvas.toTempFilePathSync.html)。这五项核对于 2027-01-01 |
| 本地存档与代码保护 | [本机存储](https://developers.weixin.qq.com/minigame/dev/api/storage/wx.setStorageSync.html) · [游戏深度保护插件](https://developers.weixin.qq.com/minigame/dev/devtools/codeprotect.html) · [安全指南](https://developers.weixin.qq.com/minigame/dev/guide/security/security.html)。以上三项及分包加载复核于 2027-01-01，见[加固流程](wechat-code-protection.md) |
| 立项与发布 | [小游戏开发指南](https://developers.weixin.qq.com/minigame/dev/guide/) · [IAA 资质](https://developers.weixin.qq.com/minigame/introduction/guide/zzsh-iaa.html) · [IAA 备案](https://developers.weixin.qq.com/minigame/introduction/guide/nrjs.html) · [版本审核](https://developers.weixin.qq.com/minigame/introduction/guide/bbsh.html) |
| 首包与资源 | [分包加载](https://developers.weixin.qq.com/minigame/dev/guide/base-ability/subPackage/useSubPackage.html) · [网络](https://developers.weixin.qq.com/minigame/dev/guide/base-ability/network.html) · [音频](https://developers.weixin.qq.com/minigame/dev/guide/base-ability/audio.html) |
| 用户与广告 | [隐私保护](https://developers.weixin.qq.com/minigame/dev/guide/open-ability/privacy.html) · [广告能力](https://developers.weixin.qq.com/minigame/dev/guide/open-ability/ad/ad.html) · [激励视频与分享兜底](https://developers.weixin.qq.com/minigame/dev/guide/open-ability/ad/rewarded-video-ad.html) · [关闭事件](https://developers.weixin.qq.com/minigame/dev/api/ad/RewardedVideoAd.onClose.html) |
| 性能定位 | [启动场景](https://developers.weixin.qq.com/minigame/dev/guide/performance/perf-action-start-reportScene.html) · [运行场景](https://developers.weixin.qq.com/minigame/dev/guide/performance/perf-action-runtime-reportPerformanceScene.html) · [真机性能](https://developers.weixin.qq.com/minigame/dev/guide/performance/perf-action-device-monitor.html) · [异常监控](https://developers.weixin.qq.com/minigame/dev/guide/performance/monitor.html) |

## 抖音小游戏

| 任务 | 优先阅读 |
| --- | --- |
| 立项与审核 | [必接能力](https://developer.open-douyin.com/docs/resource/zh-CN/mini-game/guide/minigame/essential-skills) · [备案申报](https://developer.open-douyin.com/docs/resource/zh-CN/mini-game/guide/minigame/game-filing-application-works) · [版本提审与灰度](https://developer.open-douyin.com/docs/resource/zh-CN/mini-game/guide/minigame/examineguide) |
| 开发与复访 | [开发者工具](https://developer.open-douyin.com/docs/resource/zh-CN/mini-game/develop/dev-tools/mini-app-developer-instrument) · [侧边栏复访](https://developer.open-douyin.com/docs/resource/zh-CN/mini-game/develop/guide/open-ability/Introduction-for-tech) |
| 商业化 | [激励视频指南](https://developer.open-douyin.com/docs/resource/zh-CN/mini-game/develop/guide/open-ability/ad/incentive-ads) · [创建接口与参数](https://developer.open-douyin.com/docs/resource/zh-CN/mini-game/develop/api/javascript-api/ads/tt-create-rewarded-video-ad) |
| 包体与启动 | [分包](https://developer.open-douyin.com/docs/resource/zh-CN/mini-game/develop/guide/basic-function/subpackages/introduction) · [引擎插件](https://developer.open-douyin.com/docs/resource/zh-CN/mini-game/develop/guide/basic-function/game-plugin/game-engine-plugin) · [启动分析](https://developer.open-douyin.com/docs/resource/zh-CN/mini-game/develop/guide/performance-optimization-both/performance-optimization/startup-performance/startup-scene-analysis) · [场景上报](https://developer.open-douyin.com/docs/resource/zh-CN/mini-game/develop/api/javascript-api/data-analysis/tt-report-scene) |
