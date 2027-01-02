<div align="center">

# xskills

跨智能体共用的 **Agent Skills** 与**提示词**集合

[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-Spec-6366F1?style=for-the-badge&logo=openai&logoColor=white)](https://agentskills.io)
[![Skills CLI](https://img.shields.io/badge/CLI-npx%20skills-0EA5E9?style=for-the-badge&logo=npm&logoColor=white)](https://www.npmjs.com/package/skills)
[![License](https://img.shields.io/badge/License-MIT-22C55E?style=for-the-badge)](./LICENSE)
[![Skills](https://img.shields.io/badge/Skills-36-F59E0B?style=for-the-badge)](./skills/)
[![llms.txt](https://img.shields.io/badge/llms.txt-Navigation-64748B?style=for-the-badge)](./llms.txt)
[![Validate Skills](https://img.shields.io/github/actions/workflow/status/xiongxianzhu/xskills/validate-skills.yml?branch=main&style=for-the-badge&logo=githubactions&logoColor=white&label=Validate%20Skills)](https://github.com/xiongxianzhu/xskills/actions/workflows/validate-skills.yml)
[![Stars](https://img.shields.io/github/stars/xiongxianzhu/xskills?style=for-the-badge&logo=github&label=Stars&color=181717)](https://github.com/xiongxianzhu/xskills/stargazers)
[![Forks](https://img.shields.io/github/forks/xiongxianzhu/xskills?style=for-the-badge&logo=github&label=Forks&color=181717)](https://github.com/xiongxianzhu/xskills/forks)

</div>

---

为 ChatGPT、Cursor、Claude Code 等智能体提供可安装技能（[`skills/`](./skills/)）与可复制提示词（[`prompts/`](./prompts/)）。技能用 [`npx skills`](https://www.npmjs.com/package/skills) 安装；提示词复制或 `@` 引用即可。

> **Agent / LLM**：先读 [`llms.txt`](./llms.txt) 对齐文档导航。

## 快速开始

```bash
npx skills add xiongxianzhu/xskills --list
npx skills add xiongxianzhu/xskills --skill api-docs -g -y
npx skills list -g
```

在全局技能列表中看到 `api-docs` 后，即可在智能体对话中输入「按 api-docs 规范写接口文档」。

## 本仓库技能

以下是 14 个通用技能。AI 漫剧和 AI 音乐技能见下方分类索引。

| 技能 | 说明 | 文档 |
| --- | --- | --- |
| [`api-docs`](./skills/api-docs/SKILL.md) | 按规范编写 API 文档 | [规范](./skills/api-docs/references/specification.md) |
| [`prd-creator`](./skills/prd-creator/SKILL.md) | 编写 PRD / 需求文档 | [模板](./skills/prd-creator/references/template.md) |
| [`liquid-glass-ui`](./skills/liquid-glass-ui/SKILL.md) | 设计、实现、重构与审查跨平台液态玻璃 UI/UX | [底栏综合示例](./skills/liquid-glass-ui/assets/follow-light-demo.html) · [间距规范](./skills/liquid-glass-ui/references/spacing.md) · [Web](./skills/liquid-glass-ui/references/web.md) · [桌面](./skills/liquid-glass-ui/references/desktop.md) · [移动](./skills/liquid-glass-ui/references/mobile.md) |
| [`visual-style-dna`](./skills/visual-style-dna/SKILL.md) | 从参考图提取七层视觉风格 DNA，复用于新主题的提示词 | [风格 JSON 示例](./skills/visual-style-dna/references/style.json) |
| [`agnes-image`](./skills/agnes-image/SKILL.md) | Agnes Image 文生图 / 图生图 | [API](./skills/agnes-image/references/api.md) |
| [`agnes-video`](./skills/agnes-video/SKILL.md) | Agnes Video 文生 / 图生 / 关键帧 | [API](./skills/agnes-video/references/api.md) |
| [`jelly-cut-reveal`](./skills/jelly-cut-reveal/SKILL.md) | 单图生成 4K 果冻切分显像视频，内置同步切菜声，支持关键帧预览 | [运行说明](./skills/jelly-cut-reveal/references/runtime.md) |
| [`wechat-red-packet-cover`](./skills/wechat-red-packet-cover/SKILL.md) | 创作静态、动态或双版微信红包封面，每版含封面挂件和气泡挂件 | [制作规范](./skills/wechat-red-packet-cover/references/specifications.md) · [文件检查](./skills/wechat-red-packet-cover/references/preflight.md) |
| [`dingtalk-log`](./skills/dingtalk-log/SKILL.md) | 口语任务润色为钉钉工作日志 | [说明](./skills/dingtalk-log/references/usage.md) |
| [`cocos-mini-game`](./skills/cocos-mini-game/SKILL.md) | 用 Cocos Creator 开发微信、抖音小游戏，涵盖首关与扩关、存档、Blender 动画、环境声、广告、加固与验包发布 | [AI 开发流程](./skills/cocos-mini-game/references/ai-production.md) · [微信加固](./skills/cocos-mini-game/references/wechat-code-protection.md) · [官方资料](./skills/cocos-mini-game/references/official-docs.md) |
| [`obsidian-memory`](./skills/obsidian-memory/SKILL.md) | 检索与维护 Obsidian 跨项目长期记忆 | [目录与模板](./skills/obsidian-memory/references/vault.md)、[整理流程](./skills/obsidian-memory/references/review.md) |
| [`write-wechat-articles`](./skills/write-wechat-articles/SKILL.md) | 编写技术与 AI 创作实践公众号文章，内置 6 款阅读主题与 HTML 富文本预览 | [排版](./skills/write-wechat-articles/references/wechat-formatting.md)、[主题](./skills/write-wechat-articles/references/themes.md) |
| [`docs-writer`](./skills/docs-writer/SKILL.md) | 编写 README、部署、架构、技术栈、任务清单与数据库设计文档；基于事实，结构清晰，表达精简 | [结构规范](./skills/docs-writer/references/templates.md) · [写作规范](./skills/docs-writer/references/style-guide.md) |
| [`write-articles`](./skills/write-articles/SKILL.md) | 撰写或改写文章，保存为 `标题.md`，包含标题、URL 路由标识（slug）、正文、标签、摘要和创建时间 | 默认保存到 `articles/`，使用 YAML 元数据与 Markdown 正文 |

`write-wechat-articles` 会将文章保存到 `微信公众号文章/YYYY-MM-DD-短标题/`，并生成 `article.md`、`wechat.md`、`wechat.html` 和 `assets.md`。打开 `wechat.html`，点击“复制到公众号”后可直接粘贴到微信公众号编辑器。

支持极简墨色、技术蓝、松针绿、暖砂棕、朱砂红和鸢尾紫，可直接指定主题名称。正文以兼容微信深浅阅读模式为目标；预览页可切换阅读环境，实际微信效果需在粘贴后检查。代码保留原始换行，长行仅在块内水平滚动。

文章默认采用专业自然的技术作者口吻，支持“去 AI 味、去套话”。按[自然写作规范](./skills/write-wechat-articles/references/natural-writing.md) 重写段落并对照事实，保留真实细节与技术内容，不虚构亲身经历，不强制总结或互动结尾。

按领域分类的技能容器（catalog 布局，安装命令不变）：

| 分类 | 数量 | 说明 |
| --- | --- | --- |
| [`ai-drama`](./skills/ai-drama/README.md) | 20 | AI 漫剧全链路：选题立项 → 文案 → 分镜 → 视频提示词 → 角色设定与封面 → 成片发布 |
| [`ai-music`](./skills/ai-music/README.md) | 2 | AI 音乐：Suno 作词与配器、MV 分镜与视频提示词 |

其中 [`seedance-storyboard`](./skills/ai-drama/seedance-storyboard/SKILL.md) 面向 Seedance 2.0 及后续版本，提供导演分镜、素材绑定、时间预算、动作与跨镜连续性、独立分段提示词和局部编辑方案；按实际版本与入口适配生成限制。

[`guofeng-beauty-cover`](./skills/ai-drama/guofeng-beauty-cover/SKILL.md) 编写国漫 CG 美女封面提示词，固定面部超近景，默认画幅为 9:16。[完整示例](./skills/ai-drama/guofeng-beauty-cover/references/example.md) 展示了九个分项和负向提示词。

[`cg-fashion-portrait`](./skills/ai-drama/cg-fashion-portrait/SKILL.md) 编写半写实 3D 国漫女主写真提示词，默认描绘具有东亚面孔的年轻成年女性。调用后只说“甜妹”，即可得到一组清透淡妆、抬眼浅笑的单人近景提示词。也可指定人数、主题和景别，从贴脸特写到全身按需调整光影与造型。[完整示例](./skills/ai-drama/cg-fashion-portrait/references/example.md) 可直接复制使用。

[`cover-motion-prompt`](./skills/ai-drama/cover-motion-prompt/SKILL.md) 根据单张封面生成 15 秒固定镜头、一镜到底的图生视频提示词，人物、衣料与环境的动作按原图编写。

新建 Skill：复制 [`skills/_template/`](./skills/_template/SKILL.md)（`metadata.internal: true`，不会被一键安装）。

## 参与贡献

提交 Skill 前请阅读[贡献指南](./CONTRIBUTING.md)和[技能质量标准](./docs/skill-quality-standards.md)。仓库会通过 GitHub Actions 自动校验全部 `SKILL.md` 的 frontmatter、目录结构和本地链接。

## 提示词

单次对话行为放 [`prompts/`](./prompts/)，可重复工作流放 `skills/`。索引与新增方式见 [`prompts/README.md`](./prompts/README.md)；Prompt / Skill / Loop 分工见 [Loop 就绪度自检](./prompts/meta/loop-readiness-check.md)。

## 安装

源地址为**仓库根** `xiongxianzhu/xskills`（不是 `skills/` 子路径）。CLI 包名是 **`skills`**（不是 `skill`）。

| 场景 | 命令 |
| --- | --- |
| 列出可装技能 | `npx skills add xiongxianzhu/xskills --list` |
| 安装全部 | `npx skills add xiongxianzhu/xskills -g -y` |
| 安装单个 | `npx skills add xiongxianzhu/xskills --skill api-docs -g -y` |
| 更新全部 | `npx skills update -g -y` |
| 更新单个 | `npx skills update api-docs -g -y` |
| 检查更新 | `npx skills check` |
| 指定 Cursor | `… --skill api-docs -a cursor -g -y` |
| 本地已克隆 | `npx skills add . -g -y` |

常用选项：`-g` 全局 · `-y` 跳过确认 · `-a` 指定智能体 · `--skill` 指定技能 · `--copy` 复制而非符号链接。

其他命令：`list` / `find` / `update` / `remove` / `init`。完整说明见 [npm: skills](https://www.npmjs.com/package/skills)、[skills.sh](https://skills.sh)、[Agent Skills 规范](https://agentskills.io)。

### 按技能全局安装

每行安装一个技能，复制需要的命令运行即可。

#### 通用技能

```bash
npx skills add xiongxianzhu/xskills --skill api-docs -g -y
npx skills add xiongxianzhu/xskills --skill prd-creator -g -y
npx skills add xiongxianzhu/xskills --skill liquid-glass-ui -g -y
npx skills add xiongxianzhu/xskills --skill visual-style-dna -g -y
npx skills add xiongxianzhu/xskills --skill agnes-image -g -y
npx skills add xiongxianzhu/xskills --skill agnes-video -g -y
npx skills add xiongxianzhu/xskills --skill jelly-cut-reveal -g -y
npx skills add xiongxianzhu/xskills --skill wechat-red-packet-cover -g -y
npx skills add xiongxianzhu/xskills --skill dingtalk-log -g -y
npx skills add xiongxianzhu/xskills --skill obsidian-memory -g -y
npx skills add xiongxianzhu/xskills --skill cocos-mini-game -g -y
npx skills add xiongxianzhu/xskills --skill write-wechat-articles -g -y
npx skills add xiongxianzhu/xskills --skill docs-writer -g -y
npx skills add xiongxianzhu/xskills --skill write-articles -g -y
```

#### AI 漫剧

```bash
npx skills add xiongxianzhu/xskills --skill ai-drama-production -g -y
npx skills add xiongxianzhu/xskills --skill ai-novel-writer -g -y
npx skills add xiongxianzhu/xskills --skill novel-to-script -g -y
npx skills add xiongxianzhu/xskills --skill manju-short-video-polish -g -y
npx skills add xiongxianzhu/xskills --skill industrial-storyboard -g -y
npx skills add xiongxianzhu/xskills --skill director-storyboard-sheet -g -y
npx skills add xiongxianzhu/xskills --skill seedance-storyboard -g -y
npx skills add xiongxianzhu/xskills --skill jimeng-split-prompts -g -y
npx skills add xiongxianzhu/xskills --skill cover-motion-prompt -g -y
npx skills add xiongxianzhu/xskills --skill guofeng-beauty-portrait -g -y
npx skills add xiongxianzhu/xskills --skill guofeng-beauty-halfbody -g -y
npx skills add xiongxianzhu/xskills --skill cg-fashion-portrait -g -y
npx skills add xiongxianzhu/xskills --skill guofeng-beauty-cover -g -y
npx skills add xiongxianzhu/xskills --skill guofeng-beauty-turnaround -g -y
npx skills add xiongxianzhu/xskills --skill guofeng-handsome-male-turnaround -g -y
npx skills add xiongxianzhu/xskills --skill guofeng-character-3d-sheet -g -y
npx skills add xiongxianzhu/xskills --skill character-turnaround-sheet -g -y
npx skills add xiongxianzhu/xskills --skill chibi-character-redraw -g -y
npx skills add xiongxianzhu/xskills --skill fantasy-goddess-board -g -y
npx skills add xiongxianzhu/xskills --skill character-design-board -g -y
```

#### AI 音乐

```bash
npx skills add xiongxianzhu/xskills --skill suno-lyric-creator -g -y
npx skills add xiongxianzhu/xskills --skill music-mv-storyboard -g -y
```

## 卸载

使用 `npx skills remove` 卸载已安装技能，将示例中的 `api-docs` 替换为要卸载的技能名称。

| 场景 | 命令 |
| --- | --- |
| 交互选择全局技能 | `npx skills remove -g` |
| 卸载单个全局技能 | `npx skills remove api-docs -g -y` |
| 卸载多个全局技能 | `npx skills remove api-docs prd-creator -g -y` |
| 仅从 Cursor 全局卸载 | `npx skills remove api-docs -a cursor -g -y` |
| 卸载当前项目的技能 | `npx skills remove api-docs -y` |

全局安装的技能需加 `-g`；项目级卸载需在对应项目目录执行，不加 `-g`。去掉 `-y` 可保留确认提示。卸载后运行 `npx skills list -g`（项目级用 `npx skills list`），确认对应范围内已无该技能。

参数说明见 [Skills CLI 卸载文档](https://github.com/vercel-labs/skills/blob/main/docs/commands.md#skills-remove)。

## 推荐技能

| 技能 | 说明 |
| --- | --- |
| [frontend-design](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md) | 高完成度前端界面 |
| [ui-ux-pro-max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | 跨平台 UI/UX 设计，提供风格、配色、字体搭配与交互规范，支持按产品需求生成设计系统 |
| [shadcn](https://ui.shadcn.com/docs/skills) | shadcn/ui 组件发现、安装与组合；读取 `components.json` |
| [find-skills](https://github.com/vercel-labs/skills) | 对话中发现、安装技能 |
| [git-commit](https://skills.sh/github/awesome-copilot/git-commit) | 约定式提交；说 commit / push 触发提交与推送 |
| [prd](https://skills.sh/github/awesome-copilot/prd) | 规范化 PRD（本仓库：[prd-creator](./skills/prd-creator/SKILL.md)） |
| [stitch::extract-design-md](https://skills.sh/google-labs-code/stitch-skills/stitch::extract-design-md) | 从前端源码反推 DESIGN.md |
| [git-branch-naming](https://github.com/laurigates/claude-plugins/tree/main/git-plugin/skills/git-branch-naming) | 分支命名规范 |
| [design-taste-frontend](https://skills.sh/Leonxlnx/taste-skill/design-taste-frontend) | 反模板化落地页 / 作品集 |
| [skill-creator](https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md) | 创建与改进 Agent Skill |
| [vercel-react-best-practices](https://skills.sh/vercel-labs/agent-skills/react-best-practices) | Vercel 官方 React / Next.js 性能优化与代码审查指南 |
| [web-design-guidelines](https://skills.sh/vercel-labs/agent-skills/web-design-guidelines) | Web Interface Guidelines 审查 |
| [generate-image](https://skills.sh/github/awesome-copilot/generate-image) | OpenAI / Gemini 生图 |
| [documentation-writer](https://skills.sh/github/awesome-copilot/documentation-writer) | 基于 Diátaxis 框架的技术文档写作 |
| [create-agentsmd](https://skills.sh/github/awesome-copilot/create-agentsmd) | 为仓库生成 AGENTS.md 编码智能体操作指南，与 `create-llms` / `update-llms` 配套 |
| [documentation](https://github.com/anthropics/knowledge-work-plugins/blob/main/engineering/skills/documentation/SKILL.md) | 技术文档写作，覆盖 README、API、架构、运维手册与入职指南；与本仓库 `docs-writer` 对标 |
| [system-design](https://skills.sh/anthropics/knowledge-work-plugins/system-design) | 从需求、规模与约束出发设计系统边界、组件和技术架构 |
| [karpathy-guidelines](https://github.com/multica-ai/andrej-karpathy-skills) | 避免过度设计、精准改动 |
| [grilling](https://skills.sh/mattpocock/skills/grilling) | 拷问式需求访谈：按设计树分轮提问，直到达成共识才动手 |
| [grill-with-docs](https://github.com/mattpocock/skills/tree/main/skills/engineering/grill-with-docs) | 通过追问完善计划或设计，同步记录架构决策与术语表 |
| [improve-codebase-architecture](https://github.com/mattpocock/skills/tree/main/skills/engineering/improve-codebase-architecture) | 扫描代码库的架构改进机会，生成可视化 HTML 报告，并通过追问细化选定方案 |
| [handoff](https://github.com/mattpocock/skills/tree/main/skills/productivity/handoff) | 将当前对话整理为交接文档，供新智能体接续工作 |
| [to-spec](https://github.com/mattpocock/skills/tree/main/skills/engineering/to-spec) | 将已有对话整理为需求规格，并发布到项目任务跟踪工具 |
| [to-tickets](https://github.com/mattpocock/skills/tree/main/skills/engineering/to-tickets) | 将计划、规格或对话拆为可独立验证的端到端任务，标明依赖并发布 |
| [brainstorming](https://github.com/obra/superpowers/blob/main/skills/brainstorming/SKILL.md) | 写代码前先澄清需求、对比方案、确认设计（Superpowers 入口） |
| [hatch-pet](https://github.com/openai/skills/blob/main/skills/.curated/hatch-pet/SKILL.md) | 创建、修复、校验并打包 Codex 动画宠物与精灵图 |
| [jianying-editor](https://github.com/luoluoluo22/jianying-editor-skill) | 剪映 AI 自动化剪辑（录屏、字幕、Web 动效、导出） |
| [impeccable](https://skills.sh/pbakaus/impeccable/impeccable) | 生产级前端界面，避免通用 AI slop 美学 |
| [unslop](https://github.com/heydamir/unslop) | 审查现有界面，识别 AI 生成的套路化设计，按产品风格调整配色、间距和文案 |
| [diagram-design](https://skills.sh/cathrynlavery/diagram-design/diagram-design) | 单文件 HTML/SVG 图表生成：27 种图型，品牌风格引导，语义模式驱动 |
| [archify](https://github.com/tt-a1i/archify) | 生成可交互的架构、流程、时序与数据流图，输出可独立打开的 HTML |
| [humanizer](https://github.com/blader/humanizer) | 去除 AI 腔：按维基「AI 写作迹象」35 种模式把文本改写为自然人写作风格，不改变原意与事实 |
| [in-your-own-words](https://github.com/cursor/plugins/blob/main/pstack/skills/in-your-own-words/SKILL.md) | 用自己的话复述用户目标和要解决的问题，核对双方理解是否一致 |
| [reframe](https://github.com/cursor/plugins/blob/main/pstack/skills/reframe/SKILL.md) | 结合项目资料和相邻领域的专业术语，辨析问题并重写需求描述 |
| [sharpen](https://github.com/cursor/plugins/blob/main/pstack/skills/sharpen/SKILL.md) | 保持任务范围不变，补充一手资料、专业方法和验证标准，重写提示词 |
| [correct](https://github.com/cursor/plugins/blob/main/pstack/skills/correct/SKILL.md) | 找出智能体反复犯的错误，用架构、类型、静态检查或测试防止重犯 |
| [figure-it-out](https://github.com/cursor/plugins/blob/main/pstack/skills/figure-it-out/SKILL.md) | 为陌生的复杂任务设计分阶段流程，逐步验证假设并记录决策 |
| [show-me-your-work](https://github.com/cursor/plugins/blob/main/pstack/skills/show-me-your-work/SKILL.md) | 用 TSV 记录关键决策、理由、证据和结果，方便复核长时间或无人值守的任务 |

```bash
npx skills add anthropics/skills --skill frontend-design -g -y
npx skills add shadcn/ui --skill shadcn -g -y
npx skills add vercel-labs/skills --skill find-skills -g -y
npx skills add github/awesome-copilot --skill git-commit -g -y
npx skills add github/awesome-copilot --skill prd -g -y
npx skills add github/awesome-copilot --skill create-llms -g -y
npx skills add github/awesome-copilot --skill update-llms -g -y
npx skills add github/awesome-copilot@create-agentsmd -g -y
npx skills add google-labs-code/stitch-skills --skill stitch::extract-design-md -g -y
npx skills add laurigates/claude-plugins --skill git-branch-naming -g -y
npx skills add leonxlnx/taste-skill --skill design-taste-frontend -g -y
npx skills add anthropics/skills --skill skill-creator -g -y
npx skills add vercel-labs/agent-skills --skill vercel-react-best-practices -g -y
npx skills add vercel-labs/agent-skills --skill web-design-guidelines -g -y
npx skills add github/awesome-copilot --skill generate-image -g -y
npx skills add github/awesome-copilot --skill documentation-writer -g -y
npx skills add anthropics/knowledge-work-plugins --skill documentation -g -y
npx skills add anthropics/knowledge-work-plugins --skill system-design -g -y
npx skills add multica-ai/andrej-karpathy-skills --skill karpathy-guidelines -g -y
npx skills add mattpocock/skills --skill grilling -g -y
npx skills add mattpocock/skills --skill grill-with-docs -g -y
npx skills add mattpocock/skills --skill improve-codebase-architecture -g -y
npx skills add mattpocock/skills --skill handoff -g -y
npx skills add mattpocock/skills --skill to-spec -g -y
npx skills add mattpocock/skills --skill to-tickets -g -y
npx skills add obra/superpowers --skill brainstorming -g -y
npx skills add openai/skills --skill hatch-pet -g -y
npx skills add luoluoluo22/jianying-editor-skill --skill jianying-editor -g -y
npx skills add pbakaus/impeccable@impeccable -g -y
npx skills add heydamir/unslop --skill unslop -g -y
npx skills add cathrynlavery/diagram-design --skill diagram-design -g -y
npx skills add tt-a1i/archify --skill archify -g -y
npx skills add blader/humanizer --skill humanizer -g -y
npx skills add cursor/plugins --skill in-your-own-words -g -y
npx skills add cursor/plugins --skill reframe -g -y
npx skills add cursor/plugins --skill sharpen -g -y
npx skills add cursor/plugins --skill correct -g -y
npx skills add cursor/plugins --skill figure-it-out -g -y
npx skills add cursor/plugins --skill show-me-your-work -g -y
```

`ui-ux-pro-max` 使用官方 CLI 全局安装到 `~/.agents/skills/`，可跨项目使用。搜索脚本需要 Python 3：

```bash
npx ui-ux-pro-max-cli init --ai universal --global
```

## 故障排查

| 现象 | 原因 | 处理 |
| --- | --- | --- |
| `No skills found` | 源路径错误或 `SKILL.md` 前言无效 | 用 `xiongxianzhu/xskills`，勿用 `…/skills` |
| 安装后未生效 | 未全局安装或智能体路径不对 | `npx skills list -g`；加 `-a cursor`；重启 IDE |
| 私有仓库装不上 | CLI 默认克隆公开仓库 | 设为公开，或 `git clone` 后 `npx skills add . -g -y` |
| 权限错误 | 无法写入 `~/.cursor/skills/` 等 | 检查目录权限，或去掉 `-g` 做项目级安装 |

## 发布

推送到 GitHub 即发布，无需 npm：

```bash
git push origin main
```

已安装用户更新：`npx skills update api-docs`。

## 许可

[MIT License](./LICENSE)
