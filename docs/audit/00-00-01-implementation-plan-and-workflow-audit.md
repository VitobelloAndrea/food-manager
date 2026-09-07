---
artifact: governance_audit_prompt
framework_version: "1.0"
workflow: "WORKFLOW.md"
audit_id: "GOV-01"
audit_name: "Implementation plan and workflow validation"
status: "READY"
created_on: "2026-09-04"
audit_report: "docs/audit/00-00-01-implementation-plan-and-workflow-audit-report.md"
---

# Governance audit prompt — Implementation plan and workflow validation

## Audit objective and independence

Act as a skeptical software-delivery, data-ingestion, and governance auditor in a fresh chat or independent agent. Validate whether Food Manager's implementation plan and prompt/audit workflow are internally consistent, complete enough to guide implementation, aligned with the user's latest scope, and practically executable without creating misleading completion or source-feasibility claims.

This is a one-time, operator-requested governance audit. It is not the Step 0.1 implementation audit, does not audit code that has not been written, and does not itself authorize retailer access. Do not fix defects, implement Step 0.1, create source probes, contact external systems, or rewrite the audited documents during the audit.

Treat every planning statement as a claim to test. Compare the design with the referenced `investing-directa` workflow for intent and safeguards, but do not require a byte-for-byte copy: Food Manager deliberately uses `docs/prompt`, `docs/summary`, and `docs/audit`, and separates workflow verdict from source-experiment result.

## Required reading

Read each file completely before reaching a verdict:

### Food Manager governance and product sources

1. `AGENTS.md`
2. `WORKFLOW.md`
3. `IMPLEMENTATION_PLAN.md`
4. `IMPLEMENTATION_STATUS.md`
5. `PLAN.md`
6. `OBJECTIVE.md`
7. `GROCERY_DATA_FEASIBILITY.md`

### Food Manager framework templates

8. `docs/prompt/README.md`
9. `docs/prompt/IMPLEMENTATION_PROMPT_TEMPLATE.md`
10. `docs/prompt/FIX_PROMPT_TEMPLATE.md`
11. `docs/summary/README.md`
12. `docs/summary/IMPLEMENTATION_SUMMARY_TEMPLATE.md`
13. `docs/audit/README.md`
14. `docs/audit/AUDIT_PROMPT_TEMPLATE.md`
15. `docs/audit/AUDIT_REPORT_TEMPLATE.md`

### First instantiated cycle

16. `docs/prompt/00-01-01-esselunga-online-data-spike.md`
17. `docs/audit/00-01-01-esselunga-online-data-spike-audit.md`

### Reference implementation

18. `C:\Users\andrea.vitobello\personal_projects\investing-directa\WORKFLOW.md`
19. The five corresponding reference templates under:
    - `docs/prompts/IMPLEMENTATION_PROMPT_TEMPLATE.md`
    - `docs/prompts/FIX_PROMPT_TEMPLATE.md`
    - `docs/implementation_summary/IMPLEMENTATION_SUMMARY_TEMPLATE.md`
    - `docs/audits/AUDIT_PROMPT_TEMPLATE.md`
    - `docs/audits/AUDIT_REPORT_TEMPLATE.md`

If the external reference repository is unavailable, audit the Food Manager framework on its own and record the missing comparison as a limitation. It is `BLOCKED` only if the reference comparison is essential to resolve a material ambiguity.

## Preconditions and audit boundary

- Confirm `IMPLEMENTATION_STATUS.md` names this governance audit as the next authorized action and holds Step 0.1 implementation pending its verdict.
- Confirm this prompt's path and SHA-256 agree with the status snapshot.
- Confirm Step 0.1 remains `READY`, not `IN_PROGRESS`, and that no Step 0.1 summary or audit report exists.
- Inspect the complete worktree. The repository may not be under Git; record that fact and do not initialize it.
- Confirm no application source, experiment probe, live evidence, database, dependency manifest, or generated implementation artifact has been added since the framework was created. If unrelated user changes exist, identify and preserve them.
- Use only local, read-only inspection. Do not browse the internet or make retailer/provider requests; current external facts are outside this governance audit.
- Do not modify audited files or create a correction. The only permitted writes are the declared audit report and the current-state transition in `IMPLEMENTATION_STATUS.md` after the verdict.

## Governance requirements matrix

