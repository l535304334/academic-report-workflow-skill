# Token, Tool, and Multi-Agent Efficiency

## Minimize repeated work

- Search once with a defined strategy; record queries, sources, and results.
- Reuse verified literature metadata and claim mappings.
- Convert long source documents into searchable working extracts while preserving originals.
- Read only relevant sections and ranges.
- Use file hashes or diffs to identify changed artifacts.
- Re-run only checks affected by a change, plus required final regression checks.
- Keep canonical project facts in one place and link to them elsewhere.

## Delegation

Delegate only when the task is bounded and parallelizable, for example:
- one agent verifies a defined subset of references;
- another checks a specified technical claim;
- another performs read-only formatting inspection.

The coordinating agent owns:
- task boundaries;
- accepted decisions;
- canonical files;
- integration;
- final status.

Do not allow concurrent edits to the same canonical document. Require structured findings with source locations rather than free-form essays.

## Model and quota policy

- Follow explicit user restrictions on model family, provider, thinking level, and tool use.
- Do not switch to a prohibited model to finish a task.
- Match reasoning effort to risk and complexity.
- Avoid using high-cost reasoning for routine file renaming or mechanical checks.
- Do not assume model availability or quota; ask or report limitations where relevant.

## Tool discipline

Before invoking a tool, state internally what uncertainty it resolves. Avoid tool calls that merely repeat already established information.

Prefer deterministic scripts for repeatable checks (file inventory, hashes, metadata consistency) and model reasoning for interpretation, trade-offs, and evidence assessment.

## Output discipline

Report concise results:
- completed;
- not completed;
- evidence checked;
- unresolved;
- next action.

Do not produce multiple overlapping progress reports.
