# Academic Report Workflow

**中文（默认）** | [English](README.en.md)

**学术与技术报告全流程工作流 Skill**

一个面向正式研究与技术文档的可复用 Google Antigravity Agent Skill，覆盖需求分析、研究设计、文献核验、报告撰写、技术审查、格式验收、独立审计与定稿冻结。

- GitHub 仓库：`https://github.com/l535304334/academic-report-workflow-skill`
- 当前版本：`v1.0.0`

## 1. 适用范围

- 毕业设计、开题报告
- 学术论文、文献综述
- 技术报告、系统设计报告
- 可行性研究报告
- 科研项目申请书、研究方案
- 其他有正式要求、证据约束与交付规范的文档

本 Skill 不适用于普通邮件、聊天消息、纯创意写作或一般代码开发，除非用户明确要求采用本工作流。

## 2. 目录结构

```text
academic-report-workflow-skill/
├── .agents/
│   └── skills/
│       └── academic-report-workflow/
│           ├── SKILL.md
│           ├── references/
│           │   ├── academic-writing.md
│           │   ├── document-formatting.md
│           │   ├── independent-audit.md
│           │   ├── literature-verification.md
│           │   ├── requirements-analysis.md
│           │   ├── technical-review.md
│           │   ├── token-management.md
│           │   └── workflow.md
│           ├── templates/
│           │   ├── DECISIONS.md
│           │   ├── FINAL_ACCEPTANCE.md
│           │   ├── LITERATURE_LEDGER.md
│           │   ├── PROJECT_CONTEXT.md
│           │   ├── REQUIREMENTS.md
│           │   └── REVIEW_REPORT.md
│           └── checklists/
│               ├── drafting-checklist.md
│               ├── final-delivery-checklist.md
│               └── prewriting-checklist.md
├── examples/
│   └── example-prompts.md
├── scripts/
│   ├── run_tests.py
│   ├── update-global-skill.ps1
│   └── validate_package.py
├── tests/
│   └── test_skill_package.py
├── CHANGELOG.md
├── CONTRIBUTING.md
├── LICENSE-DECISION.md
├── README.md
├── README.en.md
└── .gitignore
```

## 3. 安装、更新与调用

### 方式一：安装为本机全局 Skill（推荐跨项目复用）

Antigravity 官方个人全局 Skill 目录（Windows）为：

```text
%USERPROFILE%\.gemini\config\skills\academic-report-workflow\
```

可通过仓库自带的 PowerShell 脚本一键安装或从 GitHub 更新。该脚本支持**幂等 SHA 校验**：在联网更新时会先通过 `git ls-remote` 比对远端 `main` 最新提交 SHA 与本地已安装记录（保存在 `%USERPROFILE%\.gemini\config\skill-backups\academic-report-workflow.sha`）；若已是最新版本则直接跳过克隆和重复备份（传入 `-Force` 可强制重装）。覆盖更新前会自动备份旧版本并逐文件校验 SHA-256：

```powershell
# 从 GitHub 安装或检查更新到全局 Skill 目录
powershell -ExecutionPolicy Bypass -File scripts/update-global-skill.ps1

# 强制重新安装（跳过 SHA 一致性快路径）
powershell -ExecutionPolicy Bypass -File scripts/update-global-skill.ps1 -Force

# 或从当前本地仓库目录离线安装
powershell -ExecutionPolicy Bypass -File scripts/update-global-skill.ps1 -LocalSource .
```

安装完成后应存在：

```text
%USERPROFILE%\.gemini\config\skills\academic-report-workflow\SKILL.md
```

全局安装或更新后，请重启或重新加载 Antigravity，并在 `Customizations`（自定义）> `Skills`（技能）界面确认 `academic-report-workflow` 已加载。

#### 关于自动更新

`scripts/update-global-skill.ps1` 已内置“无更新秒退、有更新才下载备份”的幂等检查，可直接配合以下任一方式实现定时自动拉取：

- **Windows 任务计划程序（推荐）**：定时或登录时执行 `powershell -ExecutionPolicy Bypass -File "<脚本路径>"`，不依赖 Antigravity 客户端常开。
- **Antigravity `/schedule`**：在应用内配置周期性任务触发上述更新命令。
- **说明**：脚本自动更新的是磁盘上的全局 Skill 文件；如果更新发生时 Antigravity 桌面端或 IDE 正在运行，仍需重启/重载（或 CLI 中运行 `/skills reload`）才会加载新版元数据。

### 方式二：作为工作区 Skill 随仓库使用

1. 克隆本仓库或下载解压 `academic-report-workflow-skill`。
2. 在 Antigravity 中打开工作区根目录，或将 `.agents/skills/academic-report-workflow/` 放入目标项目的 `.agents/skills/` 下。
3. 工作区 Skill 的标准路径：

```text
<workspace-root>/.agents/skills/academic-report-workflow/SKILL.md
```

> 作用域优先级说明：根据 Google Antigravity 官方文档，工作区 `.agents/skills/` 优先级高于全局 `~/.gemini/config/skills/`，后者高于 `~/.agents/skills/`。若同一机器既安装了全局版又在当前项目放置了工作区版，将优先加载当前工作区版本。

