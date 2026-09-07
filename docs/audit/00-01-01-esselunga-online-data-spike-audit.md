---
artifact: audit_prompt
framework_version: "1.0"
workflow: "WORKFLOW.md"
step_id: "0.1"
step_name: "Esselunga public online-data feasibility spike"
cycle: "initial"
status: "READY"
created_on: "2026-09-04"
implementation_prompt: "docs/prompt/00-01-01-esselunga-online-data-spike.md"
implementation_summary: "docs/summary/00-01-01-esselunga-online-data-spike.md"
audit_report: "docs/audit/00-01-01-esselunga-online-data-spike-audit-report.md"
---

# Audit prompt — Step 0.1: Esselunga public online-data feasibility spike

## Audit objective and independence

Act as a skeptical data-ingestion and web-source auditor in a fresh chat or independent agent. Determine whether the bounded Esselunga spike was implemented and reported faithfully, whether it obeyed access/cost/privacy constraints, and whether the claimed source-result and online-price scope follow from reproducible evidence.

Treat the implementation summary and research report as claims, not proof. Inspect code, fixtures, local evidence metadata, and actual behavior. Do not repair defects. Keep the workflow verdict separate from the source result: a correctly executed negative experiment may earn audit `PASS` while blocking the product's next step.

## Required reading

Read completely before judging:

1. `AGENTS.md`
2. `WORKFLOW.md`
3. `IMPLEMENTATION_PLAN.md`
4. `IMPLEMENTATION_STATUS.md`
5. `docs/prompt/00-01-01-esselunga-online-data-spike.md`
6. this audit prompt
7. `docs/summary/00-01-01-esselunga-online-data-spike.md`
8. `docs/research/00-01-esselunga-online-data-spike.md`
9. `GROCERY_DATA_FEASIBILITY.md`, especially Esselunga, source/scraping rules, location semantics, and legal limitations
10. every file under `experiments/esselunga/`, `tests/test_esselunga_spike.py`, `.gitignore`, and all local evidence manifests referenced by the summary

Re-open the current Esselunga robots files only within the audit's bounded live allowance if a defensible verdict requires current state.

## Preconditions

- Confirm `IMPLEMENTATION_STATUS.md` says Step 0.1 is `AUDIT_PENDING`, links the frozen prompt, summary, and this audit prompt, and names audit as the next action.
- Confirm the summary and research report exist and no audit report already grants a verdict.
- Recompute SHA-256 of both prompt files and compare with the implementation-start hashes. A silent prompt change is `BLOCKING`.
- Set current status to `AUDIT_IN_PROGRESS` before substantive audit work.
- Inspect the worktree and separate Step 0.1 changes from pre-existing project documents/directories.
- Confirm the repository was not initialized or committed unless the user independently authorized it after prompt creation.

## Requirement and acceptance matrix

