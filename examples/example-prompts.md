# Example Prompts

## 1. PLAN — Initialize a new report project

`/academic-report-workflow`  
Use PLAN mode. Inspect the official brief, original template, and source materials before drafting. Build `PROJECT_CONTEXT.md`, `REQUIREMENTS.md`, open questions, and the stage plan. Do not draft report prose or modify source files yet.

## 2. RESEARCH — Research and verify literature

`/academic-report-workflow`  
Use RESEARCH mode. Search for primary sources on [topic], including disconfirming evidence. Verify metadata, abstracts, or full text (L1/L2/L3) in `LITERATURE_LEDGER.md` and build a claim-to-source evidence matrix before drawing conclusions. Do not draft the report.

## 3. DRAFT — Draft the report from approved inputs

`/academic-report-workflow`  
Use DRAFT mode. Write section [section] strictly using the official master template, approved `REQUIREMENTS.md`, verified `LITERATURE_LEDGER.md`, and confirmed `DECISIONS.md`. Distinguish completed work from planned future work.

## 4. REVIEW — Independent review only

`/academic-report-workflow`  
Use REVIEW mode. Inspect [files] against requirements and evidence. Give prioritized findings (`P0`–`P3`) and recommendations in `REVIEW_REPORT.md` format only. Strictly read-only: do not edit, create, or overwrite project files.

## 5. REVISE — Targeted revision on confirmed findings

`/academic-report-workflow`  
Use REVISE mode. Implement only the confirmed findings [IDs]. Keep all already-approved sections unchanged, do not expand scope to unapproved P2/P3 items, and record changed files plus targeted regression checks.

## 6. FORMAT — Document formatting and rendering check

`/academic-report-workflow`  
Use FORMAT mode. Repair styles, numbering, tables, figures, citation formatting, and page layout in [file] strictly matching the official master template. Do not alter technical design, research methods, claims, data, or conclusions.

## 7. AUDIT — Independent final acceptance audit

`/academic-report-workflow`  
Use AUDIT mode. Inspect the actual final deliverables directly against `FINAL_ACCEPTANCE.md` and mandatory requirements. Do not rely on self-reported PASS statuses. Mark any uninspected item as `NOT CHECKED` rather than `PASS`. Do not modify project files.

## 8. FREEZE — Formal freeze and archive

`/academic-report-workflow`  
Use FREEZE mode. Archive prior versions cleanly without deleting any historical versions, record the final filenames, `v1.0.0` version, date, and SHA-256 checksums in `PROJECT_CONTEXT.md` and `FINAL_ACCEPTANCE.md`, and stop optional polishing.
