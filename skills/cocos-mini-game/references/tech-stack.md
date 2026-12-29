# 技术栈选型

用户已选定引擎时，直接评估版本、模块和验证方式。只有用户在选型或原架构确有瓶颈时才比较重写方案。

## 先做盘点

1. 从 `package.json` 的 `creator.version`、Dashboard 和构建记录核实编辑器补丁版本，确认真实工程根、启动场景、资产与已有测试。新项目先查 [Creator 正式下载与更新说明](https://www.cocos.com/creator-download)。3.8.8 是已实测的 3.8 系列基线，不从 Git 分支名推断最新正式版。
2. 读取锁文件、包管理器、引擎模块裁剪、目标宿主和基础库版本。接手旧工程先复现，升级在独立副本验证序列化、脚本、资源导入、冷启动和目标包。不要让新编辑器直接迁移唯一原件。
3. 同一设备、同一关卡记录首次可操作耗时、峰值内存、帧耗时、包体和制关成本。尽量一次只换一个变量。没有实测时给出评测方法，不编造星级性能排名。

## 推荐组合与切换条件

| 层次 | 轻量 2D 的起点 | 何时改变 / 如何验收 |
| --- | --- | --- |
| 客户端 | Creator 3.8 系列稳定补丁 + TypeScript，按目标使用内置构建器 | 用户只想维护现成 Canvas 单关时先估算迁移收益。需要大量可视化场景、预制体、动画复用时优先 Creator |
| 表现 | Sprite、UITransform、Prefab、Tween，规则与视图分离 | 立体画风先试分层贴图。需要实际旋转、空间遮挡或动态光照再评估 3D。刚体接触才引入物理模块 |
| 关卡与状态 | 类型化配置、稳定 ID、可迁移本地存档 | 内容多时用 JSON 加运行时校验和批量测试。跨设备、可信结算再按[后端边界](backend-and-data.md)决策 |
| 资源 | 静态引用、按生命周期拆 Bundle，短音效 AudioSource | 依包分析决定图集、纹理压缩、平台分包或 CDN，测缓存失效和内存峰值 |
| 平台 | 玩法只依赖接口，分别实现微信、抖音、开发模拟 | 以宿主能力检测与真机回调决定可用性。账号和广告资格独立于引擎 |
| 工程工具 | 复用现有锁文件。新增工具优先受支持的 [Node.js LTS](https://nodejs.org/en/about/previous-releases)、兼容的 pnpm，按需用 Biome | 有多个工具或共享包再评估 workspace。不要给纯 Creator 项目强装 React、Vite 或第二条客户端打包链 |
| 自动验证 | 已有测试框架优先，独立纯逻辑可选 node:test 或 Vitest，Web Mobile 用 Playwright | 引擎节点、WebGL、胶囊、广告分别去实际构建、平台工具、真机验证。Web 测试不能代替平台测试 |

## 编译边界

- Creator 脚本转译、编辑器类型声明和独立 `tsc` 有不同职责。先让编辑器生成 `temp/tsconfig.cocos.json`，项目 `tsconfig.json` 继承它，别改缓存文件。使用兼容编译器运行 `tsc -p <工程根> --noEmit`，再实际构建。参阅 [tsconfig](https://docs.cocos.com/creator/3.8/manual/zh/scripting/tsconfig.html)。
- 工具脚本与客户端分开配置。引入 npm 包先看[模块规范](https://docs.cocos.com/creator/3.8/manual/zh/scripting/modules/spec.html)，检查入口、动态依赖、许可证和增量包体。依赖 Node 文件系统、浏览器 DOM 或运行时动态代码的模块，先用目标包验证或替换。
- 比较原生 Canvas 和 Creator 时，分别列复用资产、需重写的输入和生命周期、包体、首关迁移工作量及长期制关成本。广告仍走[微信广告接口](https://developers.weixin.qq.com/minigame/dev/api/ad/wx.createRewardedVideoAd.html)或[抖音广告接口](https://developer.open-douyin.com/docs/resource/zh-CN/mini-game/develop/api/javascript-api/ads/tt-create-rewarded-video-ad)。不要把换引擎写成开通广告的前提。
- 迁移时保留原入口和原存档，制定旧版 ID 到新版的映射或明确不互通。概念原型只需一次时优先直接构建 Creator Web Mobile，避免默认先做一套独立网页再重写。

## 给用户的结论

依次给出 **已有资产与限制 → 可行方案同维度比较 → 推荐及改变推荐的条件 → 最小验证与回退办法**。把版本依据、[微信导出](https://docs.cocos.com/creator/3.8/manual/zh/editor/publish/publish-wechatgame.html)或[抖音导出](https://docs.cocos.com/creator/3.8/manual/zh/editor/publish/publish-bytedance-mini-game.html)等链接放在相应结论旁。
