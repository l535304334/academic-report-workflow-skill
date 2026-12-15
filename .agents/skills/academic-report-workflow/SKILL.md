---
name: academic-report-workflow
description: Use when planning, researching, drafting, reviewing, revising, formatting, auditing, or freezing formal academic and technical reports such as theses, proposals, literature reviews, research plans, feasibility studies, and technical reports. Do not invoke for ordinary emails, casual messages, creative writing, or routine coding unless the user explicitly requests this workflow.
---

# Academic Report Workflow

Use this skill to manage formal research and technical-document work with traceable requirements, evidence-based claims, controlled revisions, and verifiable delivery.

## 1. First identify the requested mode and boundaries

Infer the smallest mode that satisfies the user's request. If the user names a mode, follow it strictly.

- `PLAN`: initialize a project, inspect formal brief/rules/template and source materials, define scope, milestones, and acceptance criteria. Does not edit original source briefs or draft report prose.
- `RESEARCH`: retrieve and verify literature, build evidence matrices, compare methods, and design research or experiments before drafting conclusions.
- `DRAFT`: create or extend a report using approved requirements, verified evidence, decisions, and the official master template.
- `REVIEW`: inspect specified materials and provide prioritized findings only. **Hard rule: strictly read-only; never edit, create, or overwrite project files.**
- `REVISE`: implement only explicitly confirmed findings while preserving all content that already passed review. **Hard rule: never rewrite approved sections without explicit reason and never expand scope beyond confirmed items.**
- `FORMAT`: repair document structure, styles, citation/bibliography formatting, tables, figures, pagination, and rendering. **Hard rule: never alter technical design, research methods, claims, data, or conclusions.**
- `AUDIT`: independently verify actual deliverables against acceptance criteria. **Hard rule: read-only unless separately authorized; never treat author/executor self-check as independent audit; never mark an unchecked item `PASS` (must mark `NOT CHECKED`).**
- `FREEZE`: archive prior versions cleanly, record the final manifest, version, date, and checksums, and stop optional polishing. **Hard rule: never delete historical versions without explicit user authorization.**

Do not run the entire workflow automatically. Only address issues required by the active mode. A request for review is not permission to revise; a request for formatting is not permission to rewrite technical or research content.

## 2. Establish the source of truth

Before substantive work, identify and distinguish:

1. Formal requirements: task briefs, institutional rules, client specifications, official templates.
2. Explicit user or supervisor decisions.
3. Verified source material: papers, books, datasets, official technical documentation.
4. AI recommendations and assumptions.
5. Open questions.

Never silently promote an AI recommendation into a formal requirement. Always inspect formal task briefs, institutional rules, and the original template before drafting. If authoritative sources conflict, record the conflict and ask for a decision when it materially affects the work.

For an existing project, inspect its current context, decisions, requirements, progress, and file index before asking the user to repeat known information.

## 3. Use the smallest sufficient workflow

For a new formal report, normally follow:

`Intake → Requirements → Research design → Evidence verification → Technical/methodological design → Outline → Draft → Content review → Format review → Consistency check → Independent audit → Freeze`

Skip stages already completed with reliable evidence. Reuse verified work. Do not repeat broad searches or full-project scans when an incremental check is sufficient.

## 4. Maintain traceability

For every mandatory requirement, record:

- requirement ID;
- exact requirement or faithful summary;
- authoritative source;
- affected section or artifact;
- verification method;
- status and evidence.

For important factual or research claims, record the supporting source and what that source actually establishes. Keep evidence separate from inference and recommendation.

## 5. Protect academic and technical integrity

- Never invent papers, authors, DOI, publication data, quotations, URLs, experiments, measurements, tests, features, or results.
- Never form a conclusion first and cherry-pick literature afterward to justify it; search for disconfirming evidence as well.
- Never present planned work or future features as implemented or completed work.
- Do not overstate what an abstract, snippet, or secondary source supports.
- Distinguish metadata verification, abstract-level verification, and full-text verification.
- Preserve uncertainty where evidence is incomplete.
- Do not claim that a file, link, formula, citation, or feature was tested unless it was actually tested.
- Do not fabricate success states to make an acceptance report appear complete.

## 6. Control scope and revisions

Classify findings:

- `P0`: blocks submission or creates a serious integrity/compliance risk.
- `P1`: material correctness, methodological, or consistency issue.
- `P2`: worthwhile improvement but not a delivery blocker.
- `P3`: optional polish or future-stage work.

Resolve P0 first. Resolve P1 before delivery unless the owner explicitly accepts a documented deferral. Do not let P2/P3 or unconfirmed new findings expand the current revision round endlessly without explicit approval.

Before revising:
1. Consolidate duplicate findings.
2. Confirm the target files and approved changes.
3. Record protected content and decisions.
4. Choose one coherent implementation.
5. Make the smallest change that fixes the issue.
6. Run targeted regression checks.

Do not rewrite already-approved sections merely to make them sound different. Stop revising immediately once the active stop criteria are satisfied.

## 7. Use templates and preserve document masters

When an official Word or other document template exists, inspect it before drafting or formatting. Treat the supplied template as the master. Preserve its required structure, styles, page settings, fields, and sections.