### 在其他 Antigravity 项目中调用

安装为全局 Skill 后，在任意项目的对话框中输入 `/academic-report-workflow` 并附带目标模式即可调用，也可直接描述正式报告任务由 Agent 自动触发。

## 4. 使用示例

先初始化项目，不要立即写作（`PLAN`）：

```text
/academic-report-workflow
请以 PLAN 模式初始化当前项目。先盘点正式任务书、原始模板和现有资料，建立需求追踪矩阵与问题清单。暂不撰写正文、暂不修改原始文件。
```

检索并核验文献（`RESEARCH`）：

```text
/academic-report-workflow
请以 RESEARCH 模式围绕研究问题检索一手文献（含反例与局限），记录 L1/L2/L3 核验级别和证据矩阵，先核验证据再形成结论。暂不撰写正文。
```

只审查、不修改（`REVIEW`）：

```text
/academic-report-workflow
请以 REVIEW 模式审查指定报告。只输出有证据的问题、P0-P3 严重程度和修改建议，严格只读，不修改或新建任何文件。
```

按确认意见定向修改（`REVISE`）：

```text
/academic-report-workflow
请以 REVISE 模式，只处理已确认的 P0/P1 问题 [IDs]。保持已通过内容不变，不扩大修改范围，完成后提供修改清单与针对性复核证据。
```

格式与模板修复（`FORMAT`）：

```text
/academic-report-workflow
请以 FORMAT 模式按官方主模板修复指定文档的样式、图表编号、参考文献格式与分页排版，不得修改技术方案、研究方法或实验结论。
```

最终独立验收（`AUDIT`）：

```text
/academic-report-workflow
请以 AUDIT 模式独立验收最终交付物。直接核对实际文件与验收矩阵，不采信执行者自报的 PASS，未检查项目必须标记 NOT CHECKED，不修改文件。
```

定稿归档与冻结（`FREEZE`）：

```text
/academic-report-workflow
请以 FREEZE 模式完成定稿归档：保留全部历史版本（不删除旧版），记录最终文件名、版本号、日期与 SHA-256 校验值，满足停止条件后停止继续润色。
```

更多八种模式的英文提示词示例见 [examples/example-prompts.md](examples/example-prompts.md)。

## 5. 八种核心工作模式与边界

| 模式 | 用途 | 核心边界约束 |
|---|---|---|
| `PLAN` | 项目初始化、需求分析、路线规划 | 先读正式要求与原始模板，不撰写正文 |
| `RESEARCH` | 文献检索、证据核验、研究设计 | 禁止先定结论再凑文献，区分 L1/L2/L3 核验 |
| `DRAFT` | 正式报告撰写 | 以官方模板为主件，禁止将计划功能写成已实现 |
| `REVIEW` | 独立审查，只给意见 | 严格只读，禁止擅自修改或新建文件 |
| `REVISE` | 根据确认意见定向修改 | 禁止无故重写已通过内容或无限扩展问题 |
| `FORMAT` | 文档格式和排版修复 | 禁止擅自改变技术方案、研究方法或结论 |
| `AUDIT` | 独立最终验收 | 核对实际交付物，未检查项不得标记 `PASS` |
| `FREEZE` | 正式定稿、归档和版本冻结 | 禁止擅自删除历史版本，达标后必须停止修改 |

用户明确指定的模式优先；不得因为 Skill 被调用就自动跑完全部阶段。

## 6. 模型与个人偏好

本 Skill 不将某一模型供应商或型号写死为通用要求。执行时必须遵守用户在当前对话、项目规则或个人配置中明确给出的模型限制、思考强度和额度约束。

如需设置本地个人偏好，可在本地项目根目录创建 `USER_PREFERENCES.md`（已在 `.gitignore` 中默认忽略），避免把私人配置误推送到公开仓库。

## 7. 自动化验证与测试

在仓库根目录执行：

```bash
python scripts/validate_package.py
python scripts/run_tests.py
```

其中 `validate_package.py` 检查目录结构、YAML 元数据、引用完整性、UTF-8 编码、模板完整性、规则一致性、示例覆盖、敏感信息/项目专属残留及空/重复文件；`run_tests.py` 额外执行故障注入测试与 PowerShell 脚本语法检查。

> 说明：离线脚本不能替代在 Antigravity 实际运行环境中的界面加载与交互式调用检查。

## 8. 版本与许可

- 当前正式版本：`v1.0.0`。
- **尚未指定开源许可证**：本仓库暂未选择或附带开源许可证（详见 [LICENSE-DECISION.md](LICENSE-DECISION.md)），不默认授予再分发或衍生授权。如需对外授权，请由仓库所有者明确决定并添加相应 `LICENSE` 文件。

## 9. 官方参考

- [Google Antigravity — Agent Skills](https://antigravity.google/docs/skills)
- [Google Antigravity — Customization discovery](https://antigravity.google/docs/customization-discovery)

官方文档可能更新；若安装路径或界面入口变化，以当前官方文档为准。