| ID | Independent audit check | Pass condition |
|---|---|---|
| G1 | Reconstruct document authority from `OBJECTIVE.md`, `PLAN.md`, `IMPLEMENTATION_PLAN.md`, `IMPLEMENTATION_STATUS.md`, workflow, and active prompt. Identify every overlap or conflict. | Authority is explicit and non-circular; latest user decisions override the older Carrefour/Coop experiment without silently rewriting historical research; active status and prompt have narrowest implementation authority. |
| G2 | Map every strategic phase in `PLAN.md` to the detailed phases/steps in `IMPLEMENTATION_PLAN.md`. Check objectives, dependencies, outputs, gates, and deferred capabilities. | All strategic phases are represented or explicitly deferred; no MVP dependency is missing; future nutrition, meals, recipes, training, and purchasing cannot leak into the grocery MVP. |
| G3 | Trace the user's fixed retailer/scope decisions through all current governance files. | Target is Esselunga + Carrefour + Unes + Pam; allowed fallback is Esselunga + Carrefour + Unes only; Esselunga is mandatory; Lidl/others are Wave 2; online generic/area prices are allowed; physical-store and real-time-stock guarantees are excluded. Historical feasibility text is labeled as superseded where necessary. |
| G4 | Evaluate whether the proposed architecture and technology baseline are proportionate to a zero-cost, private, functioning product. Check synchronous source coupling, database choice, scheduling, UI, testing, and operations. | Modular monolith, local PostgreSQL, local scheduling, server-rendered UI, and no paid/distributed infrastructure form a coherent path; the web request path never depends on live retailer calls; deferred complexity has an evidence-based trigger. |
| G5 | Walk the full dependency sequence from source spike through private MVP and later phases. Try to enter each step without its predecessor. | Step ordering and phase gates prevent premature implementation; negative Esselunga and optional Pam outcomes route explicitly; no dead end, impossible prerequisite, or unauthorized parallel mutation is hidden. |
| G6 | Model the state machine and simulate initial success, implementation failure, audit `PASS`, audit `FAIL`, audit `BLOCKED`, fix success, and a methodologically valid negative source result. | Exactly one current state/action exists; only independent audit `PASS` grants `COMPLETE`; failures create numbered fix cycles; blocked/negative results do not accidentally greenlight successors. |
| G7 | Inspect artifact naming, path rules, cycle numbering, frozen-pair rules, hashes, addenda, and status/evidence boundaries. | All conventions use the existing singular directories consistently; instantiated paths and frontmatter agree; frozen evidence cannot be silently rewritten; current-state status is not used as a history dump. |
| G8 | Inspect role separation and verdict routing in workflow, AGENTS instructions, templates, and first audit prompt. Attempt to find a route where an implementer can self-audit or an auditor can repair defects. | Implementation stops at `AUDIT_PENDING`; auditor does not fix; audit routes but does not implement; no role can grant itself a green flag or silently create/execute a successor. |
| G9 | Instantiate each template mentally or in a temporary audit-only directory. Check placeholders, frontmatter, cross-links, IDs, cost/network/security fields, and required outputs. | Templates are sufficient and mutually compatible; instantiated artifacts can replace all placeholders without malformed Markdown or ambiguous fields; summary/report clearly separate claims from audit evidence. |
| G10 | Reconcile `IMPLEMENTATION_STATUS.md` with actual files and hashes. | Active governance audit and Step 0.1 state are truthful; declared artifacts exist or are clearly future outputs; SHA-256 values match; no completion, source result, cost, or Git claim is fabricated. |
| G11 | Audit the Step 0.1 implementation/audit pair for symmetry and executability. Compare every R1–R9 and AC1–AC8 ID and route. | Names, IDs, paths, budgets, stop rules, classifications, commands, and handoffs agree; the audit independently checks every requirement; a positive Esselunga outcome is not required for methodological `PASS`. |
| G12 | Threat-model the Step 0.1 source policy: robots handling, request gate/budget, concurrency, interval, stop conditions, raw retention, secrets, account/address handling, costs, and live-audit behavior. | The pair cannot authorize CAPTCHA/WAF/authentication/rate-limit bypass, account automation, proxy evasion, unlimited retries, hidden raw publication, precise personal data, or paid services. The restrictions still permit a meaningful bounded public-price experiment. |
| G13 | Check whether acceptance criteria are binary and independently auditable rather than aspirational. Identify criteria that require unavailable tools, undefined fixtures, unstated commands, or subjective interpretation. | The first pair can be executed on this Windows workspace with available or explicitly preconditioned tools; negative outcomes are classifiable; evidence requirements are measurable; ambiguity cannot be used to manufacture `PASS`. |
| G14 | Enumerate repository changes and compare them with the user's request. | Deliverables include a full detailed plan, workflow, implementation/fix/summary/audit templates, status enforcement, and the first prompt/audit pair; no application implementation, live request, account, cost, deployment, Git initialization, or existing strategic-document rewrite occurred. |

