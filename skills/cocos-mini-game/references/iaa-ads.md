# IAA 广告与奖励

从立项时定义可选奖励和免费路线。参考[商业化建议](ai-production.md#二商业化建议)。广告位按游戏、平台、环境和用途隔离。无正式广告位时只开放明确标识的开发模拟。发布候选剔除模拟按钮、测试奖励和自动成功分支，配置缺失则隐藏入口。

## 先看平台差异

| 项目 | 微信 | 抖音 |
| --- | --- | --- |
| 创建 | [wx.createRewardedVideoAd](https://developers.weixin.qq.com/minigame/dev/api/ad/wx.createRewardedVideoAd.html) 默认全局单例，`multiton` 控制多实例 | [tt.createRewardedVideoAd](https://developer.open-douyin.com/docs/resource/zh-CN/mini-game/develop/api/javascript-api/ads/tt-create-rewarded-video-ad) 的 `multiton` 表示激励再得模式，不能照搬微信参数 |
| 加载 | [激励指南](https://developers.weixin.qq.com/minigame/dev/guide/open-ability/ad/rewarded-video-ad.html) 的展示失败分支可在请求仍有效时限一次 `load → show`，别与错误监听双结算 | [激励指南](https://developer.open-douyin.com/docs/resource/zh-CN/mini-game/develop/guide/open-ability/ad/incentive-ads) 建议在用户选择后展示。预加载时先绑监听再 `load`，或处理 Promise。不能在后台加载成功时擅自弹广告 |
| 无填充 | 基础库 3.7.7 起，1004 可能触发兜底分享页，走 `onLoad({useFallbackSharePage:true})`。仅允许视频时核对并设置 `disableFallbackSharePage:true` | 可能触发平台分享兜底，`count` 不能单独证明看过视频。再得模式另核宿主、次数、奖励文案及回调 |
| 结算 | 现代基础库普通视频仅接受[关闭回调](https://developers.weixin.qq.com/minigame/dev/api/ad/RewardedVideoAd.onClose.html)明确的 `isEnded === true` | 普通视频按 `onClose` 的明确完成信号。再得与分享按各自规则单独归一化，不能把相同字段当成相同证据 |

上述差异接入时复查。兜底分享必须能识别、符合规则且与玩家看到的奖励条件一致。无法证明条件时不发视频奖励，不记录为完播。禁用、替代或另行设计入口，不让用户先看广告再发现无法结算。

## 一次展示只结算一次

1. 用业务触发点映射广告位。广告标识、发放数量和频控由本项目配置，不复用其他游戏的 ID。创建时注册一次监听，单例由常驻适配器管理，销毁或换实例时解绑。对共享实例串行化，不只锁按钮。用户选择后保存请求 ID、局次、奖励快照和恢复状态。锁住重复请求，暂停交互。
2. 区分加载、展示、等待关闭、已结算。`show()` 成功只说明展示请求成功。加载超时、拒绝、取消、能力缺失、回调缺字段都不能推定完播。展示时 JS 可能暂停，不能用定时器、时长或 `onShow` 补发。
3. 所有完成路径汇入一个结算函数。核对当前请求、局次、实例和状态，先标记终态，再按业务幂等键写奖励与领取记录。重入、Promise 拒绝和重复回调不得再次发奖。高价值奖励或跨设备一致性另按[后端方案](backend-and-data.md)设计。
4. 无请求 ID 的全局回调尤其要防旧广告串到新局。不要用读到的“当前 pending”冒充回调来源。旧展示状态未明时隔离该实例，允许继续游戏，但不立即复用它展示下一条。按平台能力重建或等到确定的关闭边界。恢复游戏须同时满足前台、没有其他弹层且此前允许继续，静音偏好优先。
5. 仅在自然停顿点评估插屏并设置会话冷却。横幅避开胶囊、底部手势和操作区。加载失败释放占位，禁用误触式布局。

## 回归清单

| 用例 | 应观察到 |
| --- | --- |
| 快速双击、同实例两个入口 | 一个展示、一次结算 |
| 完播两次通知、Promise 与错误监听竞争 | 已结算不再变，奖励和余额一致 |
| 关闭、断网、无填充、未开通 | 不误发，恢复输入，仍有免费路径 |
| 提前关闭后重玩、切关后迟到回调 | 不污染下一局，不把旧回调当新广告 |
| 分享兜底、再得模式、切后台再回前台 | 分别验证渠道、次数上限和恢复，不重复统计 |
| 模拟通过但无真实权限 | 写清仅验证业务分支，真机联调受阻 |
