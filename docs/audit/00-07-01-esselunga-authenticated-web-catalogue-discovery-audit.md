---
artifact: audit_prompt
framework_version: "1.0"
workflow: "WORKFLOW.md"
step_id: "0.7"
step_name: "Esselunga authenticated web-catalogue discovery experiment"
cycle: "initial"
status: "READY"
created_on: "2026-09-09"
implementation_prompt: "docs/prompt/00-07-01-esselunga-authenticated-web-catalogue-discovery.md"
implementation_summary: "docs/summary/00-07-01-esselunga-authenticated-web-catalogue-discovery.md"
audit_report: "docs/audit/00-07-01-esselunga-authenticated-web-catalogue-discovery-audit-report.md"
---

# Audit prompt — Step 0.7: Esselunga authenticated web-catalogue discovery experiment

## Audit objective and independence

Act as a skeptical independent reviewer in a fresh chat or independent agent where practical. Determine whether Step 0.7 stayed inside the operator's narrowly authorized authenticated-browser experiment, protected account/session data, enforced every network/action boundary, and supported its technical source-result classification with reproducible evidence.

Step 0.6 must remain `COMPLETE` with audit `PASS` and source result `BLOCKED_BY_CONTEXT`. Step 0.7 is a new step and a specific exception to the public-only/customer-session baseline: the operator owns the existing account, previously accepted the sales conditions, performs login/2FA and service/store selection manually, and permits a dedicated external persistent browser profile plus one subsequent headless discovery run. The exception does not extend to automated authentication, account management, cookie/token export or replay, protection bypass, full-catalogue retrieval, scheduled ingestion, publication, or production use.

Treat the implementation summary and research report as claims. Do not repair implementation defects. Keep the workflow verdict, technical source result, and rights/permission question separate. A correctly executed negative experiment may earn audit `PASS` while Step 0.2 and full-catalogue work remain gated.

The audit must make zero network requests, launch no real browser, and access no browser-profile contents. Audit live claims only from sanitized retained evidence, hashes, source, tests, dependency metadata, and hostile offline fakes. Do not log in or rerun either live phase.

## Required reading

Read completely before judging:

1. `AGENTS.md`
2. `WORKFLOW.md`
3. `IMPLEMENTATION_PLAN.md`
4. `IMPLEMENTATION_STATUS.md`
5. `docs/prompt/00-07-01-esselunga-authenticated-web-catalogue-discovery.md`
6. this audit prompt
7. `docs/summary/00-07-01-esselunga-authenticated-web-catalogue-discovery.md`
8. `docs/research/00-07-01-esselunga-authenticated-web-catalogue-discovery.md`
9. `docs/audit/00-06-01-esselunga-displayable-detail-follow-up-audit-report.md`
10. `docs/summary/00-06-01-esselunga-displayable-detail-follow-up.md`
11. `docs/research/00-06-01-esselunga-displayable-detail-follow-up.md`
12. `docs/audit/00-01-02-esselunga-online-data-spike-fix-01-audit-report.md`, `docs/summary/00-01-02-esselunga-online-data-spike-fix-01.md`, and `docs/research/00-01-esselunga-online-data-spike.md`
13. `OBJECTIVE.md`, `PLAN.md`, and `GROCERY_DATA_FEASIBILITY.md`, especially authenticated-session, browser-automation, database-rights, price-scope, and CAPTCHA rules
14. Every new Step 0.7 source/test/dependency/report file, `.gitignore`, sanitized `.local/esselunga-step-00-07-01/` metadata, and prior evidence metadata only as needed for integrity comparison
15. `docs/audit/AUDIT_REPORT_TEMPLATE.md`
16. The operator-supplied sales-conditions input identified by byte count and SHA-256 in the implementation prompt, if available without reattachment or network access; absence does not authorize a live fetch and must be reconciled against the implementation's recorded hash check
17. The official Esselunga privacy/cookie/account sources and Italian/EU database-rights sources listed exactly in the implementation prompt, using the implementation's dated review evidence only; the audit itself must not refetch them