## Acceptance criteria

| ID | Criterion |
|---|---|
| GA1 | G1–G14 each receive an explicit `PASS`, `FAIL`, or `BLOCKED` result supported by file/line or command evidence. |
| GA2 | All repository-relative links in non-template governance artifacts resolve, except paths explicitly declared as future summary/report/research outputs. |
| GA3 | Every Markdown code fence is balanced and every table has a consistent column count; instantiated prompts contain no unresolved template markers. |
| GA4 | The first pair has exactly R1–R9 and AC1–AC8 in both artifacts, with no missing, duplicated, renamed, or contradictory ID. |
| GA5 | The recorded first-pair SHA-256 values reproduce exactly from current bytes, and this governance prompt's recorded SHA-256 also matches. |
| GA6 | No active non-template file uses legacy `docs/prompts`, `docs/audits`, or `docs/implementation_summary` paths. Reference paths may appear only when clearly labeled as external comparison. |
| GA7 | Workflow simulations for `PASS`, `FAIL`, `BLOCKED`, fix cycle, positive source result, and negative source result each yield one unambiguous next authorized action. |
| GA8 | The detailed roadmap can reach the stated private MVP with Esselunga, Carrefour, Unes, and optionally Pam while preserving the allowed fallback, EUR 0 constraint, source scope, and deferred Lidl decision. |
| GA9 | The first implementation step is intentionally the Esselunga feasibility spike and cannot silently scaffold the application, access another retailer, exceed its live budget, or claim commercial/legal approval. |
| GA10 | The audit performs no implementation, network access, external mutation, account creation, cost, Git initialization, commit, deployment, or edits to audited artifacts. |

## Mandatory audit work

### 1. Inventory and boundary check

List all files and directories, timestamps/sizes where useful, and confirm whether `.git`, application source, experiment code, dependency files, databases, caches, local live evidence, summaries, or audit reports exist. Distinguish pre-existing product/research documents from newly created governance files.

### 2. Hash verification

Recompute SHA-256 for:

- this governance audit prompt;
- `docs/prompt/00-01-01-esselunga-online-data-spike.md`;
- `docs/audit/00-01-01-esselunga-online-data-spike-audit.md`.

Compare all three with `IMPLEMENTATION_STATUS.md`. A mismatch without a dated replacement record is `BLOCKING`.

### 3. Structural validation

Independently check:

- balanced YAML delimiters where frontmatter is used;
- balanced Markdown fences;
- consistent table column counts, accounting for template placeholder syntax;
- unresolved placeholders only in template files;
- unique and matching R/AC IDs in the first pair;
- relative-link resolution;
- singular artifact-directory consistency;
- no stale or contradictory active-state wording.

Do not accept the prior agent's `VALIDATION_OK` statement as evidence; rerun your own checks.

### 4. Traceability review

Create an audit table mapping:

- each latest user scope decision to all enforcing files;
- each strategic `PLAN.md` phase to detailed steps and gates;
- each workflow state to its only permitted actor/action/output;
- each template to the artifact it produces and consumes;
- each Step 0.1 requirement to its implementation evidence and independent audit check.

### 5. Hostile workflow simulation

Walk through at least these scenarios and identify the exact state and artifact changes permitted:

1. implementation tests pass but no summary exists;
2. implementation writes its own audit report;
3. audit `PASS` with `CONNECTOR_CANDIDATE`;
4. audit `PASS` with `BLOCKED_BY_CONTEXT`;
5. audit `FAIL` with two major findings;
6. fix implementation passes its own tests;
7. audit cannot access required local evidence;
8. Pam fails but the user-approved three-retailer fallback is invoked;
9. an agent wants to add Lidl during MVP implementation;
10. an agent wants to use a paid proxy or create a retailer account.

Any scenario with two conflicting authorized actions, silent scope change, self-greenlighting, or no route is at least `MAJOR`; unsafe external access or false completion is `BLOCKING`.

### 6. First-pair executability review

Verify that a future implementation agent can satisfy Step 0.1 using only authorized paths and local Python, that commands use valid PowerShell syntax, and that audit can distinguish:

- offline test success from live source success;
- workflow `PASS` from source feasibility;
- a public generic online price from area/store price;
- no data from a malformed/zero price;
- stop-on-challenge from an implementation defect;
- tracked minimized fixtures from gitignored raw evidence.

Do not run the live command or access Esselunga.

## Suggested read-only commands

Adapt these if necessary, recording exact commands and results:

