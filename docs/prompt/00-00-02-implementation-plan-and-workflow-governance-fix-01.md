---
artifact: fix_implementation_prompt
framework_version: "1.0"
workflow: "WORKFLOW.md"
step_id: "GOV-01"
step_name: "Implementation plan and workflow validation"
cycle: "fix-01"
status: "READY"
created_on: "2026-09-06"
original_implementation_prompt: "NOT_APPLICABLE — GOV-01 was an audit-only governance cycle"
original_governance_audit_prompt: "docs/audit/00-00-01-implementation-plan-and-workflow-audit.md"
failed_audit_report: "docs/audit/00-00-01-implementation-plan-and-workflow-audit-report.md"
implementation_summary: "docs/summary/00-00-02-implementation-plan-and-workflow-governance-fix-01.md"
audit_prompt: "docs/audit/00-00-02-implementation-plan-and-workflow-governance-fix-01-audit.md"
---

# Fix prompt — GOV-01: Implementation plan and workflow validation, cycle fix-01

## Mission

Correct GOV-CORR-001 and GOV-CORR-002 from the corrected GOV-01 audit without expanding the governance task or implementing Step 0.1.

The operator's authoritative 2026-09-06 decision is: **defer production-rights approval until public release or commercialization**. Encode that decision explicitly while preserving the rule that technical reachability is not permission and that no public release, publication, sharing beyond the private project, or commercialization may proceed without a defensible source-specific rights path.

Revalidate the frozen Step 0.1 interpreter commands on the current Windows host. The current pair may remain unchanged only if bare `python` is now available and meets the plan's Python 3.12-or-newer baseline. If it is not, stop this cycle with the finding unresolved; do not silently edit the frozen pair.

## Required reading

Read completely before changing anything:

1. `AGENTS.md`
2. `WORKFLOW.md`
3. `IMPLEMENTATION_PLAN.md`
4. `IMPLEMENTATION_STATUS.md`
5. `PLAN.md`
6. `OBJECTIVE.md`
7. `GROCERY_DATA_FEASIBILITY.md`
8. `docs/audit/00-00-01-implementation-plan-and-workflow-audit.md`
9. `docs/audit/00-00-01-implementation-plan-and-workflow-audit-report.md`, including its 2026-09-06 corrective addendum
10. this fix prompt
11. `docs/audit/00-00-02-implementation-plan-and-workflow-governance-fix-01-audit.md`
12. `docs/prompt/00-01-01-esselunga-online-data-spike.md`
13. `docs/audit/00-01-01-esselunga-online-data-spike-audit.md`
14. the current implementation, fix, summary, audit-prompt, and audit-report templates

## Preconditions

- The corrected GOV-01 verdict is `FAIL`; governance is `FIX_REQUIRED`; Step 0.1 is `GATED`.
- The operator explicitly authorized the production-rights deferral and creation/implementation of this correction cycle on 2026-09-06.
- This prompt and its paired audit prompt exist before substantive correction work and agree on IDs, paths, scope, and checks.
- The repository is expected to be an unversioned worktree. Record `git status`; do not initialize Git.
- Preserve the original GOV-01 prompt/report history and the Step 0.1 pair byte-for-byte.
- Move this cycle from `READY` to `IN_PROGRESS` in `IMPLEMENTATION_STATUS.md` and record both prompt hashes before substantive edits.

## Blocking findings

| Finding ID | Required correction | Required regression evidence |
|---|---|---|
| GOV-CORR-001 | Explicitly reconcile `PLAN.md`'s Phase 0 production-rights gate with the operator's later private-project decision: private/internal technical phases may proceed without production-rights approval, but public release, publication/sharing, and commercialization remain gated on a defensible source-specific rights path. | Authority text, Step 0.5/Phase 0 gate, release boundary, status scope, and hostile checks showing neither a hidden pre-Phase-1 rights gate nor an implied permission claim |
| GOV-CORR-002 | Prove the frozen Step 0.1 pair's bare-`python` verification commands execute on the current host using Python 3.12 or newer. If they do not, leave the finding unresolved and do not edit the frozen pair. | `Get-Command python`, exact `python --version`, version assertion, frozen-pair hashes before/after, and paired audit recheck |

## Preserved original governance requirements

The exact G1–G14 and GA1–GA10 definitions in `docs/audit/00-00-01-implementation-plan-and-workflow-audit.md` remain binding. This fix may change only the two corrected conclusions and must preserve all other passing behavior.

| IDs | Preserved obligation |
|---|---|
| G1–G3 | Explicit authority, complete phase mapping, and fixed retailer/scope decisions |
| G4–G6 | Proportionate architecture, gated dependencies, and unambiguous state/verdict routing |
| G7–G10 | Artifact conventions, role separation, usable templates, truthful state/files/hashes |
| G11–G14 | Symmetric/executable Step 0.1 pair, safe source policy, binary evidence, and bounded repository changes |
| GA1–GA5 | Explicit supported results, link/Markdown integrity, matched IDs, and reproducible hashes |
| GA6–GA10 | Directory consistency, deterministic routes, viable private roadmap, bounded Step 0.1, and zero unauthorized external action |

## Authorized scope

Substantive implementation may change only:

```text
IMPLEMENTATION_PLAN.md
IMPLEMENTATION_STATUS.md
docs/summary/00-00-02-implementation-plan-and-workflow-governance-fix-01.md
```

This pre-created frozen cycle also adds:

