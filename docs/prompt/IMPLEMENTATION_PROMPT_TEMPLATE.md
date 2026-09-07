---
artifact: implementation_prompt
framework_version: "1.0"
workflow: "WORKFLOW.md"
step_id: "{{STEP_ID}}"
step_name: "{{STEP_NAME}}"
cycle: "{{initial|fix-NN}}"
status: "{{DRAFT|READY|IN_PROGRESS|CONSUMED}}"
created_on: "{{YYYY-MM-DD}}"
implementation_summary: "docs/summary/{{SUMMARY_FILE}}"
audit_prompt: "docs/audit/{{AUDIT_PROMPT_FILE}}"
---

# Implementation prompt — Step {{STEP_ID}}: {{STEP_NAME}}

## Mission and decision context

State the concrete objective, why it is the next authorized step, which predecessor evidence it depends on, and what this task must not be mistaken as proving.

## Required reading

Read completely before changing anything:

1. `AGENTS.md`
2. `WORKFLOW.md`
3. `IMPLEMENTATION_PLAN.md`
4. `IMPLEMENTATION_STATUS.md`
5. this implementation prompt
6. its paired audit prompt

Add every applicable product, source, policy, schema, test, prior summary, and audit file.

## Preconditions

- Identify the required predecessor audit and verdict, or state that this is the first cycle.
- State the expected starting workflow state.
- Require worktree inspection and preservation of unrelated changes.
- State required local tools, user actions, permissions, or external state.
- Confirm the implementation and audit artifact paths and hashes where available.

## Authorized scope

Describe the exact implementation boundary, allowed files/modules, intended behavior, and permitted external actions.

## Requirements and deliverables

Use stable IDs shared exactly with the paired audit prompt.

| ID | Requirement | Evidence expected |
|---|---|---|
| R1 | {{REQUIREMENT}} | {{FILE/TEST/ARTIFACT}} |
| R2 | {{REQUIREMENT}} | {{FILE/TEST/ARTIFACT}} |

## Non-goals

List adjacent features, refactors, infrastructure, sources, experiments, external actions, and claims that are not authorized.

## Constraints and invariants

List data semantics, source policy, licensing boundaries, architecture, privacy, compatibility, mutation, credential, request, cost, and scope contracts that must remain true.

## Network, external-action, and cost budget

| Item | Authorized limit |
|---|---|
| Default test network | None |
| Live requests | {{EXACT LIMIT AND GATE}} |
| Accounts/credentials | {{NONE OR EXACT AUTHORIZATION}} |
| External mutations | {{NONE OR EXACT AUTHORIZATION}} |
| Direct monetary cost | EUR {{AMOUNT}} |

State mandatory stop conditions and reporting fields.

## Acceptance criteria

Use auditable binary criteria referenced by the audit prompt. A research experiment may accept a negative source outcome if the method and classification are complete.

| ID | Criterion |
|---|---|
| AC1 | {{PASS/FAIL CRITERION}} |
| AC2 | {{PASS/FAIL CRITERION}} |

## Mandatory verification

List exact commands, manual checks, hashes, fixture-integrity checks, and worktree checks. Define which commands are offline and how optional live checks are manually gated.

## Required handoff

1. Create `docs/summary/{{SUMMARY_FILE}}` from `docs/summary/IMPLEMENTATION_SUMMARY_TEMPLATE.md`.
2. Record exact requirement evidence, commands, results, warnings, deviations, unresolved risks, request count, source scope, cost, external actions, and worktree state.
3. Update only current fields in `IMPLEMENTATION_STATUS.md`: set this step to `AUDIT_PENDING`, link this prompt, its summary, and paired audit prompt, and name the independent audit as the next action.
4. Stop. Do not mark the step complete, grant a green flag, perform the formal audit, write an audit report, or create successor/fix prompts.

## Final response

Lead with the implementation outcome, state explicitly that audit is pending, link the summary and material files, report verification and unresolved risks, state source-result classification where relevant, and report exact direct cost and external actions. Confirm that no commit was made unless explicitly authorized.

