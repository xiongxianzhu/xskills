# 双端平台适配层

## 目标

玩法层只依赖稳定的业务语义，不关心全局对象是 `wx`、`tt` 还是编辑器模拟器。

## 建议接口

按 PRD 裁剪，不为未来能力创建空方法：

```typescript
export type PlatformKind = 'editor' | 'wechat' | 'douyin';

export type PlatformResult<T> =
  | { ok: true; value: T; simulated: boolean }
  | { ok: false; reason: 'unsupported' | 'unavailable' | 'cancelled' | 'failed' | 'unknown'; simulated: boolean };

export interface RewardedAdResult {
  requestId: string;
  channel: 'video' | 'fallback-share' | 'unknown';
  completed: boolean;
}

export interface PlatformService {
  readonly kind: PlatformKind;
  login(): Promise<PlatformResult<{ code: string }>>;
  getStorage<T>(key: string): Promise<PlatformResult<T | null>>;
  setStorage<T>(key: string, value: T): Promise<PlatformResult<void>>;
  share(payload: { title: string; imageUrl?: string }): Promise<PlatformResult<void>>;
  showRewardedAd(placement: string, requestId: string): Promise<PlatformResult<RewardedAdResult>>;
  showInterstitialAd(placement: string): Promise<PlatformResult<void>>;
  vibrateShort(): Promise<PlatformResult<void>>;
}
```

`ok` 表示接口有明确结果。激励业务还要验证请求归属、渠道、完成状态和幂等记录。上例只表示单次激励，不能拿 `completed` 布尔值结算再得模式。模拟数据只进测试存档，详见 [IAA](iaa-ads.md)。分享结果最多证明平台确认的阶段。

## 实现

```text
platform/
├── PlatformService.ts
├── PlatformFactory.ts
├── EditorPlatform.ts
├── WechatPlatform.ts
└── DouyinPlatform.ts
```

- `PlatformFactory` 按构建目标和能力检测选择实现。只创建目标端和必要的开发模拟。正式包缺 SDK 则明确降级，禁止自动选模拟器。
- 平台全局对象采用安全检测，不在编辑器中直接引用不存在的变量。
- 平台回调转换为一次性 Promise 时要清理监听，防止多次完成。
- 平台不支持的能力返回 `unsupported`，不能静默成功。
- 编辑器模拟结果设置 `simulated: true`，不生成看似真实的登录 code。

## 生命周期

需要早于引擎的监听（如抖音复访）由启动入口注册并缓存最近一次参数，业务就绪后消费。其余前后台、网络和安全区域事件统一分发。重复进场不得重复注册；解绑时使用原回调引用。

用一组暂停原因表示系统后台、广告、弹窗和玩家主动暂停。每个恢复事件只移除自己的原因，所有原因清空才能恢复游戏。计时器区分局内经过时间与真实截止时间，前台恢复不把整段离开时间当作单帧物理步长。

## 错误处理

- 业务层根据 `reason` 决定提示或降级。
- 日志不输出登录凭证、用户敏感数据或秘密。
- 广告、分享和振动失败不应破坏核心玩法。
- 需要平台专属 UI 或文案时封装在对应实现或配置中。
