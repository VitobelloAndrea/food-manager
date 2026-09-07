---
artifact: implementation_summary
framework_version: "1.0"
workflow: "WORKFLOW.md"
step_id: "{{STEP_ID}}"
step_name: "{{STEP_NAME}}"
cycle: "{{initial|fix-NN}}"
implementation_prompt: "docs/prompt/{{IMPLEMENTATION_PROMPT_FILE}}"
audit_prompt: "docs/audit/{{AUDIT_PROMPT_FILE}}"
status: "READY_FOR_AUDIT"
completed_on: "{{YYYY-MM-DD}}"
code_reference: "{{COMMIT SHA OR 'unversioned/uncommitted worktree'}}"
source_result: "{{NOT_APPLICABLE|CONNECTOR_CANDIDATE|PARTIAL_PUBLIC_ONLY|BLOCKED_BY_CONTEXT|NOT_FEASIBLE}}"
direct_cost_eur: "{{AMOUNT}}"
---

# Implementation summary — Step {{STEP_ID}}: {{STEP_NAME}}

## Outcome

State what was implemented and whether implementation checks passed. Use “implemented” or “ready for audit,” never “audit passed,” `COMPLETE`, or “greenlit.” For an experiment, state its source-result classification separately from workflow status.

## Scope delivered

Summarize authorized changes and explicitly list any requested item not delivered.

## Requirement evidence

| Requirement | Implementation status | Evidence |
|---|---|---|
| R1 | {{IMPLEMENTATION_STATUS}} | {{FILES/TESTS/ARTIFACTS}} |

## Files changed

Group source, tests, fixtures/evidence, documentation, dependencies, and workflow changes. List pre-existing unrelated worktree changes separately.

## Design and contract decisions

Record interfaces, invariants, defaults, source scope, price/availability semantics, compatibility decisions, parser/evidence versions, and rejected alternatives that affect audit or future work.

## Verification evidence

| Command/check | Mode | Result | Exact output/evidence summary |
|---|---|---|---|
| `{{COMMAND}}` | {{MODE}} | {{RESULT}} | {{COUNTS/WARNINGS/HASH}} |

Include timestamps and hashes for generated/external artifacts when relevant. Do not omit warnings because a command exited successfully.

## Live requests and source evidence

| Field | Value |
|---|---|
| Live run performed | {{YES_OR_NO}} |
| Manual gate used | {{VALUE}} |
| UTC start/end | {{TIMESTAMPS OR N/A}} |
| Total HTTP requests | {{COUNT}} |
| Hosts and endpoint classes | {{LIST WITHOUT SECRETS}} |
| Location/service context | {{LOCATION_CONTEXT}} |
| Status/content types | {{SUMMARY}} |
| Cache/replay behavior | {{SUMMARY}} |
| Stop condition encountered | {{NONE OR EXACT CONDITION}} |
| Raw retention | {{RETENTION_MODE}} |

## Deviations and failed attempts

List scope deviations, requirement changes, failed checks, retries, challenges, unexpected source behavior, and their resolution. Write `None` only after checking.

## Unresolved risks and limitations

Separate engineering defects, accepted scope limitations, source/access risk, legal/commercial uncertainty, privacy/security risk, and future cost/quota risk. State what the audit must independently verify.

## Security, cost, and external actions

| Item | Result |
|---|---|
| Credential/secret scan | {{RESULT}} |
| Accounts created or terms accepted | {{NONE OR DETAILS}} |
| Paid/free-trial services | {{NONE OR DETAILS}} |
| Direct monetary cost | EUR {{AMOUNT}} |
| External writes/mutations/messages | {{NONE OR DETAILS}} |
| Git initialization/commit/push/deploy | {{NONE OR DETAILS}} |

Never include credential, cookie, token, or personal-address values.

## Audit handoff

- Audit prompt: `docs/audit/{{AUDIT_PROMPT_FILE}}`
- Current workflow state: `AUDIT_PENDING`
- Claims requiring particular scrutiny: {{LIST}}
- Expected next action: independent audit; no successor implementation is authorized.

## Addenda

Append dated corrections here; never erase original evidence silently.
