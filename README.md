# Academic Report Workflow

**学术与技术报告全流程工作流 Skill**

一个面向正式研究与技术文档的可复用 Agent Skill，覆盖需求分析、研究设计、文献核验、报告写作、技术审查、格式验收、独立审计和定稿冻结。

本仓库同时是一个可直接由 Google Antigravity 识别的 Skill 项目。

## 1. 适用范围

- 本科毕业设计、开题报告
- 学术论文、文献综述
- 技术报告、系统设计报告
- 可行性研究报告
- 科研项目申请书、研究方案
- 其他有正式要求、证据和交付规范的文档

本 Skill 不适用于普通邮件、聊天消息、纯创意写作或一般代码开发，除非用户明确要求采用本工作流。

## 2. 目录结构

```text
academic-report-workflow/
├── .agents/
│   └── skills/
│       └── academic-report-workflow/
│           ├── SKILL.md
│           ├── references/
│           ├── templates/
│           └── checklists/
├── examples/
├── scripts/
├── README.md
├── CHANGELOG.md
├── CONTRIBUTING.md
└── .gitignore
```

## 3. 在 Antigravity 中使用

### 作为工作区 Skill

1. 下载本仓库 ZIP 并解压。
2. 在 Antigravity 中打开解压后的最外层 `academic-report-workflow` 文件夹。
3. 等待 Antigravity 扫描工作区自定义项。
4. 在对话框输入：

```text
/academic-report-workflow
```

也可以直接描述任务，由 Agent 根据 Skill 的描述判断是否调用。

工作区 Skill 的标准位置：

```text
<workspace-root>/.agents/skills/academic-report-workflow/SKILL.md
```

### 安装为全局 Skill

若希望在所有 Antigravity 项目中使用，将整个：

```text
.agents/skills/academic-report-workflow/
```

复制到 Windows 用户目录：

```text
%USERPROFILE%\.gemini\config\skills\academic-report-workflow\
```

最终应存在：

```text
%USERPROFILE%\.gemini\config\skills\academic-report-workflow\SKILL.md
```

全局安装后，关闭并重新打开 Antigravity，或使用界面中的 Customizations/Skills 管理入口确认已加载。

> 注意：工作区 Skill 适合随 GitHub 仓库共享；全局 Skill 适合个人跨项目使用。两者可以同时存在。若同名 Skill 同时存在，Antigravity 的作用域优先级以官方文档为准。

## 4. 推荐调用方式

先初始化项目，不要立即写作：

```text
/academic-report-workflow
请以 PLAN 模式初始化当前项目。先盘点正式要求、原始模板和现有资料，建立需求追踪矩阵与问题清单。暂不撰写正文、暂不修改原始文件。
```

只审查、不修改：

```text
/academic-report-workflow
请以 REVIEW 模式审查指定报告。只给出有证据的问题、严重程度和修改建议，不修改或生成文件。
```

按意见定向修改：

```text
/academic-report-workflow
请以 REVISE 模式，只处理已确认的 P0/P1 问题。保持其他已通过内容不变，完成后提供修改清单和针对性复核证据。
```

最终独立验收：

```text
/academic-report-workflow
请以 AUDIT 模式独立验收最终交付物。不要采信执行者自报的 PASS；直接检查实际文件和证据。未检查项目标记 NOT CHECKED。
```

## 5. 核心工作模式

| 模式 | 用途 | 是否默认修改文件 |
|---|---|---|
| PLAN | 初始化、拆解要求、制定路线 | 否 |
| RESEARCH | 文献、证据、研究设计 | 否，除非明确要求 |
| DRAFT | 起草报告 | 是，按要求 |
| REVIEW | 独立审查，只给意见 | 否 |
| REVISE | 根据已确认意见定向修改 | 是 |
| FORMAT | 排版、模板和格式修复 | 是 |
| AUDIT | 独立最终验收 | 否 |
| FREEZE | 定稿、归档、版本冻结 | 仅按明确授权执行 |

用户明确指定的模式优先。不得因为 Skill 被调用就自动执行全部阶段。

## 6. 模型与个人偏好

本 Skill 不将某一模型供应商或型号写死为通用要求。执行时必须遵守用户在当前对话、项目规则或个人配置中明确给出的模型限制、思考强度和额度约束。

如需设置长期个人偏好，可在自己的本地项目根目录创建 `USER_PREFERENCES.md`，并在 `.gitignore` 中保持忽略，避免把私人配置误推送到公开仓库。

## 7. 验证 Skill 包

在仓库根目录执行：

```bash
python scripts/validate_package.py
```

该脚本仅检查基础目录、SKILL.md 元数据和引用文件是否存在，不代替 Antigravity 内的真实加载测试。

## 8. 版本与许可

当前为初始版本 `1.0.0`。上传 GitHub 前，请自行选择并添加适合的开源许可证。仓库未预置许可证，避免替用户擅自决定授权范围。

## 9. 官方文档

- [Google Antigravity — Agent Skills](https://antigravity.google/docs/skills/)
- [Google Antigravity — Customization discovery](https://antigravity.google/docs/customization-discovery/)

官方文档可能更新；若安装路径或界面发生变化，以当前官方文档为准。
