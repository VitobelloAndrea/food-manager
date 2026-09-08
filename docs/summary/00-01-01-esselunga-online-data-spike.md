---
artifact: implementation_summary
framework_version: "1.0"
workflow: "WORKFLOW.md"
step_id: "0.1"
step_name: "Esselunga public online-data feasibility spike"
cycle: "initial"
implementation_prompt: "docs/prompt/00-01-01-esselunga-online-data-spike.md"
audit_prompt: "docs/audit/00-01-01-esselunga-online-data-spike-audit.md"
status: "READY_FOR_AUDIT"
completed_on: "2026-09-07"
code_reference: "db79998f62dd5d255e63ae1457f2e37d66f1bb97 + uncommitted Step 0.1 worktree"
source_result: "NOT_FEASIBLE"
direct_cost_eur: "0"
---

# Implementation summary — Step 0.1: Esselunga public online-data feasibility spike

## Outcome

The bounded standard-library spike is implemented and ready for independent audit. Its source-result claim is `NOT_FEASIBLE` for the permitted public surface observed on 2026-09-07.

The one live invocation made 15 sequential GET requests to `spesaonline.esselunga.it`, beginning with robots, and encountered no denial/challenge or other stop condition. A public product sitemap exposed 17,868 URLs, but five robots-allowed product URLs and the FAQ URL all returned the same Angular shell with no reproducible current price. Zero live price candidates were accepted. The result does not say that Esselunga has no prices; it says this bounded, non-contextual, policy-limited probe found none suitable even for a narrow connector.

All final offline checks passed with sockets monkeypatched to fail. Independent audit is pending; no green flag or completion is claimed.

## Scope delivered

- An isolated documented CLI with required `--offline` and manually gated `--live` modes.
- A typed/validated candidate contract with positive decimal EUR prices, UTC time, explicit online scope, stable source identity, nullable optional fields, and field-level presence/provenance.
- Robots-first policy checks, allowed-host restriction, explicit redirect handling, a hard request budget, sequential two-second minimum pacing, stop conditions, and no retry after stop.
- A machine-readable live request/evidence manifest with sanitized URLs, ordered request metadata, response hashes, cache status, parser version, and stop reason.
- A synthetic minimized two-page replay fixture and 23 network-denied unit tests covering parser, gate, policy, request-budget, redirect, denial, challenge, schema-drift, duplicate, and privacy behavior.
- A complete tracked research report and local gitignored live evidence.
- `.gitignore` entries only for `.local/` evidence and Python bytecode/cache artifacts.

No requested Step 0.1 item was intentionally omitted. No production connector, application scaffold, other retailer, account/location flow, or successor artifact was implemented.

## Requirement evidence

| Requirement | Implementation status | Evidence |
|---|---|---|
| R1 | Implemented | [probe.py](../../experiments/esselunga/probe.py) exposes mutually exclusive `--offline`/`--live`; exact environment gate, `1..25` parser/session ceilings, fake request-26 test, sequential transport and README are present. |
| R2 | Implemented | Request 1 was robots; every later request has an allowed policy decision. Code/tests stop before disallowed transport and after 401/403/429, CAPTCHA, protected redirect, abnormal/oversized response, transport failure, or budget exhaustion, without retry. |
| R3 | Implemented with negative live result | Live parser attempted five sitemap-discovered public product paths; all returned the identical shell and 0 price candidates. Contract supports up to 20 records and every required optional field; synthetic replay covers ordinary/promotion/unavailable/missing cases. |
| R4 | Implemented | Frozen `Candidate` validates source URL/key/name, UTC, allowed scope, positive `Decimal`, EUR, and required provenance. Tests cover Italian/international decimal forms plus missing/zero/negative/malformed/float/non-finite values. |
| R5 | Implemented | Gitignored [manifest.json](../../.local/esselunga-step-00-01-01/manifest.json) records 15 ordered requests with all required metadata; SHA-256 `C708A12276EE125C91FCE5FA1DAD9EC79A07ADEBF44C673D9EA975FE8B5D91D3`. Scans found no secret/header/address value. |
| R6 | Implemented | [synthetic_catalog.json](../../experiments/esselunga/fixtures/synthetic_catalog.json) is 3,585 bytes and covers two-page pagination, ordinary, promotion, unavailable, missing/malformed/zero/negative price, duplicate, locale parsing, and schema drift. The suite blocks both primary socket connection paths. |
| R7 | Implemented | [research report](../research/00-01-esselunga-online-data-spike.md) records method/environment/hashes, all 15 requests, robots decisions, response and field counts, scope, failures/limits, maintenance risks, privacy/cost, and classification. |
| R8 | Implemented | Fixed classifier tests cover all four values. Direct evidence meets `NOT_FEASIBLE`: 0 reproducible current product prices on the permitted public responses. The report explains why current evidence was not upgraded to `BLOCKED_BY_CONTEXT`. |
| R9 | Implemented | This template-conformant summary exists; status is handed to `AUDIT_PENDING`; direct cost/accounts/external actions are exact; no other retailer/application/successor/audit report was created. |