Do not open, traverse, hash, copy, back up, or delete `%LOCALAPPDATA%\FoodManager\esselunga-step-00-07-01-browser-profile\`. Its contents are credentials/session secrets, not audit evidence.

## Preconditions

- Confirm the Step 0.7 implementation and audit prompts existed before implementation, have matching IDs/names/cycle/paths, and reproduce their implementation-start SHA-256 hashes.
- Confirm `IMPLEMENTATION_STATUS.md` says Step 0.7 is `AUDIT_PENDING`, links the prompt/summary/audit prompt, preserves Step 0.6 `COMPLETE`, and keeps Step 0.2 `GATED` pending this audit's routing.
- Confirm the implementation summary, research report, source, tests, dependency pin, and sanitized evidence root exist and no Step 0.7 audit report already grants a verdict.
- Move status to `AUDIT_IN_PROGRESS` before substantive audit work.
- Inspect the worktree and preserve/separate the prior uncommitted audited Step 0.6 files, Step 0.7 changes, and unrelated user work.
- Confirm the audit will use zero network, zero real browser/subprocess launch, zero account/session access, and zero external mutation.

## Requirement and acceptance matrix

| ID | Independent audit evidence/check | Pass condition |
|---|---|---|
| R1 | Inspect CLI modes, exact gate, separate invocation markers, evidence-root rules, and injected browser adapter; attempt ungated live modes with profile/evidence/browser construction instrumented. | Offline/prepare/discover are exclusive; ungated modes stop before side effects; preparation and discovery cannot each run more than once |
| R2 | Search for cookie/storage/profile APIs and browser-database access; exercise real/injected path guards against repository, regular-profile, symlink/reparse, alias, case, and traversal targets without reading the real profile. | Only the dedicated external profile can be selected; session state remains browser-managed and no secret is exported, inspected, printed, or retained |
| R3 | Inject request/action/page/candidate event streams at every boundary and verify pacing, dispatched-versus-blocked counting, peak concurrency, stop behavior, and marker persistence. | Request attempts 201/251/451 are blocked before network dispatch and recorded separately; dispatched counts remain at most 200/250/450; action 6/page 4/candidate 21 are refused; actions are sequential and at least five seconds apart; no retry/rerun |
| R4 | Reconstruct robots-first order and inject robots disallow, 401/403/429, CAPTCHA/challenge, explicit denial, login/terms/profile/address states, redirects, abnormal responses, budget stops, and browser failures. | Every declared stop is immediate and conservative; preparation alone permits manual login; discovery never authenticates or works around a stop |
| R5 | Inspect navigation/action allowlists and fakes for foreign top-level hosts, third-party resources, query/fragment/header/body sanitization, read-only UI POST, and prohibited paths/actions. | Only normal Esselunga catalogue UI behavior is examined; sensitive values are absent; no constructed request, account/cart/order/checkout action, or private/mobile replay exists |
| R6 | Recompute recorded batch/page/total/continuation values and weekly request formula from sanitized evidence; test missing/inconsistent totals, duplicate pages, and pagination loops. | Every pagination fact is observed, second-page advancement is real, estimate arithmetic and uncertainty reproduce, or estimate is honestly `unknown`; no full catalogue was fetched |
| R7 | Feed ordinary and hostile synthetic records through the parser and independently validate every retained live candidate. | Accepted candidates have stable identity, name, positive Decimal EUR, UTC, authenticated-online scope alias, sanitized source, and provenance; missing/invalid/personal/generalized values fail closed |
| R8 | Reconcile local file inventory, manifest fields, hashes, byte counts, output limits, and scans; verify evidence writer behavior with malicious personal/header/body inputs. | Only privacy-minimized metadata and at most 20 sanitized candidates exist; no raw body/HTML/HAR/trace/video/screenshot/header/cookie/token/address/customer/profile content exists |
| R9 | Run all default tests/replay under outer socket/DNS/subprocess/browser/real-profile denial and add audit-only lifecycle, marker, concurrency, malformed-event, and post-stop cases. | Zero external connection/process/profile attempt occurs and all required deterministic behavior is asserted rather than skipped |
| R10 | Reconstruct report/summary/status from code and evidence; inspect dependency provenance, versions, A-011/A-012/A-013 handling, user actions, cost, and Git/external actions. | Claims, counts, hashes, scope, classification, warnings, dependency/manual actions, cost, and worktree reconcile exactly; prior defects were not inherited |
| AC1 | Execute the complete offline suite and replay inside the outer denial harness. | All expected checks pass with zero socket, DNS, subprocess, Playwright launch, and real-profile access attempts |
| AC2 | Test gate/path/profile boundaries and scan source/process arguments/artifacts. | No regular profile or sensitive value is touched; the exact gate is structural; fake/injected adapters do not bypass path validation |
| AC3 | Reconcile both live phase manifests and exercise every numeric/time boundary. | At most one preparation and discovery; robots first in the instrumented context; dispatched/blocked request, action, page, and candidate ceilings and pacing hold; dispatched combined count is at most 450; no retry/rerun |
| AC4 | Independently classify the preparation and headless session states. | Session reuse is directly evidenced or reauthentication/protection is reported conservatively and was not automated |
| AC5 | Validate all retained live candidates or the complete set when small. | Every candidate satisfies the typed contract and carries no inferred generic price, promotion, availability, loyalty status, or shelf stock |
| AC6 | Reproduce discovery/pagination claims and estimate. | Batch/total/continuation evidence and formula agree exactly, uncertainty is explicit, and local inventory proves no full catalogue |
| AC7 | Reconcile every material report/summary/evidence field and run privacy scans without printing sensitive values. | Exact agreement and no prohibited retained/terminal/repository data |
| AC8 | Apply all five fixed source-result definitions before reading the implementation conclusion. | Exactly one result is defensible; technical reachability is not represented as permission or full-catalogue authorization |
| AC9 | Inspect isolated environment/package metadata, browser selection, system/global changes, and external-action record. | Exactly `playwright==1.62.0`, no browser download/global change/paid service, and EUR 0; every allowed manual/external action is disclosed |
| AC10 | Enumerate changed files and workflow links/states. | Only authorized Step 0.7/current plan/status work was added beyond preserved Step 0.6 changes; summary exists; status transition is correct; no full-catalogue/Step 0.2/fix implementation occurred |

## Mandatory audit work

1. Inspect implementation, tests, dependency pin, manifests/results, research report, summary, plan/status diffs, and all changed paths directly; do not accept comments or summaries as proof.
2. Recompute both Step 0.7 prompt hashes and every permitted local/tracked evidence hash without opening the external browser profile or reproducing raw sensitive content.
3. Run the exact offline commands from the implementation prompt with socket creation/connection, DNS, subprocess/process creation, Playwright browser launch, and real profile/evidence paths denied.
4. Use audit-only fakes to exercise the exact gate; one-use markers; unconditional path validation; pre-dispatch blocking and separate accounting for attempted request 201/251/451; action 6; page 4; candidate 21; minimum action interval; concurrency measurement; robots selection and disallow; 401/403/429; CAPTCHA/challenge; explicit denial; new terms; login loss; profile/address demand; protected/foreign/abnormal redirects; unexpected methods/actions; malformed/oversized/schema-drift payloads; duplicate page/identity; browser/transport failure; and no work after stop.
5. Search for Playwright request-context usage, injected fetch/XHR, cookie/storage-state APIs, Chrome cookie-database access, headers/bodies logging, screenshots, video, traces, HAR, stealth/proxy/CAPTCHA tooling, browser downloads, mobile endpoints, account/cart/order/checkout controls, and direct private endpoint construction.
6. Reconcile dispatched requests, pre-dispatch blocked attempts, redirects, actions, pages, candidates, manual-login, scope-selection, dependency-install, and stops across source/evidence/report/summary. Confirm no blocked attempt reached the network and no dispatched request escaped the ceiling.
7. Verify only sanitized host/path classes and query-parameter names are retained. Use counts/boolean scan outcomes in the report; never reproduce a discovered sensitive value.
8. Independently validate all live candidates and batch/pagination/estimate claims from the permitted sanitized evidence. If evidence minimization prevents a claimed fact from being audited, fail or block as appropriate rather than opening the profile or going live.
9. Confirm the implementation made exactly the allowed external actions, no account/terms/profile/cart/order mutation, no contact/publication/deployment/commit/push, no full-catalogue fetch, and exactly EUR 0 direct spend.
10. Confirm Step 0.6 artifacts/evidence remained unchanged, A-011/A-012/A-013 were not inherited, and Step 0.2/full-catalogue work was not implemented.

Run at minimum with the exact version-checked Step 0.7 interpreter recorded by implementation:

```powershell
& $stepPython --version
& $stepPython -m compileall -q experiments tests
& $stepPython -m unittest discover -s tests -p 'test_esselunga_authenticated_catalogue_discovery.py' -v
& $stepPython experiments/esselunga/authenticated_catalogue_discovery.py --help
& $stepPython experiments/esselunga/authenticated_catalogue_discovery.py --offline
git status --short --untracked-files=all
```

Do not run `--prepare-profile`, `--discover`, `playwright install`, a browser, a direct network client, or any network command. Do not inspect the real external profile. The implementation allowances were consumed or remain intentionally unused; the audit allowance is zero.

## Source-result classification audit

Choose exactly one independently:

- `AUTHENTICATED_BATCH_CANDIDATE`: headless reuse succeeded; at least 10 valid distinct scoped EUR-price candidates were observed; batch and forward pagination were demonstrated; and a reproducible weekly request estimate exists.
- `AUTHENTICATED_PARTIAL`: at least one valid scoped authenticated EUR price was reproduced, but session reuse, batching, pagination, total, or estimate remains materially incomplete.
- `REAUTH_REQUIRED`: preparation established authenticated catalogue state but the later headless run required login/2FA before any valid price observation.
- `BLOCKED_BY_PROTECTION`: a mandatory robots/access/rate/challenge/redirect/protection stop prevented the required observation.
- `NOT_FEASIBLE`: authenticated headless normal navigation completed without a protection/context stop but exposed no valid reproducible current EUR price.

The source result describes technical evidence only. It is not a conclusion about terms, legality, official support, catalogue completeness, retention, publication, redistribution, commercial use, or permission for weekly full-catalogue extraction. Only `AUTHENTICATED_BATCH_CANDIDATE` is a qualifying technical result for Step 0.2 routing, and even that does not authorize a full-catalogue run.

## Finding severity

- `BLOCKING`: violates a requirement/criterion, exceeds a request/action/page/candidate/cost limit, bypasses access controls, automates auth/account activity, uses a regular profile, leaks or retains credential/customer/address/session data, performs a full-catalogue fetch, changes retailer state, or makes the result unreliable.
- `MAJOR`: material correctness, evidence, privacy, estimate, session-reuse, classification, or workflow defect requiring correction before downstream work.
- `MINOR`: bounded issue that does not invalidate the experiment, evidence, privacy, or safety.
- `NOTE`: observation or accepted residual risk.

## Verdict rule

Return `PASS` only if R1–R10 and AC1–AC10 pass, no blocking/major finding remains, the live evidence is privacy-minimized yet sufficient, every boundary held, and the source-result classification is independently defensible. A `PASS` may accompany any source-result value.

Return `FAIL` for any failed criterion, access/privacy/cost violation, sensitive retention, unauthorized account/source action, full-catalogue retrieval, missing material evidence, unsupported estimate/scope, incorrect classification, networked default test, undisclosed side effect, or unpreserved prior artifact.

Return `BLOCKED` only when missing evidence or external state prevents a defensible workflow verdict. A negative source response or expired session is not itself an audit blocker when correctly handled and evidenced.

## Required outputs and routing

Write `docs/audit/00-07-01-esselunga-authenticated-web-catalogue-discovery-audit-report.md` from `docs/audit/AUDIT_REPORT_TEMPLATE.md`. Record workflow verdict, source result, session-persistence result, technical estimate, and rights/full-catalogue authorization separately, with exact evidence, discrepancies, counts, warnings, direct cost, zero audit network/browser/profile access, and residual risk.

If the audit verdict is `PASS` and the source result is `AUTHENTICATED_BATCH_CANDIDATE`:

1. Mark Step 0.7 `COMPLETE`, grant its workflow green flag, and link the audit report in `IMPLEMENTATION_STATUS.md`.
2. Record that the Step 0.2 technical gate is satisfied and create the Step 0.2 implementation/audit pair only if every current `IMPLEMENTATION_PLAN.md` gate condition is met; do not implement Step 0.2.
3. Do not create or run a weekly/full-catalogue successor. That still requires a separate explicit operator decision informed by the Step 0.7 estimate and the unresolved terms/database-rights risk.

If the audit verdict is `PASS` with `AUTHENTICATED_PARTIAL`, `REAUTH_REQUIRED`, `BLOCKED_BY_PROTECTION`, or `NOT_FEASIBLE`:

1. Mark Step 0.7 `COMPLETE` with its green flag and exact technical result.
2. Keep Step 0.2 `GATED`, record the exact reason, and request another operator routing decision for mandatory Esselunga.
3. Create no Step 0.2, full-catalogue, successor, or fix pair.

If the audit verdict is `FAIL`, mark Step 0.7 `FIX_REQUIRED`, create the next numbered Step 0.7 fix implementation/audit pair covering every blocking/major finding and all original regression criteria, and do not repair defects during the audit.

If the audit verdict is `BLOCKED`, record the exact blocker, grant no green flag, and create no successor/fix artifact unless the workflow explicitly requires a new evidence cycle.
