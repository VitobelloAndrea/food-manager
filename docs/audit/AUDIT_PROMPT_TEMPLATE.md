---
artifact: audit_prompt
framework_version: "1.0"
workflow: "WORKFLOW.md"
step_id: "{{STEP_ID}}"
step_name: "{{STEP_NAME}}"
cycle: "{{initial|fix-NN}}"
status: "READY"
created_on: "{{YYYY-MM-DD}}"
implementation_prompt: "docs/prompt/{{IMPLEMENTATION_PROMPT_FILE}}"
implementation_summary: "docs/summary/{{SUMMARY_FILE}}"
audit_report: "docs/audit/{{AUDIT_REPORT_FILE}}"
---

# Audit prompt — Step {{STEP_ID}}: {{STEP_NAME}}

## Audit objective and independence

Act as a skeptical reviewer in a fresh chat or independent agent where practical. Determine whether the actual implementation satisfies the frozen prompt. Treat the implementation summary as claims. Do not implement fixes during the audit. Keep workflow verdict separate from any source/experiment result.

## Required reading

Read completely: `AGENTS.md`, `WORKFLOW.md`, `IMPLEMENTATION_PLAN.md`, `IMPLEMENTATION_STATUS.md`, the implementation prompt, implementation summary, applicable product/source documents and policies, prior audit reports, and every changed/generated file material to the requirements.

## Preconditions

- Confirm the implementation and audit prompts existed before implementation and their IDs/paths/hashes agree.
- Confirm status is `AUDIT_PENDING` and the declared summary exists.
- Move status to `AUDIT_IN_PROGRESS` before substantive audit work.
- Inspect the worktree and separate task changes from unrelated/workflow changes.
- Confirm no audit report already grants a verdict for this cycle.

## Requirement and acceptance matrix

Copy every `R*` and `AC*` ID from the implementation prompt. Define independent evidence or a hostile check rather than restating the summary.

| ID | Independent audit evidence/check | Pass condition |
|---|---|---|
| R1 | {{INDEPENDENT CHECK}} | {{BINARY CONDITION}} |
| AC1 | {{INDEPENDENT CHECK}} | {{BINARY CONDITION}} |

## Mandatory audit work

1. Inspect implementation, tests, fixtures/evidence, dependencies, and status changes directly.
2. Reproduce mandatory offline commands and hashes from clean inputs where feasible.
3. Exercise failure, boundary, determinism, safety, source-policy, cost, privacy, and regression paths appropriate to the step.
4. Check for weakened tests, silent skips, unsupported claims, scope creep, credentials, customer data, external side effects, and conflicts with repository policy.
5. Independently reconcile request counts, source/result classification, data scope, price semantics, warnings, and cost.
6. Use only the audit prompt's separately bounded live allowance; do not widen access to make a source pass.

List step-specific commands, fixtures, manual checks, and primary external sources.

## Finding severity

- `BLOCKING`: violates a requirement/criterion, source/access policy, credential/privacy boundary, cost limit, or makes downstream work unsafe.
- `MAJOR`: material correctness or evidence defect requiring correction before downstream work.
- `MINOR`: bounded issue that does not invalidate the step.
- `NOTE`: observation or accepted residual risk.

## Verdict rule

- `PASS` only if every acceptance criterion passes and no blocking/major finding remains.
- `FAIL` if any criterion fails or a blocking/major undisclosed defect exists.
- `BLOCKED` if missing evidence or external state prevents a defensible verdict.

A negative source result does not force an audit `FAIL` when the experiment was correctly designed, executed, and classified. It may instead prevent successor creation.

## Required outputs and routing

Write `docs/audit/{{AUDIT_REPORT_FILE}}` from the audit-report template.

If `PASS`, mark the step `COMPLETE` and record the green flag/report. Create a successor prompt/audit pair only if its gate in `IMPLEMENTATION_PLAN.md` passes; otherwise record `GATED`/`BLOCKED` and the operator decision required. Do not implement the successor.

If `FAIL`, set `FIX_REQUIRED`, create the next numbered fix implementation/audit pair covering every finding and all original regression criteria, and do not repair defects during the audit.

If `BLOCKED`, record the exact blocker and create neither a green flag nor successor/fix artifacts unless the workflow explicitly requires a new evidence cycle.