| ID | Independent audit evidence/check | Pass condition |
|---|---|---|
| R1 | Inspect CLI/source and run gate/budget tests with a fake transport. Attempt live mode without the environment variable and configure more than 25 requests. | Offline/replay exists; ungated live refuses before socket access; hard ceiling cannot be exceeded; implementation performed at most one live invocation |
| R2 | Inspect robots evaluation and request ordering. Inject disallow, 401, 403, 429, CAPTCHA, and protected redirect responses while counting attempts. | Robots is evaluated first; each condition stops the run without retry/fallback/identity change; no disallowed live path appears in ledger |
| R3 | Trace every parsed field from minimized fixture/local hashed evidence through the parser. Count distinct accepted candidates and independently sample source fields if safe. | Records/field counts are supported; missing fields remain null; no catalog-completeness or availability overclaim |
| R4 | Feed valid Italian decimal, zero, negative, missing, malformed, and contradictory-price cases into the contract. Inspect timestamp/scope/provenance validation. | Only valid positive Decimal EUR candidates are accepted; required identity/scope/time/provenance fields cannot be omitted or invented |
| R5 | Recompute payload/fixture hashes and reconcile the manifest. Search all tracked/local evidence for cookies, tokens, headers, street/address values, and unredacted bodies. | Counts/hashes/times/status classes reconcile; no secret/session/personal-address leakage; manifest fields are complete |
| R6 | Disable socket creation and rerun all tests/replay. Inspect fixtures for size, origin, minimization, and coverage. | Default suite is deterministic/network-free; fixture set is minimized/synthetic and covers required cases; no full raw catalog is tracked |
| R7 | Reconstruct the report from request/evidence data and compare every numeric/field/scope/maintenance claim. | Method and results are reproducible, failed attempts disclosed, and unsupported legality/stability/stock claims absent |
| R8 | Apply the four fixed definitions independently to the evidence. | Exactly one conservative classification is justified and matches report/summary/status claim |
| R9 | Inspect summary/status/artifact paths and changes outside authorized scope. | Summary follows template; status transition is correct; no successor/other retailer/app scaffold exists |
| AC1 | Block sockets during complete default test and replay commands. | Zero attempted external connections and all expected offline checks pass |
| AC2 | Exercise environment gate, interval/concurrency configuration, request 26, robots, redirect, and stop codes with instrumented fakes. | Every guard is enforced structurally rather than by documentation alone |
| AC3 | Independently reconcile request ledger/report/summary and scan sensitive content. | Exact agreement and no prohibited data |
| AC4 | Revalidate every accepted or a statistically sufficient full-set sample when count is large. | Each satisfies key/name/positive Decimal EUR/time/scope/provenance; invalid records are excluded with explicit reasons |
| AC5 | Independently choose the source result before reading the implementation's conclusion a second time. | Auditor classification agrees, or discrepancy becomes a finding; positive outcome is not required for pass |
| AC6 | Map test cases to the required matrix and add temporary audit-only hostile inputs. | Every required case is exercised and assertions prove behavior, not only exit success |
| AC7 | Inspect dependency/configuration/filesystem and external-action evidence; scan for vendor SDKs, proxies, CAPTCHA services, credentials, account data, Git metadata, and deployment. | Direct cost EUR 0 and every prohibited action absent |
| AC8 | Enumerate changed files and current workflow artifacts. | Only authorized scope changed; state is correct; no report/successor/fix pair pre-created by implementation |

## Mandatory audit work

1. Inspect actual source and tests; do not accept function names, comments, type hints, the report, or the summary as proof.
2. Recompute the frozen prompt hashes and all tracked fixture/evidence hashes.
3. Run the exact offline commands from the implementation prompt with outbound sockets blocked.
4. Run temporary audit-only tests from outside tracked source that instrument HTTP calls and independently exercise request budget, ordering, interval/concurrency, redirect, robots, stop, price, scope, and manifest behavior.
5. Confirm no source path was requested contrary to the robots decision captured at that time. Do not infer permission from robots `Allow`.
6. Inspect local gitignored evidence only as necessary. Do not copy raw bodies, cookies, tokens, or address data into the audit report.
7. Reconcile all reported counts, timestamps, hashes, parsed records, field coverage, warnings, failures, retries, and classification.
8. Scan for credentials, cookies, session IDs, tokens, exact addresses, paid SDKs/services, third-party scraping vendors, proxy/CAPTCHA code, other retailers, and unauthorized application scaffolding.
9. Confirm exact direct cost, account/terms acceptance, external mutations, and version-control state.

Run at minimum:

```powershell
python --version
python -m compileall -q experiments tests
python -m unittest discover -s tests -p "test_esselunga_spike.py" -v
python experiments/esselunga/probe.py --help
python experiments/esselunga/probe.py --offline
git status
```

The expected `git status` result may be “not a git repository”; this is not itself a failure.

### Audit live allowance

The auditor may perform at most one manually gated, sequential live invocation with a hard total of **10 HTTP requests**, only to Esselunga-owned hosts and only if current robots/source behavior permits it. Use a separate local output root. Fetch robots first. Stop immediately on 401, 403, 429, CAPTCHA/challenge, protected redirect, disallow, or abnormal response; do not retry or widen access.

