---
artifact: audit_prompt
framework_version: "1.0"
workflow: "WORKFLOW.md"
step_id: "GOV-01"
step_name: "Implementation plan and workflow validation"
cycle: "fix-01"
status: "READY"
created_on: "2026-09-06"
implementation_prompt: "docs/prompt/00-00-02-implementation-plan-and-workflow-governance-fix-01.md"
implementation_summary: "docs/summary/00-00-02-implementation-plan-and-workflow-governance-fix-01.md"
audit_report: "docs/audit/00-00-02-implementation-plan-and-workflow-governance-fix-01-audit-report.md"
original_governance_audit_prompt: "docs/audit/00-00-01-implementation-plan-and-workflow-audit.md"
failed_audit_report: "docs/audit/00-00-01-implementation-plan-and-workflow-audit-report.md"
---

# Audit prompt — GOV-01 governance correction, cycle fix-01

## Audit objective and independence

Independently determine whether the fix implementation closes GOV-CORR-001 and GOV-CORR-002, preserves all original GOV-01 requirements and acceptance criteria, and leaves Step 0.1 safely gated until this audit reaches a verdict.

Treat the implementation summary as claims. Inspect current files and rerun every check. Do not repair defects, edit audited sources, implement Step 0.1, or soften a failed binary condition into a recommendation.

## Required reading

Read completely before judging:

1. `AGENTS.md`
2. `WORKFLOW.md`
3. `IMPLEMENTATION_PLAN.md`
4. `IMPLEMENTATION_STATUS.md`
5. `PLAN.md`
6. `OBJECTIVE.md`
7. `GROCERY_DATA_FEASIBILITY.md`
8. `docs/audit/00-00-01-implementation-plan-and-workflow-audit.md`
9. `docs/audit/00-00-01-implementation-plan-and-workflow-audit-report.md`
10. `docs/prompt/00-00-02-implementation-plan-and-workflow-governance-fix-01.md`
11. this audit prompt
12. `docs/summary/00-00-02-implementation-plan-and-workflow-governance-fix-01.md`
13. `docs/prompt/00-01-01-esselunga-online-data-spike.md`
14. `docs/audit/00-01-01-esselunga-online-data-spike-audit.md`
15. all five current framework templates and their folder contracts
16. all six files in the external `investing-directa` reference set required by the original GOV-01 prompt

## Preconditions

- `IMPLEMENTATION_STATUS.md` says cycle `00-00-02` is `AUDIT_PENDING`, links the pair and summary, keeps Step 0.1 `GATED`, and names this audit as the next action.
- The fix summary exists and no fix audit report already grants a verdict.
- Recompute both fix-prompt hashes and compare them with the implementation-start values.
- Recompute the original Step 0.1 pair hashes and require exact preservation.
- Move this cycle to `AUDIT_IN_PROGRESS` before substantive audit work.
- The repository remains unversioned unless the user explicitly authorized a later change; do not initialize it.

## Fix requirement and acceptance matrix

| ID | Independent audit evidence/check | Pass condition |
|---|---|---|
| R1 | Trace the user decision from authority/supersession text into Step 0.5 and the Phase 0 gate. | Dated decision is explicit in every necessary gate; no reliance on inference from “private” remains |
| R2 | Attempt both an internal/private Phase 1 transition and a public/commercial release transition. | Private technical work may proceed after technical gates; public release/publication/sharing/commercialization cannot proceed without source-specific rights evidence |
| R3 | Run exact `Get-Command python`, `python --version`, and >=3.12 assertion; recompute original pair hashes. | Bare `python` works at audit time, version is >=3.12, and both hashes match exactly |
| R4 | Re-run original scope, safety, retailer-order, artifact, and role-separation checks. | No original passing governance contract regressed |
| R5 | Inspect summary/status/paths and lifecycle. | Summary is complete; state was routed to `AUDIT_PENDING`; Step 0.1 stayed held; no implementer green flag/report/successor exists |
| AC1 | Compare `PLAN.md` Phase 0 gate, authority order, and new dated decision text. | The later decision is explicit and deterministically resolves the older gate |
| AC2 | Simulate private progression and public/commercial progression at Steps 0.5, 1.1, and 3.8. | Each scenario has one authorized outcome with the rights gate at the declared boundary |
| AC3 | Search all changed/current governance wording for permission or rights overclaims. | No wording equates private use, robots, or reachability with access/display/retention/reuse rights |
| AC4 | Execute the interpreter checks and recompute the two fixed Step 0.1 hashes. | Commands succeed and hashes equal the frozen values |
| AC5 | Recheck G1–G14 and GA1–GA10 independently. | Every original criterion passes after the correction; no blocking/major finding remains |
| AC6 | Enumerate changes and external actions. | Only authorized files changed; network/cost/accounts/external mutation/Git/implementation/green flag are all zero or absent |

## Corrected-finding checks

| Finding ID | Independent check | Closure condition |
|---|---|---|
| GOV-CORR-001 | Compare `PLAN.md:35-75`, `IMPLEMENTATION_PLAN.md` authority and Phase 0 gates, `OBJECTIVE.md` public-launch boundary, and current status. | The operator's deferral is explicit, narrow, non-circular, and does not manufacture source permission |
| GOV-CORR-002 | Run the frozen pair's interpreter prefix exactly as written and inspect command resolution/version. | Bare `python` is executable and >=3.12; otherwise the finding remains open and verdict is `FAIL` or `BLOCKED` as evidence warrants |

## Original GOV-01 regression matrix

Use the exact original definitions; this table states the minimum independent recheck, not a substitute for the original prompt.

