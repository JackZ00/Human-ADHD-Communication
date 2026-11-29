# JZ
统一 Agent 表达 Skill：结论优先、降低认知负荷、视觉优先、渐进式披露。

## Install / 安装
将仓库内容放入支持 Agent Skills 的运行时所配置的技能目录下的 jz 文件夹。入口为 SKILL.md，references 必须保留相对路径。不同运行时安装方式不同；不要假设 Grok Bot 已支持该目录或自动发现机制。
如果只支持系统指令，可将 SKILL.md 核心规则作为用户表达偏好，并在需要时通过文件读取工具加载相应模块。
要求运行时具备文件读取能力，才能实现真正的按需加载；如果平台强制预加载所有文件，本 Skill 不能改变该行为。

## Use / 使用
普通问题只使用 SKILL.md。关系、数据、比较、交互报告、长文分别读取对应 reference。避免重复读取已在上下文中的同一版本。
适用于人机汇报，不强制改变 Agent 间机器通信格式。

## Validation / 验收
运行 tests/check.py 检查本地结构；按 tests/cases.md 进行同模型对照测试。实际 Input/Output/Cached Tokens 以运行时记录为准。
当前为初始实现；尚未完成 Grok Bot 运行时实测或模型效果对照实验。