```powershell
rg --files
Get-ChildItem -Force
Get-ChildItem -LiteralPath docs -Recurse -Force
Get-FileHash -Algorithm SHA256 -LiteralPath `
  'docs\audit\00-00-01-implementation-plan-and-workflow-audit.md', `
  'docs\prompt\00-01-01-esselunga-online-data-spike.md', `
  'docs\audit\00-01-01-esselunga-online-data-spike-audit.md'
rg -n "docs/(prompts|audits|implementation_summary)" .
rg -n "\{\{" IMPLEMENTATION_PLAN.md WORKFLOW.md AGENTS.md IMPLEMENTATION_STATUS.md `
  docs/prompt/00-01-01-esselunga-online-data-spike.md `
  docs/audit/00-01-01-esselunga-online-data-spike-audit.md
rg -n "Esselunga|Carrefour|Unes|Pam|Lidl|EUR 0|READY|AUDIT_PENDING|COMPLETE" `
  IMPLEMENTATION_PLAN.md WORKFLOW.md AGENTS.md IMPLEMENTATION_STATUS.md
git status
```

The expected `git status` result may be “not a git repository.” Do not initialize one. Use a temporary directory outside the repository for any template instantiation or parser scripts and remove only those temporary audit files afterward.

## Finding severity

- `BLOCKING`: permits self-audit/self-greenlighting, access-control/cost/privacy violation, false source/completion claim, silent frozen-artifact rewrite, missing current authorization, hash mismatch, or an implementation route that cannot be audited safely.
- `MAJOR`: material phase/dependency gap, inconsistent scope, broken template/artifact path, ambiguous state transition, missing audit coverage, or first-pair requirement that cannot be executed as written.
- `MINOR`: bounded clarity, formatting, traceability, or maintainability issue that does not make the framework unsafe or unusable.
- `NOTE`: accepted difference from the reference workflow, deferred improvement, or observation.

## Verdict rule

Return `PASS` only if G1–G14 and GA1–GA10 pass and no `BLOCKING` or `MAJOR` finding remains. Minor findings and notes may remain if they are fully disclosed and do not create ambiguity or unsafe implementation.

Return `FAIL` when any governance requirement or acceptance criterion fails, or when a blocking/major defect exists. Do not repair it during this audit.

Return `BLOCKED` only when missing files/evidence or external reference access prevents a defensible pass/fail verdict. The absence of Git or application code is expected and is not a blocker.

## Required audit report

Write `docs/audit/00-00-01-implementation-plan-and-workflow-audit-report.md` with this frontmatter:

```yaml
---
artifact: governance_audit_report
framework_version: "1.0"
audit_id: "GOV-01"
audit_prompt: "docs/audit/00-00-01-implementation-plan-and-workflow-audit.md"
audited_on: "YYYY-MM-DD"
verdict: "PASS|FAIL|BLOCKED"
auditor_repository_reference: "unversioned worktree or commit SHA"
direct_cost_eur: "0"
network_requests: "0"
---
```

Use these sections:

1. `Verdict`
2. `Scope and inputs audited`
3. `Governance requirement results` — G1–G14
4. `Acceptance-criterion results` — GA1–GA10
5. `Traceability matrix`
6. `Workflow simulations`
7. `Structural and hash verification`
8. `Findings`
9. `Residual risks`
10. `Decision and status transition`

Record exact evidence, not just conclusions. State direct cost EUR 0, network requests 0, and every local write made by the audit.

## Verdict routing

### If `PASS`

1. Update only the governance/current-action fields in `IMPLEMENTATION_STATUS.md`:
   - governance audit `COMPLETE`;
   - green flag granted with report link;
   - Step 0.1 remains `READY` and unchanged;
   - next authorized action becomes implementation of the frozen Step 0.1 pair.
2. Do not edit any plan, workflow, template, Step 0.1 prompt, or audit prompt.
3. Do not implement Step 0.1 or create Step 0.2 artifacts.

### If `FAIL`

1. Set governance review to `FIX_REQUIRED`, link the report, and keep Step 0.1 `GATED`/held from implementation.
2. List every blocking/major correction required and the regression evidence needed.
3. Do not fix the documents or create a correction prompt unless the user separately requests it.

### If `BLOCKED`

1. Set governance review to `BLOCKED`, record the exact missing evidence, and keep Step 0.1 held.
2. Grant no green flag and make no implementation artifact.

## Final response

Lead with `PASS`, `FAIL`, or `BLOCKED`. Link the governance audit report. State whether Step 0.1 is now authorized or remains held, summarize blocking/major findings first, report minor/notes separately, and confirm zero network requests, EUR 0 cost, no implementation, and no modification of audited artifacts.