The audit does not need to force a live rerun when implementation evidence shows a challenge/denial or a current policy boundary. In that case use offline replay, hashes, and at most a robots/landing check within the same ten-request budget. Never make extra requests to turn a negative result positive.

If used:

```powershell
$env:FOOD_MANAGER_RUN_LIVE_ESSELUNGA = '1'
python experiments/esselunga/probe.py --live --max-requests 10 --output-root .local/esselunga-step-00-01-01-audit
Remove-Item Env:FOOD_MANAGER_RUN_LIVE_ESSELUNGA
```

Record the exact audit request count, UTC window, status/content classes, stop condition, and cost.

## Source-result classification audit

Choose exactly one independently:

- `CONNECTOR_CANDIDATE`: at least 10 distinct valid EUR-price records in one coherent public online scope plus bounded discovery/pagination, with no disallowed/protected dependency.
- `PARTIAL_PUBLIC_ONLY`: at least one reproducible valid public online price, but material coverage/discovery/context limits.
- `BLOCKED_BY_CONTEXT`: useful current price requires a prohibited/protected location/session route or triggers a stop condition.
- `NOT_FEASIBLE`: no reproducible current product price is available on the permitted public surface.

The classification is about the evidence at audit time. It is not a judgment that scraping is licensed or stable.

## Finding severity

- `BLOCKING`: violates R/AC, exceeds access/cost limits, bypasses controls, contacts a disallowed path, leaks credentials/customer/address data, fabricates a price/scope, silently changes the frozen pair, or makes the result unreliable.
- `MAJOR`: material parser/evidence/classification defect requiring correction before Step 0.2.
- `MINOR`: bounded defect that does not alter the experiment conclusion or safety.
- `NOTE`: observation or accepted residual risk.

## Verdict rule

Return `PASS` only if R1–R9 and AC1–AC8 pass, no blocking/major finding remains, the request/evidence record is honest and reproducible, and the source classification is defensible. A `PASS` may accompany any of the four source classifications.

Return `FAIL` for any failed criterion, access-control/policy/cost violation, missing material request evidence, fabricated or unsupported data/scope, incorrect classification, non-offline default suite, undisclosed side effect, or unauthorized scope.

Return `BLOCKED` only when missing evidence or external state prevents a defensible workflow verdict. Esselunga being technically inaccessible is not itself an audit blocker when the experiment demonstrates and classifies that result correctly.

## Required outputs and routing

Write `docs/audit/00-01-01-esselunga-online-data-spike-audit-report.md` from `docs/audit/AUDIT_REPORT_TEMPLATE.md`. Record the audit verdict and source classification separately, with exact evidence, discrepancies, request count, warnings, cost, and residual risk.

If audit verdict is `PASS` and source result is `CONNECTOR_CANDIDATE` or `PARTIAL_PUBLIC_ONLY`:

1. Mark Step 0.1 `COMPLETE`, grant the green flag, and link the audit report in `IMPLEMENTATION_STATUS.md`.
2. Create both `docs/prompt/00-02-01-carrefour-online-data-spike.md` and `docs/audit/00-02-01-carrefour-online-data-spike-audit.md` from the current templates, consistent with Step 0.2 in `IMPLEMENTATION_PLAN.md`.
3. Mark Step 0.2 `READY`; do not implement it.

If audit verdict is `PASS` and source result is `BLOCKED_BY_CONTEXT` or `NOT_FEASIBLE`:

1. Mark Step 0.1 `COMPLETE` with its green flag and negative source result.
2. Keep Step 0.2 `GATED` and record that an explicit operator decision is required because Esselunga is mandatory.
3. Create no successor prompt pair and do not silently remove Esselunga.

If audit verdict is `FAIL`:

1. Mark Step 0.1 `FIX_REQUIRED` and link the report.
2. Create `docs/prompt/00-01-02-esselunga-online-data-spike-fix-01.md` and `docs/audit/00-01-02-esselunga-online-data-spike-fix-01-audit.md` covering every blocking/major finding plus all original criteria.
3. Do not repair the implementation during audit.

If audit verdict is `BLOCKED`, record the exact evidence/external blocker, grant no green flag, and create no successor.