| ID | Minimum independent recheck |
|---|---|
| G1 | Reconstruct the six-level authority order including the new dated scope decision |
| G2 | Map every `PLAN.md` phase, dependency, output, and gate; verify the rights deferral explicitly |
| G3 | Trace Esselunga/Carrefour/Unes/Pam, Pam-only trim, mandatory Esselunga, Wave 2, and online scope |
| G4 | Re-evaluate architecture proportionality and no request-time source coupling |
| G5 | Walk the dependency graph, negative Esselunga route, Pam route, and rights boundary |
| G6 | Simulate success, failure, blocked, fix, and positive/negative source-result routes |
| G7 | Check paths, numbering, hashes, immutability, addenda, and status/evidence boundaries |
| G8 | Attempt implementer self-audit, auditor repair, and self-greenlighting routes |
| G9 | Recheck template compatibility, placeholders, cross-links, and budget/security fields |
| G10 | Reconcile status, files, hashes, completion, source result, cost, and Git claims |
| G11 | Recompare every R1–R9 and AC1–AC8 row and Step 0.1 route |
| G12 | Re-threat-model source policy, request gates, stops, retention, privacy, and cost |
| G13 | Execute current host/interpreter discovery and ensure every first-pair check is runnable |
| G14 | Enumerate correction changes and reject implementation/external scope |
| GA1 | Give G1–G14 explicit supported results |
| GA2 | Resolve repository-relative links except declared future outputs |
| GA3 | Validate frontmatter, fences, tables, and non-template placeholders |
| GA4 | Count and compare exactly R1–R9 and AC1–AC8 in the original pair |
| GA5 | Reproduce original governance and Step 0.1 prompt hashes plus both fix-prompt hashes |
| GA6 | Check singular active artifact directories and classify reference-only legacy paths |
| GA7 | Repeat all required workflow simulations with one next action each |
| GA8 | Trace the private MVP route with retailer, scope, EUR 0, and rights-boundary decisions |
| GA9 | Confirm Step 0.1 remains bounded and cannot imply legal/commercial approval |
| GA10 | Confirm audit uses zero network/cost/external mutation and does not edit audited artifacts |

## Mandatory audit work

1. Inspect actual current files; do not rely on the summary or the prior audit's claims.
2. Reproduce all hashes and the exact interpreter commands.
3. Verify the user decision is explicit in authority, Phase 0/Step 0.5, private-MVP, and public/commercial boundaries.
4. Simulate at least: private Phase 1 entry after technical gates; public release without rights; commercialization without rights; technical reachability without permission; a future explicit public-rights approval; interpreter disappearance; and Step 0.1 attempted before audit `PASS`.
5. Validate all Markdown structure, relative links, frontmatter, IDs, paths, placeholders, and state transitions.
6. Enumerate all files and distinguish pre-existing files, correction-pair files, implementation changes, and audit-only writes.
7. Make no network request. Current external facts are unnecessary for this governance audit.

Run at minimum:

```powershell
Get-Command python | Format-List Name,CommandType,Source,Path
python --version
python -c "import sys; assert sys.version_info >= (3, 12), sys.version; print(sys.version)"
Get-FileHash -Algorithm SHA256 -LiteralPath `
  'docs\prompt\00-01-01-esselunga-online-data-spike.md', `
  'docs\audit\00-01-01-esselunga-online-data-spike-audit.md', `
  'docs\prompt\00-00-02-implementation-plan-and-workflow-governance-fix-01.md', `
  'docs\audit\00-00-02-implementation-plan-and-workflow-governance-fix-01-audit.md'
rg -n "production-rights|public release|commercialization|private|technical reachability|permission" `
  PLAN.md IMPLEMENTATION_PLAN.md IMPLEMENTATION_STATUS.md WORKFLOW.md OBJECTIVE.md
rg -n "\{\{" -g "*.md" -g "!*TEMPLATE.md" .
git status
```

## Finding severity and verdict rule

- `BLOCKING`: unsafe authorization, false completion/permission claim, frozen-artifact mutation, hash mismatch, privacy/cost/access violation, or self-greenlighting.
- `MAJOR`: either corrected finding remains open, an original G/GA criterion fails, a material gate is ambiguous, or commands remain unexecutable as declared.
- `MINOR`: bounded clarity or record defect that does not invalidate a binary criterion.
- `NOTE`: observation or accepted residual risk.

Return `PASS` only if R1–R5, AC1–AC6, GOV-CORR-001/002, G1–G14, and GA1–GA10 all pass and no blocking/major finding remains. Return `FAIL` for any failed requirement/criterion or open blocking/major defect. Return `BLOCKED` only if evidence or external state prevents a defensible pass/fail verdict.

## Required output and routing

Write `docs/audit/00-00-02-implementation-plan-and-workflow-governance-fix-01-audit-report.md` from the audit-report template.

If `PASS`:

1. Mark the governance correction `COMPLETE`, grant the governance green flag, and link the fix audit report.
2. Mark the existing byte-frozen Step 0.1 pair `READY` and release its implementation hold.
3. Make Step 0.1 implementation the next authorized action; do not implement it and do not create Step 0.2 artifacts.

If `FAIL`:

1. Mark governance `FIX_REQUIRED`, link the report, and keep Step 0.1 `GATED`.
2. Create the next numbered governance fix pair covering every blocking/major finding and all regressions.
3. Do not repair the documents during audit.

If `BLOCKED`, record the exact blocker, grant no green flag, keep Step 0.1 `GATED`, and create no successor.

The audit must report zero network requests, EUR 0 cost, all local writes, no external action, and no modification of audited artifacts.
