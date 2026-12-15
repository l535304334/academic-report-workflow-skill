# Academic Report Workflow

[中文](README.md) | **English**

**End-to-End Academic & Technical Report Workflow Skill**

A reusable Google Antigravity Agent Skill for formal research and technical documents, covering requirements analysis, research design, literature verification, drafting, technical review, formatting compliance, independent audit, and version freezing.

- GitHub Repository: `https://github.com/l535304334/academic-report-workflow-skill`
- Current Release: `v1.0.0`

## 1. Scope

- Theses and graduation design proposals
- Academic papers and literature reviews
- Technical reports and system design specifications
- Feasibility studies
- Research grant proposals and study plans
- Other formal deliverables governed by explicit requirements, evidence standards, and layout templates

Do not use this Skill for ordinary emails, casual chat messages, creative writing, or general software engineering unless the user explicitly asks for this workflow.

## 2. Repository Structure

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

## 3. Installation, Updates, and Invocation

### Option A: Global Skill Installation (Recommended for Cross-Project Use)

Antigravity's personal global Skills directory on Windows is:

```text
%USERPROFILE%\.gemini\config\skills\academic-report-workflow\
```

Use the included PowerShell script to install or update directly from GitHub. The script performs an **idempotent SHA check** via `git ls-remote` against the recorded local SHA (`%USERPROFILE%\.gemini\config\skill-backups\academic-report-workflow.sha`): if already up to date, it exits immediately without cloning or creating redundant backups (pass `-Force` to reinstall). Whenever files are updated, the script backs up the previous installation and verifies byte-for-byte SHA-256 parity:

```powershell
# Install or update from GitHub into the global Skills directory
powershell -ExecutionPolicy Bypass -File scripts/update-global-skill.ps1

# Force a clean reinstall (skip fast SHA check)
powershell -ExecutionPolicy Bypass -File scripts/update-global-skill.ps1 -Force

# Or install offline from the local repository root
powershell -ExecutionPolicy Bypass -File scripts/update-global-skill.ps1 -LocalSource .
```

After installation, the following file must exist:

```text
%USERPROFILE%\.gemini\config\skills\academic-report-workflow\SKILL.md
```

Restart or reload Antigravity after installing or updating globally, then verify `academic-report-workflow` under `Customizations` > `Skills`.

#### Automatic Updates

Because `scripts/update-global-skill.ps1` only downloads and replaces files when the remote `main` commit SHA changes, you can pair it with a lightweight scheduler:

- **Windows Task Scheduler (recommended)**: run `powershell -ExecutionPolicy Bypass -File "<path-to-script>"` on sign-in or a weekly schedule without keeping Antigravity open.
- **Antigravity `/schedule`**: trigger the same script periodically inside Antigravity.
- **Limitation**: updating files on disk does not reload an already-running Antigravity App/IDE window until you restart/reload (or run `/skills reload` in Antigravity CLI).

### Option B: Workspace Skill

1. Clone this repository or extract the package.
2. Open the repository root in Antigravity, or copy `.agents/skills/academic-report-workflow/` into your target project's `.agents/skills/` folder.
3. Standard workspace Skill path:

```text
<workspace-root>/.agents/skills/academic-report-workflow/SKILL.md
```

> Precedence note: per Google Antigravity documentation, workspace `.agents/skills/` overrides global `~/.gemini/config/skills/`, which in turn overrides `~/.agents/skills/`.

### Invoking from Any Antigravity Project

Once installed globally, type `/academic-report-workflow` followed by the desired mode in any workspace chat, or describe a formal report task so the agent activates the Skill automatically.

## 4. Usage Examples

Initialize without drafting (`PLAN`):

```text
/academic-report-workflow
Use PLAN mode. Inspect the official brief, original template, and source materials before drafting. Build PROJECT_CONTEXT.md, REQUIREMENTS.md, open questions, and the stage plan. Do not draft prose or modify source files.
```

Verify literature before drawing conclusions (`RESEARCH`):

