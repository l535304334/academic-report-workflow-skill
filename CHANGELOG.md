# Changelog

## 1.0.0 — 2026-12-15
- Aligned `SKILL.md` frontmatter, token/line budget, and progressive-disclosure links with the Google Antigravity Agent Skills specification.
- Solidified all eight workflow modes (`PLAN`, `RESEARCH`, `DRAFT`, `REVIEW`, `REVISE`, `FORMAT`, `AUDIT`, `FREEZE`) with explicit read-only, non-regression, layout-only, `NOT CHECKED`, and archive-preservation boundaries.
- Added safeguards against skipping original templates, conclusion-first literature selection, treating AI proposals as mandatory requirements, reporting planned work as implemented, and endless revision expansion.
- Completed `examples/example-prompts.md` to cover all eight workflow modes.
- Upgraded `scripts/validate_package.py` to enforce 10 package integrity, consistency, privacy, and hygiene checks.
- Added `tests/test_skill_package.py` and unified test runner `scripts/run_tests.py` with fault-injection and PowerShell syntax checks.
- Added `scripts/update-global-skill.ps1` for safe local/GitHub installation, SHA-checked idempotent updates, and backup-protected replacement in `%USERPROFILE%\.gemini\config\skills\academic-report-workflow\`.
- Updated `README.md`, added English `README.en.md` with bilingual switcher, and updated `CONTRIBUTING.md`, `LICENSE-DECISION.md`, and `.gitignore` for the `v1.0.0` release (`academic-report-workflow-skill`).