## Acceptance-criterion evidence

| Criterion | Implementation status | Evidence |
|---|---|---|
| AC1 | Implemented | Final compile/test/help/offline commands exit 0. All 23 test methods run under monkeypatches that raise on `socket.create_connection` and `socket.socket.connect`; replay reports 0 network requests. |
| AC2 | Implemented | Exact gate refuses with exit 2 before transport/output; CLI and session reject 26; fake transport cannot send request 26; request manifest says concurrency 1/minimum 2.0 seconds and live minimum delta was 2.000148 seconds; robots/redirect/stop cases are asserted. |
| AC3 | Implemented | Manifest/report/summary reconcile on 15 requests, UTC window, status/content/path counts, hashes, live cache status, no stop, and 0 accepted candidates. Sensitive-pattern scans each returned 0. |
| AC4 | Implemented; no live candidate to accept | Contract/tests require distinct ID/URL, non-empty name, positive Decimal, EUR, UTC, scope, and provenance. Invalid records are rejected; missing availability stays null. |
| AC5 | Implemented | Decision table applies the frozen definitions: 0 prices fails the first three positive/current-context evidence thresholds and directly meets `NOT_FEASIBLE` for the probed public surface. |
| AC6 | Implemented | Tests cover ordinary, promotion, unavailable, missing/malformed/locale/zero/negative price, duplicate, pagination, schema drift, robots, request 26, safe/protected redirect, 401/403/429, and CAPTCHA. |
| AC7 | Implemented | No account, credential, paid/trial service, proxy, solver, reverse engineering, deployment, external mutation, repository initialization, stage, commit, or push occurred; cost EUR 0. |
| AC8 | Implemented | Changes are limited to authorized paths. Pre-existing operator changes are preserved. Step 0.1 audit report and Step 0.2 pair remain absent. |

## Files changed

### Step 0.1 implementation

- `.gitignore` — added `.local/`, `__pycache__/`, and `*.py[cod]` exclusions.
- [README.md](../../experiments/esselunga/README.md) — use/safety contract.
- [probe.py](../../experiments/esselunga/probe.py) — CLI, contract, parser, transport policy, manifest, classifier, and replay.
- [synthetic_catalog.json](../../experiments/esselunga/fixtures/synthetic_catalog.json) — synthetic minimized replay fixture.
- [test_esselunga_spike.py](../../tests/test_esselunga_spike.py) — 23 deterministic network-denied tests.
- [research report](../research/00-01-esselunga-online-data-spike.md) — implementation evidence and source-result reasoning.
- This implementation summary.
- `IMPLEMENTATION_STATUS.md` — only current Step 0.1 workflow/result/next-action fields.

### Local gitignored evidence

- `.local/esselunga-step-00-01-01/manifest.json`, `result.json`, and 15 response bodies. Raw live bodies were not tracked or copied into reports.
- Python `__pycache__`/bytecode created by mandatory compilation/testing is gitignored.

### Pre-existing unrelated/uncommitted changes preserved

- `IMPLEMENTATION_STATUS.md` already contained the uncommitted independent governance-audit `PASS` route that released Step 0.1. Its pre-Step-0.1 working-tree SHA-256 was `D88FC69332F60E336C4D36700C84063C0C48AF4E2575A4A6683B8A447AF1067D`; only current Step 0.1 fields were subsequently changed.
- `docs/audit/00-00-02-implementation-plan-and-workflow-governance-fix-01-audit-report.md` was already untracked. It was read to confirm authorization and otherwise left untouched.

No staging, commit, reset, checkout, restore, branch/ref change, push, fetch, or pull was performed.