```text
docs/prompt/00-00-02-implementation-plan-and-workflow-governance-fix-01.md
docs/audit/00-00-02-implementation-plan-and-workflow-governance-fix-01-audit.md
```

Do not edit `PLAN.md`; preserve it as the older strategic source and use the authority rule for the later explicit user decision. Do not edit `WORKFLOW.md`, templates, the corrected GOV-01 report, the original governance prompt, the Step 0.1 pair, or any product/research source.

## Requirements and deliverables

| ID | Requirement | Evidence expected |
|---|---|---|
| R1 | Add the dated production-rights deferral to the implementation plan's authority/supersession section and carry it into the Phase 0/Step 0.5 gate. | Exact `IMPLEMENTATION_PLAN.md` locations and traceability search |
| R2 | State the invariant positively and negatively: private/internal technical work may advance through the private MVP gates, while public release, external publication/sharing, or commercialization requires a defensible source-specific access/display/retention rights path; technical reachability never establishes it. | Phase-gate and release-boundary text plus status scope |
| R3 | Run `Get-Command python`, `python --version`, and a version assertion proving Python >=3.12. Preserve the frozen Step 0.1 prompt hashes. | Exact command outputs and before/after hashes |
| R4 | Preserve all original governance constraints, retailer ordering, source safety rules, frozen artifacts, zero-cost policy, and role separation. | Full regression searches, structural checks, and scope inventory |
| R5 | Create the declared implementation summary, record all verification/warnings/deviations/cost/actions, and move this cycle to `AUDIT_PENDING` without granting a green flag or releasing Step 0.1. | Summary and current status snapshot |

## Non-goals

- Do not implement or live-run Step 0.1.
- Do not access any retailer, external website, API, or provider.
- Do not determine that any retailer access method is licensed, supported, or commercially reusable.
- Do not weaken the access-control, privacy, evidence, price-scope, or EUR 0 constraints.
- Do not alter retailer order, the Pam-only fallback, or Wave 2 scope.
- Do not rewrite historical research or the original/corrected audit evidence.
- Do not create a Step 0.1 replacement pair unless a later authorized cycle is required because the current interpreter revalidation fails.
- Do not create successor source prompts, initialize Git, commit, deploy, publish, contact third parties, create accounts, accept terms, or incur cost.

## Network, external-action, and cost budget

| Item | Authorized limit |
|---|---|
| Network | Zero requests; all checks are local |
| Accounts/credentials | None |
| External mutations/messages | None |
| Direct monetary cost | EUR 0 |
| Git/commit/deployment | None |

## Acceptance criteria

| ID | Criterion |
|---|---|
| AC1 | `IMPLEMENTATION_PLAN.md` explicitly identifies the 2026-09-06 production-rights deferral as a later authoritative scope decision and no longer leaves the `PLAN.md` Phase 0 gate silently conflicting. |
| AC2 | Step 0.5 and the Phase 0 gate allow private/internal technical progression after source-quality gates while preserving a hard rights gate before public release, external data publication/sharing, or commercialization. |
| AC3 | No corrected text claims that private/non-commercial status, robots permission, or technical reachability supplies legal permission, official support, display rights, retention rights, or commercial reuse rights. |
| AC4 | Bare `python` executes on the current Windows host, reports Python 3.12 or newer, and the frozen Step 0.1 prompt/audit hashes remain exactly `4EF84F9DF1CC2DE5467AB7E63ED41CD25183BA42406AFF4805ED429F0C549EC7` and `720DD63FE29C2C24D13BC339A724A19B51E2C283B88B13FB71071E3D2B8A0D0D`. |
| AC5 | G1–G14 and GA1–GA10 remain independently auditable with no new blocking/major contradiction, broken route, malformed artifact, unresolved placeholder, or unsafe authorization. |
| AC6 | Only authorized files change; no network request, external mutation, account/terms action, cost, Git initialization/commit, Step 0.1 implementation, or green flag occurs. |

## Mandatory verification

Run locally and record exact outputs, warnings, and exit states:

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
rg -n "Esselunga|Carrefour|Unes|Pam|Lidl|EUR 0|GATED|AUDIT_PENDING|COMPLETE" `
  AGENTS.md WORKFLOW.md IMPLEMENTATION_PLAN.md IMPLEMENTATION_STATUS.md
rg -n "\{\{" -g "*.md" -g "!*TEMPLATE.md" .
git status
```

Also validate all repository Markdown for balanced fences/frontmatter, table column consistency, and resolvable repository-relative links. Confirm the Step 0.1 pair is byte-unchanged and enumerate the final files.

## Required handoff

1. Create `docs/summary/00-00-02-implementation-plan-and-workflow-governance-fix-01.md` from the summary template.
2. Record evidence for R1–R5, AC1–AC6, GOV-CORR-001/002, original-governance regressions, exact commands/results, hashes, warnings, deviations, direct cost, external actions, and worktree state.
3. Update `IMPLEMENTATION_STATUS.md` to `AUDIT_PENDING`, link this prompt, its summary, and the paired audit prompt, and name independent governance fix audit as the next action.
4. Keep Step 0.1 `GATED` until the fix audit returns `PASS`.
5. Stop. Do not mark governance `COMPLETE`, grant a green flag, write the fix audit report, or implement/create any source successor.

## Final response

Lead with the implemented governance correction and state that independent audit is pending. Link the fix summary and changed plan/status. Report the interpreter result, frozen hashes, structural verification, zero network requests, EUR 0 cost, and absence of Git/commit/deployment. State explicitly that Step 0.1 remains held.
