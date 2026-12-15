# Contributing

1. Keep the core `SKILL.md` concise and focused on routing, invariants, and stop conditions.
2. Put detailed procedures in `references/`.
3. Keep reusable blank forms in `templates/`.
4. Keep short operational checks in `checklists/`.
5. Do not add project-specific personal facts to the generic Skill.
6. Do not hardcode a model vendor or model identifier as a universal requirement.
7. Any change to acceptance statuses or workflow gates should include rationale and an updated example/checklist.
8. Run `python scripts/validate_package.py` and `python scripts/run_tests.py` before submitting changes.
9. Avoid duplicate instructions across files; use links to canonical guidance.
