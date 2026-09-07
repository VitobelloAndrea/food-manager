---
artifact: audit_report
framework_version: "1.0"
workflow: "WORKFLOW.md"
step_id: "{{STEP_ID}}"
step_name: "{{STEP_NAME}}"
cycle: "{{initial|fix-NN}}"
audit_prompt: "docs/audit/{{AUDIT_PROMPT_FILE}}"
implementation_prompt: "docs/prompt/{{IMPLEMENTATION_PROMPT_FILE}}"
implementation_summary: "docs/summary/{{SUMMARY_FILE}}"
audited_on: "{{YYYY-MM-DD}}"
verdict: "{{PASS|FAIL|BLOCKED}}"
source_result: "{{NOT_APPLICABLE|CONNECTOR_CANDIDATE|PARTIAL_PUBLIC_ONLY|BLOCKED_BY_CONTEXT|NOT_FEASIBLE}}"
auditor_code_reference: "{{COMMIT SHA OR 'unversioned/uncommitted worktree'}}"
direct_cost_eur: "{{AMOUNT}}"
---

# Audit report — Step {{STEP_ID}}: {{STEP_NAME}}

## Verdict

State `PASS`, `FAIL`, or `BLOCKED` and the shortest evidence-based reason. `PASS` is the workflow green flag. State any source/experiment classification separately; do not convert one into the other.

## Scope and inputs audited

List exact prompt/summary versions and hashes, source/test files, worktree boundaries, fixtures/evidence, policies, and external sources reviewed.

## Requirement and acceptance results

| ID | Result | Independent evidence | Notes |
|---|---|---|---|
| R1 | {{RESULT}} | {{COMMAND/FILE/OBSERVATION}} | {{DETAIL}} |
| AC1 | {{RESULT}} | {{COMMAND/FILE/OBSERVATION}} | {{DETAIL}} |

## Findings

| Finding ID | Severity | Description | Required action |
|---|---|---|---|
| A-001 | {{SEVERITY}} | {{EVIDENCE}} | {{ACTION OR NONE}} |

State `No findings` only if the independent review found none.

## Verification performed

Record exact commands, outputs, warnings, skips, hashes, boundary/hostile tests, live-request budget/use, and any result that could not be reproduced. Distinguish implementation evidence from audit reruns.

## Source/result and scope reconciliation

For source work, independently state:

- source-result classification;
- public/generic/area/service context actually demonstrated;
- fields actually observed and their limitations;
- challenges/denials/stop conditions;
- whether claims about price, promotion, availability, identifiers, or official support are justified.

Use `Not applicable` for non-source steps.

## Summary reconciliation

Identify inaccurate, incomplete, or unsupported implementation-summary claims. State `No discrepancies` only after checking each material claim.

## Security, cost, and external actions

Record credential/customer-data scans, accounts or terms accepted, exact live request count, hosts, external mutations/messages, direct cost, and Git/commit/deployment state. Never reproduce secret values.

## Residual risks

List risks accepted by a `PASS`, or blockers/defects causing `FAIL`/`BLOCKED`. Do not describe an untested assumption as resolved.

## Decision and workflow transition

- Audit verdict: `{{PASS|FAIL|BLOCKED}}`
- Green flag: `{{GRANTED|NOT_GRANTED}}`
- Source result: `{{VALUE}}`
- New status: `{{COMPLETE|FIX_REQUIRED|BLOCKED}}`
- Successor gate: `{{PASSED|NOT_PASSED|NOT_APPLICABLE}}`
- Next authorized action: {{ACTION}}
- Follow-up artifacts created: {{SUCCESSOR PAIR|FIX PAIR|NONE}}

## Addenda

Append dated corrections; do not silently rewrite the original verdict or evidence.