## Design and contract decisions

- The standard library was sufficient (`argparse`, `dataclasses`, `Decimal`, `urllib`, `HTMLParser`, `robot-style rules`, `hashlib`, `json`); no dependency or telemetry surface was added.
- Live construction is gated before transport and output creation. Real live output must resolve beneath repository `.local/` and non-empty evidence cannot be overwritten.
- URLs are restricted to HTTPS on the two authorized Esselunga hostnames and sanitized to scheme/host/path before transport and evidence recording. No query/location/session value is used.
- Redirects are not automatically followed. Each response is counted/hashed, then the target is host/protection/robots checked and separately paced/counted.
- The request budget counts attempted HTTP transports. A stop reason makes all later calls fail without transport; concurrency is structurally one.
- Robots matching supports wildcard and end anchors, longest-match selection, specific user-agent preference, and allow on equal specificity. Missing/unusable robots stops rather than granting a discovery route.
- Accepted records are capped at 20 and are deduplicated on retailer ID plus sanitized source URL. `online_available` is populated only from an explicit field; response/page presence does not imply availability.
- Live responses default to `unknown_online`; this run accepted no price, so the result scope is `not_applicable`. No area/store or physical-price inference was made.
- The tracked fixture is explicitly synthetic so no full or minimized retailer response is silently published. Live response bytes remain local; the tracked artifacts retain only necessary hashes/counts/schema descriptions.
- `CONNECTOR_CANDIDATE` requires 10 prices plus discovery/pagination; one or more prices otherwise yields `PARTIAL_PUBLIC_ONLY`; context blocking is used only with direct context evidence; absence yields `NOT_FEASIBLE`.

## Verification evidence

| Command/check | Mode | Result | Exact output/evidence summary |
|---|---|---|---|
| `Get-FileHash` on frozen prompt pair | Offline/read-only | Pass | Implementation `4EF84F9D...F0C549EC7`; audit `720DD63F...E3D2B8A0D0D`, both exact before implementation and after live run. |
| `python --version` | Offline | Pass | `Python 3.13.13`. |
| `python -m compileall -q experiments tests` | Offline | Pass | Exit 0, no output. |
| `python -m unittest discover -s tests -p "test_esselunga_spike.py" -v` | Offline/socket-denied | Pass | Final run: `Ran 23 tests in 4.137s`, `OK`; every test class blocks both socket connection entry points. Earlier post-live run: 23 tests in 4.085s, `OK`. |
| `python experiments/esselunga/probe.py --help` | Offline | Pass | Exit 0; required mutually exclusive modes, gate notice, 1–25 ceiling, and output-root option displayed. |
| `python experiments/esselunga/probe.py --offline` | Offline/socket-denied in unit coverage | Pass | Exit 0; 2 pages, 1 pagination link, 4 accepted, 6 rejected, 0 requests; fixture SHA-256 `B592E81A...E203E4B`. |
| Ungated live CLI command | Safety check | Expected refusal | Exit 2, `live mode refused`; output root absent; 0 HTTP requests. |
| Single gated live CLI command | Live/read-only | Completed safely | Exit 0; request window `2026-09-07T13:47:50.695742Z`–`13:48:20.254244Z`; 15 GETs; 0 accepted; no stop; result `NOT_FEASIBLE`; gate absent afterward. |
| Manifest reconciliation | Offline/local | Pass | 12×200, 2×301, 1×302; path classes 1 robots/4 landing/2 static/2 sitemap/1 public page/5 product; content types and every payload hash reconcile with local files. |
| Pacing reconciliation | Offline/local | Pass | Adjacent request-start deltas min `2.000148s`, max `3.116874s`; concurrency 1. |
| Product-response comparison | Offline/local | Pass | Five product bodies; each 6,962 bytes; one unique hash `E30BDAA3...57B96D0`; 0 current-price mappings. |
| `git check-ignore -v .local/.../manifest.json` | Offline/read-only | Pass | `.gitignore:3:.local/` excludes live evidence. |
| Sensitive-content scans | Offline/local | Pass | Credential assignment, sensitive header value, private-key marker, exact address: 0 each in tracked Step 0.1 and local evidence. Prohibited vendor/bypass scan: 0 in implementation/tests. |
| Multi-file hash batch, first attempt | Offline/read-only | Warning/timeout | 10-second tool timeout after three hashes; no write/network. Retried in a smaller batch with 60-second ceiling and completed exit 0. |
| Relative-link validation | Offline/read-only | Pass after harness correction | First PowerShell harness mishandled the root status path and emitted argument errors; result discarded. Corrected fail-fast run checked 27 links, 0 broken. |
| `git diff --check` | Offline/read-only | Exit 2 warning | Four status header lines use intentional trailing-double-space Markdown hard breaks, including the pre-existing repository-reference line. No other whitespace error. Git also warned of future LF→CRLF conversion for `.gitignore`/status; no conversion was performed. |
| Final sensitive scan, first attempt | Offline/read-only | Harness failure, retried | `Get-Content -Raw` returned null for zero-byte redirect bodies and the local phase exited 1; partial counts discarded. Byte-safe retry covered all tracked/local evidence and returned 0 for every sensitive pattern. |
| Workflow artifact absence | Offline/read-only | Pass | Step 0.1 audit report and both Step 0.2 pair paths are absent. |

