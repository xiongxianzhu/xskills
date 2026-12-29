# 微信小游戏

先打开[微信小游戏开发指南](https://developers.weixin.qq.com/minigame/dev/guide/)和[Creator 微信导出](https://docs.cocos.com/creator/3.8/manual/zh/editor/publish/publish-wechatgame.html)。记录 Creator 补丁版本、开发者工具、基础库、微信客户端、OS、机型和构建标识。只称已测范围通过。

## 立项时先分流

- 按实际产品核对[IAA 资质审核](https://developers.weixin.qq.com/minigame/introduction/guide/zzsh-iaa.html)与[小游戏备案](https://developers.weixin.qq.com/minigame/introduction/guide/nrjs.html)。当前及未来是否需要虚拟支付会影响路径；区分单机与联机、小游戏备案与小程序备案。涉及用户信息处理时重新核查申报类型，别仅凭“没自建服务器”判定单机。
- 按[用户隐私保护](https://developers.weixin.qq.com/minigame/dev/guide/open-ability/privacy.html)逐项核对 SDK、标准 API 和自行采集的数据。用途与后台声明一致，在实际需要时处理授权，拒绝后能走降级路径。自定义弹窗验证展示、同意和拒绝回传。不要把拒绝当网络错误一直弹窗。
- [流量主资格](https://developers.weixin.qq.com/minigame/dev/guide/open-ability/ad/ad.html)和广告位授权独立检查。未开通可验证模拟分支。普通激励、1004 分享兜底、错误恢复见 [IAA](iaa-ads.md)。

## 构建到可玩

1. Creator 目标 `wechatgame`，导入含 `game.js`、`game.json`、`project.config.json` 的实际输出目录。核对 AppID、小游戏类型、首场景、设备方向、环境配置和代码包分析。`touristappid` 仅供本地验证。生产候选不得依赖跳过域名检查。
2. [分包说明](https://developers.weixin.qq.com/minigame/dev/guide/base-ability/subPackage/useSubPackage.html)按主包、普通分包、独立分包和总量分别核验。开放数据域目录别塞进分包。预下载 `wx.preDownloadSubpackage` 后仍需 `wx.loadSubpackage` 执行代码，若引擎已接管分包流程就不要再手动加载一次。
3. 真机 CDN 失败先对照[网络规范](https://developers.weixin.qq.com/minigame/dev/guide/base-ability/network.html)核对域名、端口、证书、重定向与实际资源版本，再查超时和缓存。按[音频指南](https://developers.weixin.qq.com/minigame/dev/guide/base-ability/audio.html)检查首次触摸、静音开关和广告打断。
4. 按需封装登录、存储、分享、前后台和安全区。胶囊位置使用当前窗口坐标，转换到设计分辨率后验收。登录凭证只交可信服务端。打开分享面板、从后台返回均不能证明分享或广告完成。

## 真机与提审

- 开启启动分析时，在本次冷启动**最早可操作**的界面上报一次 [`wx.reportScene({sceneId: 7})`](https://developers.weixin.qq.com/minigame/dev/guide/performance/perf-action-start-reportScene.html)，先探测可用性。比较首帧到可操作间隔。大间隔优先找首屏后同步解析、全量加载、阻塞登录或输入遮罩。
- [运行场景标记](https://developers.weixin.qq.com/minigame/dev/guide/performance/perf-action-runtime-reportPerformanceScene.html)按大厅、对局、结算变化切换，不逐帧上报。用[真机监控](https://developers.weixin.qq.com/minigame/dev/guide/performance/perf-action-device-monitor.html)对比 CPU、内存与卡顿。线上错误保留同构建的私有 Source Map 和[异常分析记录](https://developers.weixin.qq.com/minigame/dev/guide/performance/monitor.html)。
- 在开发者工具验证后，按权限上传开发版本，配置体验成员，真机复测，再按[版本审核](https://developers.weixin.qq.com/minigame/introduction/guide/bbsh.html)填写审核信息。审核通过后再核验该类目发布前置和授权。开发版本、体验、提审和正式上线分开留证。
