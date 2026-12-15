# Standard Workflow and Stage Gates

## Stage 0 — Intake and source inventory

**Inputs:** user request, existing project, attachments, formal source documents.

**Actions**
- Identify the requested mode and deliverable.
- Inventory relevant files without modifying originals.
- Identify official requirements, templates, decisions, evidence, and unknowns.
- Record file versions and provenance where useful.

**Outputs:** source inventory, [../templates/PROJECT_CONTEXT.md](../templates/PROJECT_CONTEXT.md), initial open questions. Use [../checklists/prewriting-checklist.md](../checklists/prewriting-checklist.md) before proceeding to drafting.

**Gate:** the authoritative requirements and required source materials are available or gaps are explicitly recorded.

## Stage 1 — Requirements and acceptance criteria

- Extract mandatory, preferred, optional, and prohibited requirements.
- Distinguish formal requirements from user preferences and AI recommendations.
- Create a requirement traceability matrix.
- Define scope, exclusions, deliverables, deadlines, and acceptance tests.
- Classify unresolved questions by impact.

**Gate:** every mandatory requirement has an owner, target artifact, and verification method.

## Stage 2 — Research and evidence

- Define research questions and search strategy.
- Search primary and authoritative sources first.
- Verify metadata and claim support.
- Build a literature/evidence matrix.
- Identify limitations, disagreement, and gaps.

**Gate:** material claims have adequate support or are explicitly marked uncertain.

## Stage 3 — Method and technical design

- Define methods, architecture, data, evaluation, constraints, and risks.
- Compare alternatives only where a decision is genuinely open.
- Record the selected option and rationale.
- Separate fixed decisions from parameters to be calibrated later.

**Gate:** the proposed method can answer the research questions within available resources.

## Stage 4 — Outline and drafting

- Map requirements and evidence to sections.
- Define the purpose of each section.
- Draft from approved evidence and decisions (see [../checklists/drafting-checklist.md](../checklists/drafting-checklist.md)).
- Use the official template as the document master.
- Maintain consistent terminology and citation mapping.

**Gate:** complete draft exists and each mandatory requirement is addressed.

## Stage 5 — Content and integrity review

Review scope, logic, factual accuracy, methods, limitations, citations, and claims. Check that proposed work is not represented as completed work.

**Gate:** P0 issues closed; P1 issues resolved or formally deferred.

## Stage 6 — Formatting and rendering

Inspect styles, page setup, headings, tables, figures, captions, references, fields, links, and page breaks. Render using the target office software when possible and inspect every page.

**Gate:** rendered deliverable complies with the applicable template and visual requirements.

## Stage 7 — Cross-artifact synchronization

Update project context, decisions, progress, open questions, file index, evidence ledger, and change log. Avoid duplicating canonical facts across documents without a synchronization rule.

**Gate:** no material contradiction between the report and project records.

## Stage 8 — Independent audit

A reviewer who did not make the changes checks the actual artifacts against the acceptance matrix. Use PASS/FAIL/PARTIAL/NOT CHECKED/NOT APPLICABLE.

**Gate:** mandatory acceptance criteria pass; unresolved items are visible and accepted by the owner.

## Stage 9 — Freeze and handoff (`FREEZE`)

- Mark the approved version (e.g., `v1.0.0`) and update [../templates/PROJECT_CONTEXT.md](../templates/PROJECT_CONTEXT.md).
- Verify [../checklists/final-delivery-checklist.md](../checklists/final-delivery-checklist.md) before freezing.
- Preserve and archive all historical versions cleanly; **never delete historical versions without explicit user authorization**.
- Record final filenames, version, date, and SHA-256 hashes where useful.
- Provide a concise handoff and list any deferred work.
- Stop optional polishing immediately once acceptance criteria are met.

## Change control

Any change after a stage gate must state:
- reason;
- affected requirements and artifacts;
- expected benefit;
- regression checks;
- whether the gate must be reopened.

Do not reopen a completed stage for cosmetic preference alone unless the owner requests it.