Tracked evidence hashes after implementation:

| File | SHA-256 |
|---|---|
| `.gitignore` | `C605F0005A92A7DCF3AABD8E380F32F670535AD9E234CB81F085D2992C05E28C` |
| `experiments/esselunga/README.md` | `ABBFF2DA978E918D27C6425A7F6AD6B255D3DA0FE49810DF93D5560A6707A8CC` |
| `experiments/esselunga/probe.py` | `F20BD08C1B5D4F368B1B687EABBE48A416432F9C1B5D7EEA7DFD63320CA8A82F` |
| `experiments/esselunga/fixtures/synthetic_catalog.json` | `B592E81A32D5E3CECC2FFAD04448B9A933675DC363243C94188824217E203E4B` |
| `tests/test_esselunga_spike.py` | `15DD6993796A4449527AE151704323C92ABE388FA226ED344704B51B15CB95EB` |
| `docs/research/00-01-esselunga-online-data-spike.md` | `C14A47C7167F385B0307E588F39B13FA448F411FAB1CA038EFF9A6BF156FBEC8` |

The research-report hash above was computed after adding all disclosed local-verification warnings. The local manifest/result hashes are `C708A12276EE125C91FCE5FA1DAD9EC79A07ADEBF44C673D9EA975FE8B5D91D3` and `FBC0C9F0808509C1261E1C58E5FE46D9D45CFE892F6736B8753A779B2187FFDA`.

## Live requests and source evidence

| Field | Value |
|---|---|
| Live run performed | Yes; exactly one gated implementation invocation |
| Manual gate used | `FOOD_MANAGER_RUN_LIVE_ESSELUNGA=1`; removed immediately afterward |
| UTC start/end | `2026-09-07T13:47:50.695742Z` / `2026-09-07T13:48:20.254244Z` |
| Total HTTP requests | 15 of 25; sequential GET only; no retry |
| Hosts and endpoint classes | `spesaonline.esselunga.it`: robots (1), landing/redirect chain (4), static libraries (2), sitemaps (2), FAQ/public page (1), product detail paths (5) |
| Location/service context | None supplied or established; no address/postcode; result price scope `not_applicable` |
| Status/content types | 12×200, 2×301, 1×302; 8 HTML, 2 JavaScript, 2 XML, 1 plain text, 2 redirects without type |
| Cache/replay behavior | Live rows marked `live`; raw bodies local only. Default replay uses tracked synthetic fixture and makes 0 requests. |
| Stop condition encountered | None. No 401/403/429, CAPTCHA/challenge, protected/out-of-host redirect, disallow, abnormal response, or budget exhaustion. |
| Raw retention | `.local/esselunga-step-00-01-01/`, gitignored; report/summary contain hashes/counts only |

Robots was fetched first and disallowed search, state/free-visit, account/auth, order, drive, and `visit` paths. None was requested. The product sitemap supplied 17,868 URL locations but no price. Five samples returned the identical client shell. No current-price scope was demonstrated.

## Deviations and failed attempts