```text
/academic-report-workflow
Use RESEARCH mode. Search primary sources on [topic], including disconfirming evidence, record L1/L2/L3 verification levels in LITERATURE_LEDGER.md, and build a claim-to-source evidence matrix.
```

Read-only review (`REVIEW`):

```text
/academic-report-workflow
Use REVIEW mode. Inspect [files] and output evidence-backed P0-P3 findings only. Strictly read-only: do not edit, create, or overwrite files.
```

Targeted revision (`REVISE`):

```text
/academic-report-workflow
Use REVISE mode. Address only the confirmed findings [IDs]. Keep already-approved sections intact, do not broaden scope, and report targeted regression checks.
```

Formatting repair (`FORMAT`):

```text
/academic-report-workflow
Use FORMAT mode. Fix styles, numbering, tables, figures, citations, and pagination in [file] strictly following the official master template. Do not alter technical design, methods, or conclusions.
```

Independent final audit (`AUDIT`):

```text
/academic-report-workflow
Use AUDIT mode. Inspect the actual deliverables directly against FINAL_ACCEPTANCE.md. Never rely on self-reported PASS statuses. Mark uninspected items as NOT CHECKED and do not modify files.
```

Formal freeze and archive (`FREEZE`):

```text
/academic-report-workflow
Use FREEZE mode. Archive prior versions without deleting any historical versions, record the final version, date, and SHA-256 checksums, and stop optional polishing.
```

See [examples/example-prompts.md](examples/example-prompts.md) for the complete prompt set across all 8 modes.

## 5. Eight Workflow Modes & Invariants

| Mode | Purpose | Key Boundary |
|---|---|---|
| `PLAN` | Project intake, requirement traceability, stage plan | Inspect brief & template first; no report drafting |
| `RESEARCH` | Literature search, verification, study design | Never pick conclusions first; track L1/L2/L3 evidence |
| `DRAFT` | Formal report drafting | Use official template as master; never present planned work as completed |
| `REVIEW` | Independent review, findings only | Strictly read-only; never edit or create files |
| `REVISE` | Targeted fixes for confirmed findings | Never rewrite approved content or expand scope endlessly |
| `FORMAT` | Layout, style, and template repair | Never alter technical design, methods, or conclusions |
| `AUDIT` | Independent final acceptance check | Inspect actual artifacts; never mark `NOT CHECKED` as `PASS` |
| `FREEZE` | Final release, archive, and stop | Never delete historical versions; stop polishing once ready |

User-specified modes take precedence; invoking the Skill never authorizes running all stages automatically.

## 6. Model & Personal Preferences

This Skill does not hardcode any model vendor or identifier. Execution must respect whatever model, reasoning effort, and quota constraints the user specifies in the conversation or local configuration.

For personal preferences, create `USER_PREFERENCES.md` in your local project root (ignored by `.gitignore`) so private settings are never pushed to a public repository.

## 7. Automated Validation & Tests

Run from the repository root:

```bash
python scripts/validate_package.py
python scripts/run_tests.py
```

`validate_package.py` verifies directory layout, YAML frontmatter & limits, link integrity, UTF-8 encoding, template completeness, workflow consistency, 8-mode prompt coverage, project-specific leaks, secrets/PII, and file hygiene; `run_tests.py` additionally runs fault-injection tests and PowerShell syntax checks.

> Note: offline scripts do not replace live Antigravity UI discovery and interactive invocation checks.

## 8. Version & License

- Current release: `v1.0.0`.
- **No license specified yet**: this repository does not include or select an open-source license (see [LICENSE-DECISION.md](LICENSE-DECISION.md)), and reuse rights are not granted by default. The repository owner should explicitly choose and add a `LICENSE` file before granting public reuse permissions.

## 9. Official References

- [Google Antigravity — Agent Skills](https://antigravity.google/docs/skills)
- [Google Antigravity — Customization discovery](https://antigravity.google/docs/customization-discovery)

Official documentation may evolve; defer to the latest upstream Antigravity docs if installation paths or UI menus change.