Never draft or format freely first and then force-fit the text into an official template afterward. Do not invent a cover page, contents page, headers, footers, numbering, or title hierarchy unless permitted by the official template or explicitly requested.

Use Markdown as a useful working source when appropriate, but do not assume Markdown rendering is equivalent to the final DOCX/PDF layout.

## 8. Work efficiently with agents and tools

- Keep one coordinating agent responsible for decisions and writes to canonical deliverables.
- Delegate bounded, non-overlapping read-only checks where useful.
- Do not have multiple agents edit the same canonical file concurrently.
- Reuse literature ledgers, source extracts, and prior verification results.
- Prefer targeted file reads and incremental diffs over repeatedly scanning everything.
- Do not launch subagents merely for speed; delegation must reduce total work or improve independent verification.
- Follow user-specified model, tool, privacy, and quota restrictions. Never switch to a prohibited model or service.

## 9. Independent audit rules

An audit must inspect the actual deliverable, not merely its change log or the author's self-reported status. Do not treat self-verification by the drafting/revising agent as an independent audit; if a separate auditor is unavailable, state the independence limitation explicitly.

Use these statuses:

- `PASS`: directly checked and meets the criterion.
- `FAIL`: directly checked and does not meet the criterion.
- `PARTIAL`: some but not all requirements checked or met.
- `NOT CHECKED`: no adequate evidence was inspected.
- `NOT APPLICABLE`: criterion does not apply, with reason.

For each material finding, report the artifact, location, evidence, severity, and required action. Never mark a `NOT CHECKED` item as `PASS`.

## 10. Stop and freeze

Stop revising when:
- all P0 issues are closed;
- all P1 issues are closed or explicitly accepted as deferred;
- mandatory requirements are satisfied;
- factual and citation integrity is established to the required level;
- document formatting passes the applicable template checks;
- cross-file contradictions are resolved;
- deliverables are complete and independently audited.

After freeze, preserve all archived historical versions (never delete them without explicit authorization) and reopen only for supervisor/client feedback, material factual errors, citation errors, mandatory-compliance failures, or changes that affect the conclusions. Route optional improvements to a later stage.

## 11. Load detailed guidance progressively

Read only the references, templates, and checklists needed for the active mode:

| Mode(s) | Reference guide(s) | Template(s) & Checklist(s) |
|---|---|---|
| `PLAN` | [references/requirements-analysis.md](references/requirements-analysis.md), [references/workflow.md](references/workflow.md), [references/token-management.md](references/token-management.md) | [templates/PROJECT_CONTEXT.md](templates/PROJECT_CONTEXT.md), [templates/REQUIREMENTS.md](templates/REQUIREMENTS.md), [templates/DECISIONS.md](templates/DECISIONS.md), [checklists/prewriting-checklist.md](checklists/prewriting-checklist.md) |
| `RESEARCH` | [references/literature-verification.md](references/literature-verification.md), [references/technical-review.md](references/technical-review.md) | [templates/LITERATURE_LEDGER.md](templates/LITERATURE_LEDGER.md), [templates/DECISIONS.md](templates/DECISIONS.md), [checklists/prewriting-checklist.md](checklists/prewriting-checklist.md) |
| `DRAFT` | [references/academic-writing.md](references/academic-writing.md), [references/document-formatting.md](references/document-formatting.md) | [checklists/drafting-checklist.md](checklists/drafting-checklist.md) |
| `REVIEW` | [references/technical-review.md](references/technical-review.md), [references/academic-writing.md](references/academic-writing.md), [references/independent-audit.md](references/independent-audit.md) | [templates/REVIEW_REPORT.md](templates/REVIEW_REPORT.md) |
| `REVISE` | [references/workflow.md](references/workflow.md), [references/academic-writing.md](references/academic-writing.md), [references/token-management.md](references/token-management.md) | [templates/DECISIONS.md](templates/DECISIONS.md), [checklists/drafting-checklist.md](checklists/drafting-checklist.md) |
| `FORMAT` | [references/document-formatting.md](references/document-formatting.md) | [checklists/final-delivery-checklist.md](checklists/final-delivery-checklist.md) |
| `AUDIT` | [references/independent-audit.md](references/independent-audit.md), [references/document-formatting.md](references/document-formatting.md) | [templates/REVIEW_REPORT.md](templates/REVIEW_REPORT.md), [templates/FINAL_ACCEPTANCE.md](templates/FINAL_ACCEPTANCE.md), [checklists/final-delivery-checklist.md](checklists/final-delivery-checklist.md) |
| `FREEZE` | [references/workflow.md](references/workflow.md), [references/independent-audit.md](references/independent-audit.md) | [templates/PROJECT_CONTEXT.md](templates/PROJECT_CONTEXT.md), [templates/FINAL_ACCEPTANCE.md](templates/FINAL_ACCEPTANCE.md), [checklists/final-delivery-checklist.md](checklists/final-delivery-checklist.md) |

## 12. Response discipline

Be explicit about what was inspected, changed, not changed, verified, and left unresolved. Do not use generic progress narration. If the user requests review only, provide findings and recommendations without creating or modifying files.
