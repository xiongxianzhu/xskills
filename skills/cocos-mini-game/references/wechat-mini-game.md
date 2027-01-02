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

## 游戏圈按钮与画面叠层

- 区分微信「游戏圈」和「分享到朋友圈」。用户指向已有按钮时按已确认的入口和语义保留，不把分享回调当作社区跳转。要求常驻时检查首玩、进行中、通关、重玩和末关。频率低的设置可收纳到「更多」。菜单开启与关闭都要有清晰热区，模态界面遮住入口时同步隐藏或禁用原生层，返回后恢复。
- 游戏圈可用独立底色区分用途，字体大小、字重和基线与相邻操作协调。点下一关时避免先清空文字再新建，也要检查小屏、系统胶囊、横竖屏变化和重复渲染后一块区域只响应一次。

- 沿用项目已接入的微信原生入口，检测宿主能力。使用原生文字按钮时，可在支持透明背景的宿主上让微信承载文字与点击，在同一矩形下由 Cocos 绘制玻璃底、短边反光和轻微阴影。不能采样底图时说明是视觉近似，禁止把模糊或渐变当成清透玻璃。
- 原生层与画布共用一次坐标换算，检查中心、宽高、安全区、操作间距及前后遮挡。只显示一份标签，不叠第二个点击处理器。宿主不支持透明背景时保留可读可用的原生回退，接口不可用时不要显示空壳。
- 当需要完全统一字号和字重且宿主文字样式不足时，可由 Cocos 按普通按钮绘制唯一可见标签，原生层负责相同语义与相同位置的点击。验证宿主的透明文字与背景行为，确保界面始终有清晰可见的入口，不出现重影、误触区域或脱离标签的点击层。
- 原生文字与画布底层保持同步。相邻关卡都显示同一入口且位置不变时复用原生对象，画布重绘只重建底层装饰。入口隐藏、位置变化和界面销毁时处理原生对象。验证玩法弹窗、通关、领取奖励、切关、重绘、前后台及销毁。宿主原生层可能不在画布截图内，用开发者工具或设备截图验证合成结果，实际打开游戏圈需用户授权和对应后台能力。

## 好友分享与来访试玩

先确定主要目的。休闲收集游戏可以让玩家在完成一页后寄出作品，让接收者先看完整动态场景，再自愿开始试玩。若本局没有明显值得展示的结果，优先使用右上角原生菜单。常驻游戏圈、好友转发、朋友圈入口分别对待。保持主玩法、下一关和已有入口可见，不以转发作为解锁、领奖或继续游玩的条件。

1. 先读[小游戏转发指南](https://developers.weixin.qq.com/minigame/dev/guide/open-ability/share/share.html)。按能力启用[右上角转发](https://developers.weixin.qq.com/minigame/dev/api/share/wx.showShareMenu.html)，用 [wx.onShareAppMessage](https://developers.weixin.qq.com/minigame/dev/api/share/wx.onShareAppMessage.html) 返回当前适用的卡片内容。只有玩家主动点击游戏内分享时才调用 [wx.shareAppMessage](https://developers.weixin.qq.com/minigame/dev/api/share/wx.shareAppMessage.html) 唤起选择界面。发给好友时注意当前群默认行为。取消、返回和选择面板打开均不能证明送达。无对应能力时省略发送操作，保留正常游戏。
2. 区分聊天中的静态卡图和点开后的实时画面。缩略图按 5:4 构图。方形作品可以用[离屏画布](https://developers.weixin.qq.com/minigame/dev/api/render/canvas/wx.createCanvas.html)等比绘制完整场景，余下空间放关名。按真实画布尺寸从设计坐标换算，WebGL 完成绘制后用[临时图片接口](https://developers.weixin.qq.com/minigame/dev/api/render/canvas/Canvas.toTempFilePathSync.html)导出。排除姓名、分数、弹窗和按钮，缓存与关卡绑定。切关清除旧封面，失败退回包内封面。不要逐帧截屏。
3. 固定唯一布局只需带格式版本与稳定场景 ID。接收端按本地清单重建，不传整份存档、账号、凭证或路径。若每个人可自由布置，只传关号会丢失个性化结果。另评估经验证的小型布局或经授权的服务端作品标识，提前说明成本与隐私边界。转发参数不代表成绩或权限。
4. 同时覆盖[冷启动](https://developers.weixin.qq.com/minigame/dev/api/base/app/life-cycle/wx.getLaunchOptionsSync.html)、[最近进入参数](https://developers.weixin.qq.com/minigame/dev/api/base/app/life-cycle/wx.getEnterOptionsSync.html)与[热返回](https://developers.weixin.qq.com/minigame/dev/api/base/app/life-cycle/wx.onShow.html)。校验版本与 ID 范围，零值有效。无效参数继续原局，同一唤醒不重复重置试玩。资源未完成时排队，退出界面或销毁后注销监听与截图任务。
5. 来访作品和临时试玩分开。只在主动选择后开始，允许回看与继续。保存原局、选择和计时器，离开时恢复。不要写入当前关、解锁、星星、徽章、成绩或提示用量。测试同一场景与跨关、未解锁页、切后台、重复链接、旧存档、损坏参数和返回。用隔离的宿主模拟记录请求参数与次数，再按授权用两台设备分别检查真实收发。没有授权时不能实际发送消息。

## 本机存档与代码保护

核对工程实际的存储适配与目标端作用域，按[稳定关卡 ID 和存档](level-design-and-saves.md)解释模拟器、真机、网页和云端差异。用户只想知道存在哪里时，不读取其真实游玩内容、不清缓存。

当用户提到防盗、加固、水印、`codeFortify` 或保护后的映射时读[微信代码加固](wechat-code-protection.md)。自动配置可能在编译阶段发送代码。只允许本地时，将配置放在发行目录和工具监看范围外，使用隔离副本和只读比较。

## 真机与提审

- 开启启动分析时，在本次冷启动**最早可操作**的界面上报一次 [`wx.reportScene({sceneId: 7})`](https://developers.weixin.qq.com/minigame/dev/guide/performance/perf-action-start-reportScene.html)，先探测可用性。比较首帧到可操作间隔。大间隔优先找首屏后同步解析、全量加载、阻塞登录或输入遮罩。
- [运行场景标记](https://developers.weixin.qq.com/minigame/dev/guide/performance/perf-action-runtime-reportPerformanceScene.html)按大厅、对局、结算变化切换，不逐帧上报。用[真机监控](https://developers.weixin.qq.com/minigame/dev/guide/performance/perf-action-device-monitor.html)对比 CPU、内存与卡顿。线上错误保留同构建的私有 Source Map 和[异常分析记录](https://developers.weixin.qq.com/minigame/dev/guide/performance/monitor.html)。
- 在开发者工具验证后，按权限上传开发版本，配置体验成员，真机复测，再按[版本审核](https://developers.weixin.qq.com/minigame/introduction/guide/bbsh.html)填写审核信息。审核通过后再核验该类目发布前置和授权。开发版本、体验、提审和正式上线分开留证。
