---
artifact: fix_implementation_prompt
framework_version: "1.0"
workflow: "WORKFLOW.md"
step_id: "{{STEP_ID}}"
step_name: "{{STEP_NAME}}"
cycle: "fix-{{NN}}"
status: "READY"
created_on: "{{YYYY-MM-DD}}"
original_implementation_prompt: "docs/prompt/{{ORIGINAL_IMPLEMENTATION_PROMPT}}"
failed_audit_report: "docs/audit/{{FAILED_AUDIT_REPORT}}"
implementation_summary: "docs/summary/{{FIX_SUMMARY_FILE}}"
audit_prompt: "docs/audit/{{FIX_AUDIT_PROMPT_FILE}}"
---

# Fix prompt — Step {{STEP_ID}}: {{STEP_NAME}}, cycle fix-{{NN}}

## Mission

Correct every blocking or major finding in the referenced audit without expanding the original task.

## Required reading

Read `AGENTS.md`, `WORKFLOW.md`, `IMPLEMENTATION_PLAN.md`, `IMPLEMENTATION_STATUS.md`, the original implementation prompt and summary, the failed audit report, this fix prompt, its paired fix audit prompt, and every affected source/test file completely.

## Preconditions

- Status is `FIX_REQUIRED` for the named failed cycle.
- The original artifacts remain unchanged.
- This fix prompt and its paired audit prompt exist and paths/IDs agree.
- The worktree has been inspected and unrelated changes identified.

## Blocking findings

| Finding ID | Required correction | Required regression evidence |
|---|---|---|
| {{FINDING_ID}} | {{CORRECTION}} | {{TEST/ARTIFACT}} |

## Preserved original requirements

List every original requirement and acceptance criterion that remains binding. A fix prompt may tighten evidence but may not quietly weaken the original contract.

## Authorized scope and non-goals

Define the narrow correction boundary. Reject opportunistic refactors, new features/sources, changed data claims, wider network access, new accounts, paid services, and unrelated cleanup.

## Network, external-action, and cost budget

State the exact limits. They default to the original prompt or stricter; a fix cannot widen them without explicit user authorization.

## Mandatory verification

List every failed check, new regression check, original acceptance check, and full original verification suite.

## Required handoff

Create the declared fix summary, update the current status to `AUDIT_PENDING`, and stop for the paired independent fix audit. Do not self-audit, mark complete, write the report, or create successor prompts.

