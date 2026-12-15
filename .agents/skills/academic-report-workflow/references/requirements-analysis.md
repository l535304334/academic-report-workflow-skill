# Requirements Analysis and Project Control

## Requirement classes

- **Mandatory:** explicitly required by a formal brief, policy, template, or authorized supervisor/client.
- **User/owner preference:** explicit preference that shapes delivery but does not override mandatory rules.
- **Recommended:** good practice, not compulsory.
- **AI proposal:** suggestion requiring approval before becoming a project decision; never promote an AI proposal into a mandatory requirement silently.

Always obtain and inspect the formal task brief, institutional rules, and original template before drafting.
- **Open question:** missing or conflicting information that may affect scope or compliance.

## Requirement traceability matrix

Use `templates/REQUIREMENTS.md`. Each requirement should have:
- stable ID;
- source and exact location;
- faithful statement;
- priority;
- affected artifact/section;
- acceptance test;
- status;
- evidence or decision reference.

Do not create vague requirements such as “make it excellent.” Translate them into observable criteria.

## Conflict handling

When sources conflict:
1. Quote or summarize both requirements accurately.
2. Identify authority and date/version.
3. Explain the practical consequence.
4. Do not silently choose.
5. Ask the user or authorized owner if the conflict changes the deliverable.

A newer source does not automatically override an older source unless it is authoritative and applicable.

## Scope control

Maintain:
- In scope;
- Out of scope;
- Optional extension;
- Deferred to later stage.

Do not expand a project because a tool or model suggests additional features.

## Decision log

Use `templates/DECISIONS.md`. Record decision ID, date, context, options considered where relevant, selected decision, rationale, owner, affected files, and status.

Once approved, a decision is frozen until a documented change request is accepted.

## Open questions

Separate questions for the supervisor/client from tasks the author can resolve independently. Remove closed questions from the active list; retain them in a decision/history log if useful.
