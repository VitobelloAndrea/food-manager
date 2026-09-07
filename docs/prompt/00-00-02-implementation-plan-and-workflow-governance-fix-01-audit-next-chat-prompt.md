---
artifact: chat_start_prompt
framework_version: "1.0"
workflow: "WORKFLOW.md"
step_id: "GOV-01"
step_name: "Implementation plan and workflow validation"
cycle: "fix-01"
status: "READY"
created_on: "2026-09-07"
implementation_prompt: "docs/prompt/00-00-02-implementation-plan-and-workflow-governance-fix-01.md"
implementation_summary: "docs/summary/00-00-02-implementation-plan-and-workflow-governance-fix-01.md"
audit_prompt: "docs/audit/00-00-02-implementation-plan-and-workflow-governance-fix-01-audit.md"
expected_audit_report: "docs/audit/00-00-02-implementation-plan-and-workflow-governance-fix-01-audit-report.md"
---

# Starting prompt — GOV-01 governance fix audit, cycle `00-00-02`

Work as the fresh independent auditor for the Food Manager repository at:

`C:\Users\andrea.vitobello\food-manager`

Execute only the independent audit of GOV-01 governance correction cycle `00-00-02` (`fix-01`). Do not implement Step 0.1 or perform another task.

## Start here

Before substantive audit work, read these files completely:

1. `AGENTS.md`
2. `WORKFLOW.md`
3. `IMPLEMENTATION_PLAN.md`
4. `IMPLEMENTATION_STATUS.md`
5. `docs/prompt/00-00-02-implementation-plan-and-workflow-governance-fix-01.md`
6. `docs/audit/00-00-02-implementation-plan-and-workflow-governance-fix-01-audit.md`
7. `docs/summary/00-00-02-implementation-plan-and-workflow-governance-fix-01.md`

Then read every additional Food Manager and external-reference file required by the audit prompt. Treat the implementation summary and all previous audit conclusions as claims, not proof.

Confirm that `IMPLEMENTATION_STATUS.md` says cycle `00-00-02` is `AUDIT_PENDING`, Step 0.1 is `GATED`, and this audit is the next authorized action. Confirm the expected fix audit report does not already exist. Move the correction cycle to `AUDIT_IN_PROGRESS` before substantive audit work.

## Frozen hashes

Recompute and require these exact SHA-256 values before judging the implementation:

| Artifact | Required SHA-256 |
|---|---|
| Fix implementation prompt | `8FA3D34B3768DF5EFD5C823EF849FA494340478B580E60513289106E98FD9F24` |
| Fix audit prompt | `D75F64A5D8089FB398987045FB1B2E8BCE6ED5E86DAD78CDDA721E249F6B3F8E` |
| Step 0.1 implementation prompt | `4EF84F9DF1CC2DE5467AB7E63ED41CD25183BA42406AFF4805ED429F0C549EC7` |
| Step 0.1 audit prompt | `720DD63FE29C2C24D13BC339A724A19B51E2C283B88B13FB71071E3D2B8A0D0D` |

An unexplained mismatch is blocking. Do not edit a frozen prompt to make a hash match.

## Audit focus

Independently verify all checks in the frozen audit prompt, especially:

- GOV-CORR-001: the 2026-09-06 operator decision explicitly defers production-rights approval until public release or commercialization, without implying permission or weakening source/access/privacy controls;
- GOV-CORR-002: bare `python` executes on the current Windows host as Python 3.12 or newer, and the Step 0.1 pair remains byte-frozen;
- every original G1–G14 and GA1–GA10 regression check;
- R1–R5 and AC1–AC6 from the fix pair;
- private Phase 1/private MVP progression versus the separately blocked public/commercial path;
- current state, file boundaries, artifact paths, Markdown structure, links, placeholders, costs, and external actions.

Run the audit prompt's exact local commands and hostile workflow simulations. Do not accept filenames, prose assertions, or implementation-provided hashes as sufficient evidence.

## Hard boundaries

- Make zero network requests. Do not contact Esselunga or any other external service.
- Do not repair implementation or governance defects during the audit.
- Do not implement or live-run Step 0.1.
- Do not edit the frozen pair, implementation summary, plan, workflow, templates, product/research sources, or prior audit reports.
- Do not create accounts, accept terms, incur cost, initialize Git, commit, deploy, publish, or contact third parties.
- Do not reproduce credentials, cookies, tokens, personal addresses, or customer data.
- The audit may write the declared audit report and required current-state transitions. Follow-up artifacts are permitted only when the frozen audit prompt's verdict routing explicitly requires them.

## Verdict and output

Return exactly `PASS`, `FAIL`, or `BLOCKED` under the frozen audit prompt's rule. Do not soften a failed criterion into a recommendation and do not treat the implementation summary's “ready for audit” state as a green flag.

Write the report to:

`docs/audit/00-00-02-implementation-plan-and-workflow-governance-fix-01-audit-report.md`

Route the result exactly as the audit prompt requires:

- `PASS`: mark the governance correction `COMPLETE`, grant its green flag, and release the existing byte-frozen Step 0.1 pair to `READY`; do not implement Step 0.1 or create Step 0.2 artifacts.
- `FAIL`: mark governance `FIX_REQUIRED`, keep Step 0.1 `GATED`, and create the next numbered governance fix pair covering every blocking/major finding and all regressions; do not repair the defect during audit.
- `BLOCKED`: record the exact blocker, grant no green flag, and keep Step 0.1 `GATED`.

In the final response, lead with the verdict, link the audit report, state whether Step 0.1 is released or still held, summarize findings by severity, and confirm the exact interpreter result and hashes. Also confirm zero network requests, EUR 0 cost, no implementation, no external action, and no Git initialization/commit/deployment.