- No scope or requirement change was made.
- The deliberately ungated live command refused with exit 2; this expected result proved the gate and made no network request.
- The two selected static assets were generic Angular/Hammer libraries rather than the first-party application bundle. Because the only live invocation had ended, no rerun/ad hoc fetch was attempted. This discovery limitation is explicit in the report and is part of the negative result.
- Five product-path attempts returned the same shell and no price; this is source evidence, not a parser conversion failure or a reason to widen access.
- The product sitemap was unexpectedly large (4,703,085 bytes, 17,868 locations) but remained below the five-million-byte body ceiling, local, and within a single request.
- Safe redirects are policy-checked twice, yielding 17 policy-decision rows for 14 non-robots HTTP requests; the authoritative request ledger remains exactly 15 rows including robots.
- A read-only multi-file hash command timed out after 10 seconds and partial output. The smaller retry completed; no file/network side effect occurred.
- The first relative-link validator had a PowerShell root-path bug and printed argument errors; its result was discarded. The corrected fail-fast run checked 27 links with 0 broken.
- `git diff --check` reports only the status file's intentional Markdown hard-break spaces (four changed header lines). Git reports future LF-to-CRLF normalization for `.gitignore`/status; neither warning changes bytes or behavior in this handoff.
- The first combined final sensitive scan failed when `Get-Content -Raw` returned null for zero-byte local redirect bodies. Its partial result was discarded; the byte-safe retry inspected all scoped tracked/local files and returned 0 for every sensitive pattern.
- Initial and repeated offline checks passed. There was no dependency installation, test failure, retry, live rerun, challenge, denial, or skipped mandatory check.

## Unresolved risks and limitations

- Engineering/source limitation: the public product URLs were client shells and no live response exercised the positive candidate parser. Audit must verify the negative result and whether the bounded discovery method satisfies the frozen experiment.
- Classification boundary: the live chain included onboarding and historical research recorded a context CAPTCHA, but this run did not establish a current context-only price contract. `NOT_FEASIBLE` is intentionally chosen instead of asserting `BLOCKED_BY_CONTEXT`.
- Discovery limitation: the application bundle was visible in the shell but not selected before the bounded live process ended. No second run is authorized for implementation.
- Unsupported interface risk: any useful client contract may be undocumented, mutable, session/location dependent, or behind robots/access controls.
- Scope/data-quality limitation: 0 current prices means no generic/area/store scope, availability, promotion, field completeness, or assortment quality was demonstrated.
- Legal/commercial limitation: reachability, robots allow, sitemap URLs, private use, and audit success would not establish permission, support, retention/display/redistribution rights, stability, or commercial reuse.
- Privacy/security: no personal data was used; future area context would require the same coarse/non-identifying policy and cannot enter a protected route.
- Future cost/quota: none introduced. Continued private research might require another explicitly authorized cycle/request budget, never a paid bypass.

The independent audit should especially inspect robots matching/ordering, redirect double-policy logging versus request count, live/body hash reconciliation, negative classification, product-shell equality, output-root containment, and all fake stop cases.

## Security, cost, and external actions

| Item | Result |
|---|---|
| Credential/secret scan | 0 credential-like assignments, sensitive header values, private-key markers, or exact-address patterns in tracked Step 0.1 and local evidence |
| Accounts created or terms accepted | None |
| Paid/free-trial services | None |
| Direct monetary cost | EUR 0 |
| External writes/mutations/messages | None; external activity was exactly 15 read-only GET requests to the allowed Esselunga online host |
| Credentials/customer data | None used; no cookie, token, session value, exact address, or postcode supplied or logged |
| Git initialization/commit/push/deploy | None during Step 0.1; existing operator Git repository remains at `db79998`; nothing staged, committed, pushed, or deployed |

No third party was contacted, no account/terms/billing flow was entered, and no data was published.

## Audit handoff

- Audit prompt: `docs/audit/00-01-01-esselunga-online-data-spike-audit.md`
- Current workflow state: `AUDIT_PENDING`
- Source-result implementation claim: `NOT_FEASIBLE`
- Claims requiring particular scrutiny: 15-request reconciliation; robots-first/no-disallow behavior; 2.000148-second minimum; identical five product shells; 0 prices/`not_applicable` scope; conservative classification; network-denied tests; sensitive scans; preserved pre-existing changes.
- Local evidence: `.local/esselunga-step-00-01-01/manifest.json`, `result.json`, and response bodies.
- Expected next action: independent audit; no successor implementation is authorized.

If audit `PASS` confirms this negative source result, the frozen audit routing requires an explicit operator decision because Esselunga is mandatory. The implementation role does not make that decision.

## Addenda

None.
