# Independent Audit and Acceptance

## Independence

The auditor should not rely solely on the author's completion report, change log, screenshots, or self-assigned status. Inspect the actual final artifacts.

Where possible, separate editing from auditing. Do not treat self-verification by the drafting or revising agent as an independent audit. If the same agent must do both, use a fresh audit pass and explicitly disclose the independence limitation.

## Acceptance statuses

- `PASS`: directly checked; criterion is met.
- `FAIL`: directly checked; criterion is not met.
- `PARTIAL`: some subcriteria pass, others fail or remain unresolved.
- `NOT CHECKED`: no adequate evidence was inspected.
- `NOT APPLICABLE`: criterion does not apply; give a reason.

Never convert `NOT CHECKED` into `PASS` because the project author says it is complete. Record findings in [../templates/REVIEW_REPORT.md](../templates/REVIEW_REPORT.md) and final acceptance statuses in [../templates/FINAL_ACCEPTANCE.md](../templates/FINAL_ACCEPTANCE.md).

## Audit matrix

For each criterion, record:
- criterion ID and wording;
- artifact and version;
- method/tool used;
- exact location or evidence;
- status;
- finding and severity;
- required action;
- auditor/date where appropriate.

## Typical audit dimensions

1. Requirements and scope compliance.
2. Academic/content correctness.
3. Source and citation integrity.
4. Methodological/technical feasibility.
5. Document structure and visual formatting.
6. Cross-file consistency and delivery completeness.

Adapt the dimensions to the actual project. Do not force irrelevant dimensions.

## Sampling versus exhaustive checks

Use exhaustive checks for mandatory structure, citation mapping, page-by-page rendering, and other explicitly exhaustive requirements. Use risk-based sampling only where appropriate and disclose the sample.

## Final decision

A project is ready only when mandatory criteria pass and all remaining failures or deferrals are visible and accepted by the owner. Do not inflate a percentage score without a defined scoring rubric.
