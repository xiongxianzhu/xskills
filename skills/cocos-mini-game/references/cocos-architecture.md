# Creator 2D 工程实战

工程边界见[项目结构](project-structure.md)，版本与工具见[选型](tech-stack.md)。从最小闭环出发，先复用现有组件和事件，不按目录一次性造完管理器。

## 状态与生命周期

- 用纯 TypeScript 管规则、精度、随机种子、胜负、奖励和存档迁移。Cocos Component 绑定视图与输入，Prefab 封装重复展示，平台调用经过[适配层](platform-adapter.md)。关卡 ID 与资源键稳定，不用数组位置标识永久进度。
- 准备 → 可操作 → 暂停或结算 → 重玩。状态转移只提交一次。发奖和存档独立于表现层，跳过反馈、切后台或重进都不会丢失或重复发放奖励。用 `@property` 暴露编辑器引用并检查缺失项。
- `onLoad` 建立实例依赖，`onEnable` 绑定事件，`onDisable` 用同一函数与 target 解绑、取消拖动和本组件调度，`onDestroy` 释放持有资源。长异步回调核对请求代次和对象有效性，不能把旧关卡填到刚复用的节点。
- 不在每帧、每次拖动或按钮点击时销毁重建整个场景。只更新变化的节点。确有大量同类对象才用池，回收前重置监听、Tween、缩放、透明度和归属。测试连续重开，观察节点、回调、纹理和内存能否回到稳定水平。

## 输入与手感

1. UI 优先用[节点事件](https://docs.cocos.com/creator/3.8/manual/zh/engine/event/event-node.html)，需跨区域跟踪时再用[全局输入](https://docs.cocos.com/creator/3.8/manual/zh/engine/event/event-input.html)。同一动作只有一个提交入口。弹层阻挡底层，核实全局监听不会穿透。
2. 保存手指 ID、起点和抓取偏移，处理移动、释放、`TOUCH_CANCEL`、切后台和场景退出。第二指不能释放第一指。通过 `getUILocation()` 与目标父节点的 `UITransform.convertToNodeSpaceAR` 统一坐标，特殊相机另做屏幕到世界转换。不要再手乘设备像素比。
3. 点选与拖动用位移阈值区分。拖动中的预览位置、光晕和最终命中共用计算；触屏上移避开遮挡，鼠标保留指针下抓取点。近邻目标用稳定优先级或滞回，避免吸附闪动。
4. 命中后提交一次规则变化，再播放短回弹、粒子和声音；失败回原位且不中断后续操作。支持点选后点目标的替代方式。改分辨率、重进前台或窗口缩放后重新计算安全区域，测窄屏、刘海、胶囊、底部手势区和边缘点击。

## 奖励反馈与获得感

设计目标是让玩家感受到自己的行动带来了有价值的变化。根据玩法节奏、美术风格、奖励意义和出现频率选择表达方式，可以完全不用动画。不要把其他游戏的表现方案当作默认模板。

以下是互相独立的灵感，可选、可组合，也可另行设计，没有固定顺序。

- 高频小奖励可通过数量变化、进度推进或简短音效即时确认，保持操作连贯。
- 探索或建造玩法可让新区域开放、场景发生变化，让玩家直接体验收获。
- 稀有收藏可在图鉴里点亮新条目。若玩家需要知道奖励存放在哪里，也可让图标飞入收藏入口。弹窗、回弹和粒子都按需取舍。

试玩时观察玩家能否察觉收获、理解它的价值，以及重复出现后是否打断体验。根据反馈调整表现强度，不以特效数量或特定动画作为验收标准。

## 资源与性能

- 分开量测下载字节、纹理显存和解码峰值。例：2048² RGBA8 无 mipmap 约 16 MiB，压小 PNG 不改变这个估算。评估[纹理压缩](https://docs.cocos.com/creator/3.8/manual/zh/asset/compress-texture.html)前测目标 GPU 格式支持和回退资源。
- [Asset Bundle](https://docs.cocos.com/creator/3.8/manual/zh/asset/bundle.html) 按加载与卸载周期拆分。同优先级包可能重复打入公共依赖，高优先级共享包需先加载。`preload` 只预取，`load` 后再实例化。只给首屏、当前关和下一步高概率资源预算，不在启动时并发预载全游戏。
- [释放管理](https://docs.cocos.com/creator/3.8/manual/zh/asset/release-manager.html)中动态长期持有的资源按所有者配对 `addRef/decRef`；切关先撤视图引用，再释放不共享的资源。`removeBundle` 不释放已加载资产，强制 `releaseAll` 有误释放共享纹理的风险。
- [UI 合批](https://docs.cocos.com/creator/3.8/manual/zh/ui-system/components/engine/ui-batch.html)先看相邻节点图集、材质、混合和排序。Mask、Graphics 与频繁变化的文本可能切批。先测静态图集，再评估[动态合图](https://docs.cocos.com/creator/3.8/manual/zh/advanced-topics/dynamic-atlas.html)的额外内存和图片缓存依赖。不能同时假设已清 CPU 图片缓存且仍可动态合图。
- 同机同场景比较冷启动、热启动、首次交互、繁忙帧耗时分布、Draw Call 和反复切关后的内存。卡顿先定位 CPU、GPU、GC 或 I/O，再改一项复测。小游戏以对应平台真机工具为准，不把原生专用 Profiler 当作真机验证。
