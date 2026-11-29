# Human-ADHD-Communication

> **Think Deep. Speak Simple.**  
> 深度思考，极简表达。

An Agent Skill for visual-first, concise, accessible human communication, with original specialist workflows loaded only when needed.

[快速安装](#快速安装) · [使用示例](#使用示例) · [判断逻辑](#判断逻辑) · [token-控制](#token-控制) · [English overview](#english-overview)

## 这个项目是做什么的？

让 Agent 把复杂的信息变成用户可以快速理解、判断和执行的内容。

它面向希望降低认知负荷的用户，特别考虑 ADHD、阅读障碍和视觉化阅读偏好。它不是医疗工具，也不假设所有用户有相同需求。

| 常见问题 | Human-ADHD-Communication |
|---|---|
| 长段文字，读完才知道结论 | 第一句直接回答 |
| 多个观点堆在一起 | 一句一事、线性逻辑 |
| 需要自己梳理关系 | 流程图、结构图、对比图 |
| 复杂报告难以扫读 | 首屏结论，细节按需展开 |
| 为了简短丢掉事实 | 保留数字、条件、风险与证据 |
| 每轮加载过多 Skill | 单一入口，按需调用原始能力 |

**目标不是少思考，而是让用户少花时间理解。**

## 快速安装

**ChatGPT 云端：** [下载 master ZIP](https://github.com/JackZ00/Human-ADHD-Communication/archive/refs/heads/master.zip)，在 Plugins → Skills → Add → Upload from your computer 上传。此包只有一个根 SKILL.md。实际上传、安全扫描和账户权限仍需验证。

### 方式 A：安装单入口 Skill

```bash
git clone https://github.com/JackZ00/Human-ADHD-Communication.git human-adhd-communication
cd human-adhd-communication
```

将整个目录放入 Agent 支持的 Skill 搜索路径，或通过其 Skill 管理界面注册根目录的 [SKILL.md](SKILL.md)。

**只注册一个入口：human-adhd-communication。** 不要分别自动注册 references/engines/ 内的原始 Skill，否则可能重复加载。

| 环境 | 安装方式 |
|---|---|
| Codex CLI / Claude Code / 其他 Agent Skills 客户端 | 使用该客户端版本配置的技能目录 |
| Grok Bot | 使用其 Skill 管理入口，保留完整目录并确认嵌套文件读取能力 |
| 只支持系统提示词的环境 | 使用根 SKILL.md；无文件读取能力时只能体验核心规则 |

上述运行环境尚未进行实际安装验证。具体目录、调用语法及文件读取能力由宿主决定。

### 方式 B：快速体验（无需安装）

将以下指令发送给 Agent：

> 第一行直接回答问题，一句一事，只保留影响判断的信息。根据我需要理解的内容选择极简文字、图形或交互报告。保留关键事实、风险和不确定性。

这只是核心风格体验，不等于完整 Skill。

### 方式 C：获取完整上游资源（可选）

```bash
git clone --branch full-upstream --recurse-submodules https://github.com/JackZ00/Human-ADHD-Communication.git human-adhd-communication-local
```

默认分支不含子模块；上述命令仅用于获取独立的本地完整版本。渲染、转录或其他扩展工具可能需要额外依赖；执行前核对原项目文档和权限。

## 使用示例

正常提问即可，不必每次选择模块。若客户端支持显式 Skill 调用，可以按其语法指定 human-adhd-communication。

| 用户指令 | 输出形式 | 预期调用 |
|---|---|---|
| 服务器现在正常吗？ | 一句状态结论 | 根 SKILL.md |
| 整理我的零散想法 | 结构化方案与行动 | dx-dump |
| 总结这份长报告 | 结论、依据、待决定事项 | dx-read |
| 整理这段语音 | 转录与结构化信息 | dx-voice |
| 帮我理清需求 | 必要问题与方案 | dx-interview |
| 写一封自然简短的邮件 | 保留个人语气的草稿 | dx-write |
| 画出系统的数据流 | 关系图或流程图 | dx-map / 原生图形 |
| 简短解释这个技术错误 | 保留命令和错误的精简文字 | Caveman |
| 把数据做成可交互 HTML | 图表、筛选、可展开明细 | Visual Explainer + 必要依赖 |

### Before / After（示意）

**场景一：状态汇报**

Before：服务器整体运行良好，目前各主要服务均处于正常状态，没有发现需要立即采取行动的问题。

After：**服务器运行正常，无需处理。**

**场景二：解释数据异常**

Before：销售额有所下滑，可能涉及曝光、转化、价格等不同因素，需要进一步综合分析。

After：**销售额下降，已观察到曝光减少；原因仍待核实。**

```mermaid
flowchart LR
    A["观察：曝光减少"] -. 待验证 .-> B["流量减少"]
    B -. 待验证 .-> C["观察：销售额下降"]
    D["转化率 / 价格 / 库存"] -. 待核查 .-> C
```

以上为虚拟示例；实际输出不能把相关性当作已证实因果。

**场景三：复杂业务报告**

首屏给出结论、关键异常与待决定事项；第二层展示证据图表；第三层提供原始数据及口径。

## 判断逻辑

不是按问题字数选择 Skill，而是按当前任务的表达瓶颈选择能力。

```mermaid
flowchart TD
    A["用户输入"] --> B["根 SKILL.md：识别目标"]
    B --> C{"简单问题，直接回答即可？"}
    C -->|是| Z["核心规则与输出验收"]
    C -->|否| D{"输入需要整理？"}
    D -->|是| E["DxSkills：选择必要模块"]
    D -->|否| F{"表达瓶颈是什么？"}
    E --> F
    F -->|结构复杂| G["ADHD Responder"]
    F -->|技术语言需要精简| H["Caveman"]
    F -->|视觉理解| I["原生图形 / dx-map / Visual Explainer"]
    F -->|无需额外能力| J["检查交付要求"]
    G --> J
    H --> J
    I --> J
    J -->|存在明确缺口| K["只加载缺失模块或依赖"]
    K --> J
    J -->|已满足| Z
```

这些引擎不是固定流水线。只有存在独立需求时才组合调用。

### 如何选择输出形式？

| 用户需要理解什么 | 优先形式 | 判断条件 |
|---|---|---|
| 结果、状态 | 极简文字 | 直接读懂即可 |
| 操作顺序 | 编号 / 流程图 | 是否存在分支、依赖 |
| 原因、关系 | 因果图 / 结构图 | 图比文字更容易理解 |
| 数据变化 | 折线图 / 柱状图 | 趋势或差异 |
| 方案取舍 | 小表 / 并排对比 | 同维度比较 |
| 多维复杂信息 | HTML / 交互报告 | 需要筛选、展开或交互 |

原生图形足够时不强制生成 HTML。没有渲染能力时使用可读的替代形式，并说明限制。

### 规则冲突

用户要求与安全 > 事实完整性 > 可读性 > 极简表达 > 引擎风格。

例如，Caveman 的精简规则不能破坏 dx-write 的真实个人语气；风险、否定条件、不可逆操作必须表达清楚；视觉效果不能替代证据。

详见 [references/routing.md](references/routing.md)。

## 四个原始引擎如何协作

| 引擎 | 表达链位置 | 原始能力 |
|---|---|---|
| [ADHD Responder](references/engines/adhd-responder/workflow.md) | 信息组织、输出检查 | 表达结构、阅读锚点、步骤与自检 |
| [DxSkills](references/engines/dxskills/) | 输入理解、信息整理、写作 | 六个原始子技能及模板 |
| [Caveman](references/engines/caveman/skills/caveman/workflow.md) | 语言生成 | 技术事实保护、精简模式及例外 |
| [Visual Explainer](references/engines/visual-explainer/plugins/visual-explainer/workflow.md) | 视觉生成 | 设计规范、命令、模板、渲染设计参考 |

<details>
<summary>展开：DxSkills 的六个模块</summary>

| 模块 | 功能 |
|---|---|
| [dx-dump](references/engines/dxskills/skills/dx-dump/workflow.md) | 零散想法 → 结构化方案 |
| [dx-read](references/engines/dxskills/skills/dx-read/workflow.md) | 长文 → 重点、证据和决策 |
| [dx-write](references/engines/dxskills/skills/dx-write/workflow.md) | 草稿 → 保留原有语气 |
| [dx-interview](references/engines/dxskills/skills/dx-interview/workflow.md) | 不明确需求 → 分阶段访谈 |
| [dx-map](references/engines/dxskills/skills/dx-map/workflow.md) | 关系与流程 → 空间结构 |
| [dx-voice](references/engines/dxskills/skills/dx-voice/workflow.md) | 语音 → 结构化内容 |

</details>

## Token 控制

**安装全部能力，不等于每轮都读取全部能力。**

| 任务路径 | 额外加载 |
|---|---|
| 简单问题 | 0 个额外模块 |
| 一般专项任务 | 1 个主要模块 |
| 组合任务 | 只补充确实缺少的能力 |
| 复杂视觉任务 | 原始视觉工作流及必要依赖 |

每次读取额外文件前判断：不读取它，当前交付会缺少什么？没有明确缺口，就停止加载。

不预读全部目录；不重复读取当前上下文已有的同版本文件；不为生成页面读取渲染器全部源码；不默认启用上游自动更新、后台服务或全局激活。README 是人类文档，不是每轮必读文件。

这是提示词层的按需加载机制，不是硬性 Token 限制器。如果宿主强制注入所有文件，或保留大量历史上下文，本 Skill 的规则无法单独消除这些成本。

### 如何验证节省效果？

使用同一模型、任务、参数和可比缓存条件，对比无 Skill、四个入口全量加载、历史 v1、当前版本。记录 Input / Output / Cached Tokens、文件读取路径、响应时间、事实遗漏及阅读体验。

**目前尚无本项目的实际 Token 对照结果。** 不将上游 Caveman 的性能数字当作本项目的测试成绩。

测试方法：[references/validation.md](references/validation.md) · [测试案例](references/test-cases.md)。

## 项目结构

```text
human-adhd-communication/
├── SKILL.md             # 唯一入口
├── references/
│   ├── routing.md       # 按需调用
│   ├── engines/         # 四个原始引擎的非执行参考文件
│   ├── validation.md
│   └── test-cases.md
├── README.md
└── SOURCES.md
```

完整本地工具、脚本及上游子模块保留在 [full-upstream 分支](https://github.com/JackZ00/Human-ADHD-Communication/tree/full-upstream)。默认分支为云端单一 Skill 格式，不附带可执行脚本或本地渲染器。

## 验收与限制

| 检查项 | 目标 |
|---|---|
| 结论定位 | 5 秒内找到重点 |
| 简单问题 | 0 个额外模块 |
| 事实完整性 | 数字、条件、风险、证据不遗漏 |
| 阅读顺序 | 不需要用户重新整理信息 |
| 视觉质量 | 实际完成必要渲染及检查 |
| 成本 | 用真实运行数据验证 |

五秒是设计目标，而非临床指标。尚未完成 Grok Bot 运行测试、Token 实测、逐文件一致性及完整许可证审计。

## 来源与授权

- [ADHD Responder](https://github.com/dean652/claude-adhd-skill) — MIT
- [DxSkills](https://github.com/sounny/dxskills) — MIT
- [Caveman](https://github.com/JuliusBrussee/caveman) — Apache-2.0，含历史 MIT 和第三方声明
- [Visual Explainer](https://github.com/nicobailon/visual-explainer) — MIT

保留上游许可及版权声明；锁定版本、范围与限制见 [SOURCES.md](SOURCES.md)。不代表上游作者背书；重新分发前核查对应文件授权。

## English overview

Human-ADHD-Communication is a single-entry agent skill designed to reduce reading and cognitive load through answer-first language, visual explanations, linear structure, and progressive disclosure. It integrates original specialist workflows rather than replacing them with summaries.

Register only the root SKILL.md. Simple questions use the root alone; specialist tasks load only the relevant original modules and required dependencies. Stop reading when the output requirements are satisfied. Runtime compatibility and token savings are not yet benchmarked.

**Less reading. More understanding.**
