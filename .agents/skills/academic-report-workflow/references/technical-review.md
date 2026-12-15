# Technical and Methodological Review

## Research alignment

Check that:
- the problem statement leads to research questions;
- methods address those questions;
- data can support the analysis;
- evaluation measures the stated objectives;
- conclusions will be limited to the evidence.

## Technical feasibility

For systems and engineering reports, inspect:
- functional and non-functional requirements;
- architecture and component responsibilities;
- interface contracts and data flow;
- dependencies and version compatibility;
- deployment environment;
- compute, memory, storage, latency, and cost;
- security, privacy, reliability, and failure handling;
- maintainability and testability.

Distinguish design assumptions from measured facts.

## Algorithm and method review

For each algorithm/method, record:
- inputs and outputs;
- assumptions;
- parameters;
- computational cost where material;
- baseline/comparison method;
- edge cases;
- failure modes;
- reproducibility details.

Pseudocode and formulas must match the described implementation.

## Experimental design

Specify:
- hypothesis or research question;
- dataset/source and inclusion criteria;
- train/validation/test separation where applicable;
- baselines and ablations;
- metrics and operational definitions;
- sample size or query set;
- hardware/software versions;
- random seeds and parameter settings;
- statistical or qualitative analysis;
- human evaluation protocol where relevant.

Do not invent expected values or results. Targets must be labelled as targets, not outcomes.

## Risk analysis

For each risk, record likelihood, impact, detection method, mitigation, fallback, and owner. Include resource and schedule risks, not only technical risks.

## Avoid overengineering

Select the simplest design that satisfies the requirements and permits credible evaluation. Do not add components merely to make a report look technically sophisticated.
