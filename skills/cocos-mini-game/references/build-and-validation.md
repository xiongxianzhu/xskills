# 构建、排错与验收

## 可复现构建

1. 核对工程根、Creator 补丁版本、代码版本、未提交修改、启动场景、资源 UUID 和输出目录。编辑器正占用工程时不要并发改同一缓存。需要隔离时复制源文件、配置、资源及 .meta 到独立副本，不携带缓存、凭据或本机路径。
2. 让同版本 Creator 完成导入和声明生成，运行逻辑测试与兼容的 TypeScript 检查。首次用构建面板选目标、场景与资源策略，导出配置，检查其中的本机路径与账号信息。
3. 按[官方命令行构建](https://docs.cocos.com/creator/3.8/manual/zh/editor/publish/publish-in-command-line.html)使用 `--project "<工程根>" --build "platform=wechatgame;configPath=<配置文件绝对路径>"`。替换实际路径与目标，整个构建参数保持为单一字符串。显式参数会覆盖配置。每端用独立输出和日志，等待进程结束。
4. Creator 3.8 直接调用成功码为 **36**，32 先查参数，34 查构建错误。包装器可能重映射退出码。再核对本次完成日志、输出时间、实际设置与启动画面，不能拿上次残存的文件作证。长期修复写进配置、构建模板或可重复钩子。

## 只读检查

[check_build.py](../scripts/check_build.py) 用 Python 3.10+ 标准库读取标准 Creator 3.8 导出目录。从技能目录执行，路径换成实际位置。只运行目标端，`--version` 填项目精确版本，`--orientation` 可选。

```sh
python scripts/check_build.py build/web-mobile --target web-mobile --version 3.8.8
python scripts/check_build.py build/wechatgame --target wechatgame --orientation portrait --candidate
python scripts/check_build.py build/bytedance-mini-game --target bytedance-mini-game --candidate
```

- 预览允许列出占位 AppID、调试或关闭域名校验的警告。`--candidate` 把这些风险当作阻断。退出 0 只代表脚本检查项没有错误，1 有错误，2 参数有误。自定义布局、加密或非标准 settings 需按实际构建清单人工核对。
- 脚本不执行游戏、不验证账号归属、不识别所有模拟广告和私密配置。目录原始字节与最大文件只用于定位体积来源，不能当平台主包或上传大小。再查 IDE 包分析、分包、远程服务和测试代码。`start-scene` Bundle 不自动等于平台分包。

## 排错顺序

| 现象 | 最小复现与下一步 |
| --- | --- |
| Web 白屏或资源 404 | 用本地 HTTP 服务从正确根加载，查响应状态、类型、字节和首个异常。确认加载到本次包，等待玩法输入就绪再截图，避免固定延时 |
| 黑屏伴随 invalid render pass、找不到 shader | 核对场景、Camera 可见层、WebGL 和引擎模块。比较构建日志、`src/settings.json` 的 `rendering.customPipeline`、所需 effect 文件与图形设置。3.8.8 曾出现模块选 legacy 而 `modules.graphics.pipeline` 仍选 custom；用编辑器统一设置，重启并全量构建对照。不要给所有项目强切 legacy |
| 编辑器正常，导出后缺图或脚本 | 查 .meta UUID、大小写、动态路径、Bundle 依赖、脚本裁剪与首场景。不要手改生成目录或随意重建 UUID |
| 网页能跑，真机失败 | 查 DOM/Node 依赖、宿主 API、域名、分包、纹理格式、内存和首个异常。记录构建标识、宿主版本与故障阶段 |
| 声音没有播放 | 按[音频排错](assets-and-audio.md)区分空响应、解码失败、手势限制、混音静音与宿主打断 |

## 证据与回归

- 纯逻辑固定随机种子，测边界输入、胜负、幂等、存档迁移、损坏数据和可达分支。组合过多时用约束检查和抽样，写清覆盖范围。
- 可玩包按真实玩家流程验证。以状态或可观察输入响应等待就绪，测试点选、拖动、多指、取消、错误恢复、通关、重玩、刷新、静音。保留首个可操作画面和结算画面。测存档须用相同来源与存储键，另测清缓存首玩。
- 平台工具与真机测启动、热返回、弱网、断网重试、后台恢复、低端设备、主要宿主和实际启用的 SDK。测试广告与真实广告分开记录。用启动、首帧、可交互、首个有效动作定位等待时间。
- 每项写 `目标 / 构建标识 / 设备与版本 / 操作 / 预期 / 实际 / 证据 / 状态`。仅用通过、失败、未执行、受阻，注明恢复条件。一个平台无权限时继续其他不依赖它的验证。
