---
artifact: implementation_summary
framework_version: "1.0"
workflow: "WORKFLOW.md"
step_id: "0.1"
step_name: "Esselunga public online-data feasibility spike"
cycle: "fix-01"
implementation_prompt: "docs/prompt/00-01-02-esselunga-online-data-spike-fix-01.md"
audit_prompt: "docs/audit/00-01-02-esselunga-online-data-spike-fix-01-audit.md"
status: "READY_FOR_AUDIT"
completed_on: "2026-09-08"
code_reference: "db79998f62dd5d255e63ae1457f2e37d66f1bb97 + uncommitted Step 0.1 fix worktree"
source_result: "NOT_FEASIBLE"
direct_cost_eur: "0"
---

# Implementation summary — Step 0.1: Esselunga public online-data feasibility spike, fix-01

## Outcome

Findings A-001 through A-005 were corrected within the frozen fix scope and the implementation is ready for independent fix audit. The re-derived source-result claim is `NOT_FEASIBLE` for the permitted public responses observed on 2026-09-08.

The corrected single live invocation fetched robots first, selected `/ng-app/shell.min.js` as its first static asset, used exactly **25 of 25** authorized sequential GET requests, and terminated on the run-level condition `request_budget_exhausted` after request 25; request 26 was not attempted. The bundle changed the technical detail but not the classification: local inspection found unsupported client contract patterns for product detail, product sets, and search, but the run reproduced no current price and demonstrated no generic, area, service, store, or physical-shelf price scope. The 14 sampled product URLs again returned one common client shell and zero accepted candidates.

All final offline checks passed with socket connection and DNS entry points blocked. Independent fix audit is pending. This summary does not claim a green flag, completion, official support, permission, stability, completeness, or commercial reuse rights.

## Scope delivered

- Corrected static discovery ordering so the first-party application bundle ranks ahead of named generic vendor libraries and `libs/` paths.
- Raised and named the static-asset cap from 2 to 3, raised and named the non-static page cap from 8 to 25, retained the 20-candidate cap, and removed the separate eight-script and one-sitemap slicing limits.
- Added machine-readable discovery caps/counts, requests-used-versus-authorized, actual termination condition, and aggregate/per-request context indicators to manifest version 2.
- Corrected robots group selection with case-insensitive exact/identifying-prefix matching, longest-token selection, and wildcard fallback; substring-colliding groups no longer suppress `*`.
- Documented and tested the query-free transport invariant that makes query-scoped robots rules vacuous in this deliberately query-free probe.
- Captured context indicators from redirect hops and used the aggregate indicators in classification logic.
- Added offline regression coverage against the real captured shell from both cycles and for every corrected or preserved safety path.
- Performed exactly one new live invocation under `.local/esselunga-step-00-01-02/`, inspected the retained application bundle locally, reconciled all evidence, and appended a dated correction to the research report.

No requested fix-cycle item was intentionally omitted. No fixture content changed, no dependency was added, and no production connector, account/location flow, other retailer, application scaffold, audit report, successor prompt, or Step 0.2 artifact was created.

## Finding-correction evidence

| Finding | Implementation status | Evidence |
|---|---|---|
| A-001 | Corrected | `discover_targets()` uses application relevance before URL ordering. The real 6,962-byte shell from both cycles yields `/ng-app/shell.min.js` first and within `STATIC_ASSET_REQUEST_CAP=3`; a fake live run proves the application bundle is transported before vendor libraries. Live manifest request 6 is the 1,843,392-byte bundle, SHA-256 `C6B65AEFBA7D26BDD105711FB3A94C179DEDDD989EA94FAB940FBED5F0118210`. The dated report records what its 175 resource-route literals did and did not establish. |
| A-002 | Corrected | The research addendum states that cycle `00-01-01` dropped the bundle inside its invocation because alphabetical ordering met the two-static cap, with 10 requests unused. README, manifest, report, and this summary disclose static 3, page 25, candidate 20, actual counts, 25/25 use, and `request_budget_exhausted`. Script and sitemap declaration slices were removed rather than left as hidden limits. |
| A-003 | Corrected | `RobotsRules.allows()` chooses the longest case-insensitive exact or identifying `FoodManager` prefix; otherwise it uses `*`. Tests cover exact, proper prefix, longest match, case, fallback, allow ties, and unrelated `food`, `man`, `search`, `personal`, and `research` groups, each preserving wildcard disallow. |
| A-004 | Corrected by explicit invariant | The transport receives `sanitize_url()` output and therefore never emits a query string. README/report disclose that query rules are vacuous for this probe; the test passes a URL containing `state` and `freevisit`, then proves the actual transport/policy URL has no query. The live manifest has 0 query/fragment rows. |
| A-005 | Corrected | Every recorded request URL is inspected even when its body/content type is empty, and body text is inspected for HTML/JSON/text. Aggregate and per-row manifest indicators include `onboarding_route`; offline redirect instrumentation proves it comes from the intermediate hop and the aggregate is included in classification. |

## Requirement evidence

| Requirement | Implementation status | Evidence |
|---|---|---|
| R1 | Implemented and re-evidenced | CLI retains mutually exclusive `--offline`/`--live`; exact gate refusal occurred before transport/output; parser and session reject values outside 1–25; fake request 26 never reaches transport. One fix live invocation used 25 requests. |
| R2 | Implemented and re-evidenced | Live request 1 re-fetched robots. All 27 policy decisions were allowed and every transmitted URL was permitted under the captured rules. Instrumented tests stop once without retry for disallow, 401/403/429, CAPTCHA, protected/out-of-host/missing-location redirect, oversized body, transport error, abnormal HTTP, and budget exhaustion. |
| R3 | Implemented with negative source result | The probe supports every required field and accepts at most 20 candidates. Live discovery retrieved the application bundle, sitemaps, FAQ, and 14 distinct sampled product URLs. The bundle exposed unsupported contract patterns, including a GET detail pattern and POST product-set/search patterns; no POST, authenticated, protected, or disallowed route was used. Zero structured live product mappings or prices were returned. |
| R4 | Preserved | `Candidate` continues to require Esselunga source/URL/key, non-empty name, UTC time, explicit online scope, positive `Decimal`, EUR, and required provenance. Missing, zero, negative, malformed, float, and non-finite prices are rejected; optional fields remain null. |
| R5 | Extended and re-evidenced | Manifest version 2 contains 25 ordered sanitized rows with required metadata plus caps/counts, used/authorized requests, termination, and context indicators. All 25 bodies reconcile by length and SHA-256. It contains no headers, query values, credentials, cookies, tokens, or address data. |
| R6 | Preserved and expanded | The 3,585-byte synthetic fixture is unchanged. Thirty tests and replay are deterministic and network-free under blocked `create_connection`, `socket.connect`, and `getaddrinfo`. Coverage includes original parser/safety cases plus both real shells and A-001/A-003/A-005 regressions. |
| R7 | Corrected additively | [Research report](../research/00-01-esselunga-online-data-spike.md) retains the original text and adds a dated correction with hashes, method, every cap, 25/25 use, termination, ledger, bundle findings, fields/scope, failures, risks, cost, and classification. |
| R8 | Re-derived | Zero live prices means neither positive classification applies. `onboarding_route` without `price_after_context` or a current context stop does not establish `BLOCKED_BY_CONTEXT`; `NOT_FEASIBLE` is selected for the permitted responses observed. Exactly one vocabulary value appears in result, report, summary, and status claim. |
| R9 | Implemented | This summary follows the repository template, workflow is handed to `AUDIT_PENDING`, direct cost/external actions are recorded, and implementation stops without self-audit, a green flag, Step 0.2 work, or successor artifacts. |

## Acceptance-criterion evidence

| Criterion | Implementation status | Evidence |
|---|---|---|
| AC1 | Re-evidenced | Final outer socket-block run: `SOCKET_ATTEMPTS=0`, `TESTS_RUN=30`, `TESTS_SUCCESSFUL=True`, replay requests 0, offline CLI exit 0. |
| AC2 | Re-evidenced | Gate exit 2/root absent; 25-call fake rejects call 26; concurrency is 1; live minimum start delta 2.000216 s; robots first; all declared stop cases halt once without retry. |
| AC3 | Re-evidenced | Manifest/report/summary agree on 25 requests, UTC window, 22×200/2×301/1×302, content/path classes, hashes, live cache state, budget termination, 0 candidates, and `onboarding_route`. All sensitive scans are zero. |
| AC4 | Re-evidenced; no live candidate | Contract/parser tests enforce stable identity, name, positive Decimal EUR, UTC, scope, and provenance. Live mappings/candidates were zero; absence was not converted into price zero or availability. |
| AC5 | Re-derived | `NOT_FEASIBLE` follows the fixed definitions for zero reproduced prices and no proven context-only current price. The bundle findings and unvalidated internal patterns are disclosed as limitations rather than used to upgrade the result. |
| AC6 | Re-evidenced | Thirty tests cover ordinary, promotion, unavailable, missing/malformed/locale/zero/negative/float/non-finite price, duplicate, pagination, schema drift, 20-candidate cap, robots disallow/matching, request 26, redirects, 401/403/429, CAPTCHA, abnormal/oversized/transport failures, ordering, manifest, and context indicators. |
| AC7 | Re-evidenced | Standard library only; no account, credential, paid/free-trial service, billing, proxy, solver, browser automation, app reverse engineering, publication, deployment, external mutation, repository initialization, stage, commit, or push. Direct cost EUR 0. |
| AC8 | Implemented | Fix changes are confined to the authorized probe, README, tests, additive research section, this summary, and current status. Original prompts/summary/audit report and `.local/esselunga-step-00-01-01/` retain their start hashes. No fix audit report or successor exists. |

## Files changed

### Fix-cycle implementation

- [probe.py](../../experiments/esselunga/probe.py) — discovery ranking/caps, robots selection, context capture, manifest/result fields; parser `esselunga-spike/0.1.1`, manifest version 2.
- [README.md](../../experiments/esselunga/README.md) — explicit caps, robots matching, query-free invariant, and cycle `00-01-02` live command.
- [test_esselunga_spike.py](../../tests/test_esselunga_spike.py) — 30 deterministic socket-denied tests, including both real captured shells.
- [Research report](../research/00-01-esselunga-online-data-spike.md) — dated additive fix-cycle correction; original cycle text remains intact.
- This fix implementation summary.
- `IMPLEMENTATION_STATUS.md` — current cycle state/result/next-action fields only.

The existing synthetic fixture and `.gitignore` were inspected but not changed in this fix cycle.

### Local gitignored evidence

- `.local/esselunga-step-00-01-02/manifest.json`, `result.json`, and 25 response bodies.
- `.local/esselunga-step-00-01-01/` remained intact: 17 start/end file hashes compared with zero mismatches.
- Python bytecode/cache created by compilation/tests remains gitignored.

### Pre-existing unrelated/prior-cycle worktree state preserved

At fix start, `.gitignore` and `IMPLEMENTATION_STATUS.md` were already modified relative to HEAD; the governance fix audit report, initial audit report, fix prompt pair, initial research/summary, probe/README/fixture, and tests were already untracked. Those artifacts and their prior-cycle content were preserved except for the paths explicitly authorized for this fix. The operator-created repository remains on `main` at HEAD `db79998`, tracking `origin/main`.

No staging, commit, reset, checkout, restore, branch/ref change, fetch, pull, push, or deployment was performed.

## Design and contract decisions

- Static ranking is deterministic: non-vendor/non-library scripts first, then known vendor and `libs/` scripts, then URL as tie-breaker. The real shell's application bundle ranks first instead of seventh.
- Static requests cap at 3, up from 2. Non-static page selections cap at 25, up from 8, but the invocation-wide ceiling always wins. Accepted candidates remain capped at 20. There is no separate script-reference or sitemap-declaration slice.
- Discovery-count evidence records 3 static requests, 17 page requests, 0 candidates, 8 skipped duplicate/reintroduced static targets, 0 skipped page targets, and 17,852 targets remaining when the request budget ended.
- Reaching the invocation ceiling records `request_budget_exhausted` as both run termination and stop reason after successful request 25. No transport for request 26 occurs.
- Robots specific groups require a case-insensitive exact product token or an identifying proper prefix beginning with `FoodManager`; the longest matching token wins. This preserves useful product-name prefixes without letting generic lexical fragments suppress wildcard policy.
- Query values are removed before both policy logging and transport. This avoids retaining/sending query state and makes query-specific rules deliberately inapplicable; a future query-capable connector would need pre-sanitization robots evaluation and a new audited design.
- Request records own their context indicators; aggregate indicators are derived from every row, including empty redirect bodies, and drive the conservative context classifier.
- The bundle was retained and analyzed locally only. Client route literals remain undocumented/unsupported. POST catalog/search routes were outside this GET/HEAD-only fix budget, and authenticated/protected routes remained out of scope.
- `NOT_FEASIBLE` means only that this bounded permitted response set produced no reproducible current price. It does not mean Esselunga has no prices or that the unvalidated GET detail pattern cannot produce one in another authorized experiment.

## Verification evidence

| Command/check | Mode | Result | Exact output/evidence summary |
|---|---|---|---|
| `Get-FileHash` for all four prompts | Offline/read-only | Pass | Original implementation `4EF84F9D…49EC7`; original audit `720DD63F…A0D0D`; fix implementation `EBAED95C…306C3`; fix audit `0704379D…94B70`, exact before substantive work and after implementation. |
| `& 'C:\Users\andrea.vitobello\miniconda3\python.exe' --version` | Offline | Pass | `Python 3.13.13`; the Microsoft Store `python` alias was not used. |
| `& $python -m compileall -q experiments tests` | Offline | Pass after correction | Final exit 0/no output. First edited run found `IndentationError` at test line 112; fixed before live access. |
| `& $python -m unittest discover -s tests -p 'test_esselunga_spike.py' -v` | Offline/socket-denied | Pass | Final: `Ran 30 tests in 8.448s`, `OK`. Pre-live: 30 in 8.367s; immediate post-live: 30 in 8.453s. |
| `& $python experiments/esselunga/probe.py --help` | Offline | Pass | Exit 0; exclusive modes, exact gate, 1–25 ceiling, output-root option shown. |
| `& $python experiments/esselunga/probe.py --offline` | Offline | Pass | Exit 0; 2 pages, 1 pagination link, 4 accepted, 6 rejected, 0 requests; fixture hash reproduced; parser `0.1.1`. |
| Outer three-entry-point socket-block harness | Offline | Pass after harness correction | `SOCKET_ATTEMPTS=0`, 30 tests successful, replay requests 0, offline exit 0, ungated exit 2/root absent. First harness had a command-line quoting `SyntaxError`; corrected run above is authoritative. |
| Ungated live CLI | Safety check | Expected refusal | Exit 2, `live mode refused`, root absent, 0 HTTP requests. An earlier wrapper returned only its precondition line; the exact retry is authoritative. |
| Single gated live CLI | Live/read-only | Completed safely | Exit 0; one invocation; 25 GETs; robots first; 0 candidates; `NOT_FEASIBLE`; gate removed. No live retry/rerun. |
| Manifest/body reconciliation | Offline/local | Pass | 25 ledger rows, 25 bodies, 0 file-count/byte/hash mismatches; 27 allowed policy decisions; 0 query, non-GET, or foreign-host rows. |
| Pacing reconciliation | Offline/local | Pass | Adjacent request-start deltas min 2.000216 s, max 9.430944 s; concurrency 1. |
| Bundle inspection | Offline/local | Completed | 175 `/commerce/resources/` literals: 68 non-`auth`, 107 `auth`; GET detail plus POST product-set/search patterns found; no price payload parsed and no extra request made. |
| Product/sitemap comparison | Offline/local | Completed | Sitemap 4,701,624 bytes, 17,862 locations/17,860 product IDs. Fourteen product bodies share one 6,962-byte hash; 0 current-price mappings. Identifier uniqueness is not generalized. |
| Sensitive-content scan | Offline/read-only | Pass | Final scan: 35 repository files + 44 local files; 0 credential assignment, sensitive header value, private-key, exact-address, or high-entropy-token matches in either scope; 0 tracked `.body` files; live gate absent. |
| `git check-ignore -v .local/esselunga-step-00-01-02/manifest.json` | Offline/read-only | Pass | `.gitignore:3:.local/`. |
| Frozen/prior evidence integrity | Offline/read-only | Pass | All six frozen/prior artifact hashes match; all 17 files under `.local/esselunga-step-00-01-01/` match the implementation-start map; 0 missing/extra/hash mismatches. |
| Link/placeholder/artifact check | Offline/read-only | Pass | Final check: 31 relative links across research, summary, and status; 0 broken; placeholder search exit 1/no matches; fix audit report absent; no Step 0.2 prompt/audit artifact. |
| `git status --short --untracked-files=all` / staged diff / HEAD | Offline/read-only | Recorded | Expected pre-existing plus fix-cycle dirty files; nothing staged; `main...origin/main`; HEAD `db79998f62dd5d255e63ae1457f2e37d66f1bb97`. |
| `git diff --check` | Offline/read-only | Exit 2 warning | Only five intentional Markdown trailing-double-space hard breaks in the current status header. Git also warns that `.gitignore`/status will be converted LF→CRLF if Git later touches them; no conversion was run. |
| Read-only helper attempts | Offline/read-only | Retried | Two PowerShell helpers used invalid empty-pipeline syntax; one used unsupported PowerShell 5 `??`; a large hash display returned partial formatted output. All partial results were discarded and compatible compact checks completed. No write/network effect. |

The exact mandatory interpreter/verification and single live commands were:

```powershell
$python = 'C:\Users\andrea.vitobello\miniconda3\python.exe'
& $python --version
& $python -m compileall -q experiments tests
& $python -m unittest discover -s tests -p 'test_esselunga_spike.py' -v
& $python experiments/esselunga/probe.py --help
& $python experiments/esselunga/probe.py --offline

# Executed exactly once; not authorized to rerun.
$env:FOOD_MANAGER_RUN_LIVE_ESSELUNGA = '1'
try {
    & $python experiments/esselunga/probe.py --live --max-requests 25 --output-root .local/esselunga-step-00-01-02
} finally {
    Remove-Item Env:FOOD_MANAGER_RUN_LIVE_ESSELUNGA -ErrorAction SilentlyContinue
}

git status
git status --short --untracked-files=all
git status --branch --short
git diff --cached --name-only
git diff --check
```

Prompt hashes were reproduced with `Get-FileHash -LiteralPath <each-of-the-four-prompt-paths> -Algorithm SHA256`. The exact final sensitive scan used repository paths from `rg --files -g '!*.pyc' -g '!__pycache__/**'`, every file recursively under both cycle evidence roots, byte-safe `[IO.File]::ReadAllText`, and `[regex]::Matches` for these five expressions:

```text
credential_assignment: (?im)\b(password|passwd|api[_-]?key|access[_-]?token|refresh[_-]?token|client[_-]?secret)\b\s*[:=]\s*["'][^"'\r\n]{1,200}["']
sensitive_header_value: (?im)\b(cookie|set-cookie|authorization|x-csrf-token)\b\s*[:=]\s*["'][^"'\r\n]{1,200}["']
private_key_marker: -----BEGIN [A-Z ]*PRIVATE KEY-----
exact_street_address: (?im)\b(via|viale|piazza|corso)\s+[\p{L}][\p{L}' .-]{2,80}\s*,?\s+\d{1,4}\b
high_entropy_token_assignment: (?im)\b(token|sessionid)\b\s*[:=]\s*["'][A-Za-z0-9+/_=-]{20,}["']
```

Match counts were 0 for all five expressions in the 35-file repository scope and 0 for all five in the 44-file local-evidence scope.

### Frozen and tracked evidence hashes

| File | SHA-256 |
|---|---|
| Original implementation prompt | `4EF84F9DF1CC2DE5467AB7E63ED41CD25183BA42406AFF4805ED429F0C549EC7` |
| Original audit prompt | `720DD63FE29C2C24D13BC339A724A19B51E2C283B88B13FB71071E3D2B8A0D0D` |
| Fix implementation prompt | `EBAED95C2E1AD0B0ED2B907AD884F44B21C6773BDA77403310FFC61A632306C3` |
| Fix audit prompt | `0704379DF9FCA78A2A9EE74C56BBF040D3C05C505F1A15797E5789270D194B70` |
| `.gitignore` (unchanged in fix) | `C605F0005A92A7DCF3AABD8E380F32F670535AD9E234CB81F085D2992C05E28C` |
| `experiments/esselunga/README.md` | `1A2A5D090EAF5BC1DB614B3F3DC55B4FC5E73924FADC53CA0E50E166CEB33B8D` |
| `experiments/esselunga/probe.py` | `67F066E937457D42A2A7877FBF57BD0E68175D44A515D6B23D14E7D7548AA3A6` |
| `experiments/esselunga/fixtures/synthetic_catalog.json` (unchanged) | `B592E81A32D5E3CECC2FFAD04448B9A933675DC363243C94188824217E203E4B` |
| `tests/test_esselunga_spike.py` | `45BC5A269547D958B0C5446FBDFED2A014FF6E6900445B4236368791F0EB4BBD` |
| `docs/research/00-01-esselunga-online-data-spike.md` | `E5287168FB68D84C062C8191BDAE113E12C83583A27798886D7E83528B650E8F` |
| Initial summary (unchanged) | `ED4CA393BBBC55845AF4420FA2E8E2B1FBA08798179EC404E5852982AB28C60E` |
| Initial audit report (unchanged) | `1B1042E3C808E29CDA37F8ACB4B79504D35C72406E96A9954D25CC17297D1712` |
| Fix manifest | `FF96D1328B53A871C4BB124222221CC53CD60F2D7CEAB6DF544F6991F0C8B3B4` |
| Fix result | `587BDFB4252C8517E1D940628BA76270D9B357D8B23BE3813E3FF3E1FB9E8B15` |

Every local response file is represented by its exact byte count and SHA-256 in the full ledger below.

## Live requests and source evidence

| Field | Value |
|---|---|
| Live run performed | Yes; exactly one fix implementation invocation |
| Manual gate used | `FOOD_MANAGER_RUN_LIVE_ESSELUNGA=1`; removed in `finally` after the invocation |
| UTC start/end | `2026-09-08T08:07:44.019264Z` / `2026-09-08T08:08:40.693266Z` |
| Total HTTP requests | **25 used / 25 authorized**; sequential GET only; no retry; request 26 impossible/not attempted |
| Internal discovery caps | Static assets 3; non-static pages 25 subordinate to total budget; accepted candidates 20; no separate script/sitemap slice |
| Actual discovery counts | 3 static, 17 page, 0 candidate; 8 skipped static references, 0 skipped pages, 17,852 queue targets remaining |
| Termination condition | **`request_budget_exhausted`** after successful request 25 |
| Hosts and endpoint classes | `spesaonline.esselunga.it`: robots 1, landing 4, static 3, sitemap 2, public FAQ 1, product detail 14 |
| Location/service context | None supplied or established; no address/postcode/session; result scope `not_applicable` |
| Status/content types | 22×200, 2×301, 1×302; 17 HTML, 3 JavaScript, 2 XML, 1 plain text, 2 without type |
| Context indicators | `onboarding_route`, captured from redirect-chain request URL/body; no `price_after_context` |
| Cache/replay behavior | Live rows `live`; raw bodies local only; default replay synthetic and 0 requests |
| Stop condition encountered | Run-level budget exhaustion only; no denial/challenge/protected redirect/disallow/abnormal response |
| Raw retention | `.local/esselunga-step-00-01-02/`, gitignored; no raw response tracked or copied here |

### Full request ledger

All timestamps are on 2026-09-08 UTC; every method was GET, every cache status was `live`, and every per-row stop reason was null. The budget stop is a run-level termination recorded after row 25.

| # | UTC | Class / sanitized path | HTTP / content | Bytes | Redirect | Payload SHA-256 |
|---:|---|---|---|---:|---|---|
| 1 | `08:07:44.019397Z` | robots `/robots.txt` | 200 `text/plain` | 472 | none | `C6375A5F34890301E26532A907FF3C7EBC04D3A944B6C6ACF31714636AF89643` |
| 2 | `08:07:46.019822Z` | landing `/` | 301 none | 0 | same-host safe | `E3B0C44298FC1C149AFBF4C8996FB92427AE41E4649B934CA495991B7852B855` |
| 3 | `08:07:48.020244Z` | landing `/commerce/` | 302 `text/html` | 309 | same-host safe | `C81D884686C69542DD565F9A141D30B7EFDB1F3755DF016602A7293DD7A07AD7` |
| 4 | `08:07:50.020614Z` | landing `/commerce/nav/onboarding` | 301 none | 0 | same-host safe | `E3B0C44298FC1C149AFBF4C8996FB92427AE41E4649B934CA495991B7852B855` |
| 5 | `08:07:52.020893Z` | landing `/commerce/nav/supermercato` | 200 `text/html` | 6,962 | none | `E30BDAA3B9E12A5C357318802D904981A479814086A8243A63263854657B96D0` |
| 6 | `08:07:54.021495Z` | static `/ng-app/shell.min.js` | 200 `application/javascript` | 1,843,392 | none | `C6B65AEFBA7D26BDD105711FB3A94C179DEDDD989EA94FAB940FBED5F0118210` |
| 7 | `08:07:57.090509Z` | static `/ng-app/libs/angular-1.8.2.min.js` | 200 `application/javascript` | 571,658 | none | `882AD9FAD42654A58E101653E0745A9079D4B282A95ED374CD8ADD17E8729101` |
| 8 | `08:07:59.091098Z` | static `/ng-app/libs/hammer.min.js` | 200 `application/javascript` | 32,513 | none | `B813C3F73614B8069C31585D9220489DAB85738CCBD07D54F2CAFF355171DCE5` |
| 9 | `08:08:01.091700Z` | sitemap `/sitemap_index.xml` | 200 `application/xml` | 516 | none | `C14838DBFCC6CAB8F2B82A99E1BAAD53CD6CFB66297C067BBE279B2D9ED8DA11` |
| 10 | `08:08:03.092836Z` | public `/commerce/nav/supermercato/customer-faq` | 200 `text/html` | 6,962 | none | `E30BDAA3B9E12A5C357318802D904981A479814086A8243A63263854657B96D0` |
| 11 | `08:08:05.093415Z` | sitemap `/sitemap_product.xml` | 200 `application/xml` | 4,701,624 | none | `93D4CD5653BA2621159332299717ECA32FF3BA1D22CFDB2F0EA1E84CBBCE83A8` |
| 12 | `08:08:14.524359Z` | product `/prodotto/101004/…` | 200 `text/html` | 6,962 | none | `E30BDAA3B9E12A5C357318802D904981A479814086A8243A63263854657B96D0` |
| 13 | `08:08:16.524846Z` | product `/prodotto/101007/…` | 200 `text/html` | 6,962 | none | `E30BDAA3B9E12A5C357318802D904981A479814086A8243A63263854657B96D0` |
| 14 | `08:08:18.525089Z` | product `/prodotto/101008/…` | 200 `text/html` | 6,962 | none | `E30BDAA3B9E12A5C357318802D904981A479814086A8243A63263854657B96D0` |
| 15 | `08:08:20.525512Z` | product `/prodotto/101009/…` | 200 `text/html` | 6,962 | none | `E30BDAA3B9E12A5C357318802D904981A479814086A8243A63263854657B96D0` |
| 16 | `08:08:22.527129Z` | product `/prodotto/101010/…` | 200 `text/html` | 6,962 | none | `E30BDAA3B9E12A5C357318802D904981A479814086A8243A63263854657B96D0` |
| 17 | `08:08:24.527345Z` | product `/prodotto/101012/…` | 200 `text/html` | 6,962 | none | `E30BDAA3B9E12A5C357318802D904981A479814086A8243A63263854657B96D0` |
| 18 | `08:08:26.529131Z` | product `/prodotto/101014/…` | 200 `text/html` | 6,962 | none | `E30BDAA3B9E12A5C357318802D904981A479814086A8243A63263854657B96D0` |
| 19 | `08:08:28.529576Z` | product `/prodotto/101019/…` | 200 `text/html` | 6,962 | none | `E30BDAA3B9E12A5C357318802D904981A479814086A8243A63263854657B96D0` |
| 20 | `08:08:30.529920Z` | product `/prodotto/101020/…` | 200 `text/html` | 6,962 | none | `E30BDAA3B9E12A5C357318802D904981A479814086A8243A63263854657B96D0` |
| 21 | `08:08:32.530562Z` | product `/prodotto/101021/…` | 200 `text/html` | 6,962 | none | `E30BDAA3B9E12A5C357318802D904981A479814086A8243A63263854657B96D0` |
| 22 | `08:08:34.531254Z` | product `/prodotto/101026/…` | 200 `text/html` | 6,962 | none | `E30BDAA3B9E12A5C357318802D904981A479814086A8243A63263854657B96D0` |
| 23 | `08:08:36.531900Z` | product `/prodotto/101029/…` | 200 `text/html` | 6,962 | none | `E30BDAA3B9E12A5C357318802D904981A479814086A8243A63263854657B96D0` |
| 24 | `08:08:38.532691Z` | product `/prodotto/101033/…` | 200 `text/html` | 6,962 | none | `E30BDAA3B9E12A5C357318802D904981A479814086A8243A63263854657B96D0` |
| 25 | `08:08:40.533097Z` | product `/prodotto/101035/…` | 200 `text/html` | 6,962 | none | `E30BDAA3B9E12A5C357318802D904981A479814086A8243A63263854657B96D0` |

## Deviations and failed attempts

- No frozen requirement, request ceiling, access method, host, or cost limit was widened. The page cap was raised inside the same total budget; 14 product URLs were sampled because those were the remaining discovered targets before request 25.
- The bundle exposed a GET product-detail contract pattern, but local literal inspection identified it only after the live invocation had exhausted its 25-request budget. It was not requested, and no second live invocation/ad hoc request was made. POST product-set/search contracts were not authorized and were not invoked.
- Eight static targets were skipped because generic scripts were reintroduced by later copies of the same client shell after the three-static cap was reached. This was recorded; it did not exclude the application bundle, which was selected first.
- The product sitemap was 4,701,624 bytes, below the five-million-byte response ceiling, and remained local. It contained 17,862 locations at this observation; no catalog completeness or identifier uniqueness is claimed.
- The expected ungated refusal was intentionally run twice only because the first wrapper returned incomplete console output. Both checks left the output root absent; the authoritative second check explicitly exited 2 before transport.
- The first edited compile found a test indentation error; no live access had begun. It was fixed and the full pre-live suite passed before the only gated invocation.
- Two PowerShell read-only helpers failed parsing on an empty pipeline element; a compact ledger helper used unsupported `??`; the first outer socket-block command had quoting-related `SyntaxError`; and one formatted multi-file hash display returned partial output. Their results were discarded and corrected helpers completed. None wrote files or accessed the network.
- `git diff`/status emits Windows LF→CRLF future-normalization warnings for pre-existing modified text files; no normalization command was run.
- There was no dependency installation, live retry/rerun, skipped mandatory check, challenge, denial, account, credential, external mutation, cost, or unpublished failure.

## Unresolved risks and limitations

- Engineering/source limitation: the app bundle confirms an unsupported GET detail pattern and POST catalog/search contracts, but this cycle did not reproduce their response contracts or any current price. The audit must judge the bounded method and disclosed remaining evidence, not infer a positive path.
- Classification limitation: `NOT_FEASIBLE` is scoped to observed permitted responses. The unrequested GET detail pattern is material residual uncertainty and is stated explicitly; it is not treated as a reproduced price or context dependency.
- Context limitation: `onboarding_route` is now recorded, but without `price_after_context` or a current protected stop it does not prove that useful prices require context. The historical CAPTCHA remains a hard boundary and was not revisited.
- Discovery/source risk: the bundle, sitemap, route names, redirects, and robots policy are mutable and undocumented. Reaching them does not establish support or permission.
- Scope/data-quality limitation: zero prices means no price scope, availability, promotion, package/brand field coverage, freshness behavior, pagination, or assortment completeness was demonstrated.
- Access/legal/commercial limitation: robots allow, private research, and a future audit result do not establish access, retention, display, redistribution, image, database, or commercialization rights.
- Privacy/security: no personal/customer data was used; any future area context must remain coarse, non-identifying, explicitly authorized, and outside protected routes.
- Future cost/quota: none introduced. Any further live work requires a new frozen authorization and budget; paid access/bypass remains prohibited.

## Security, cost, and external actions

| Item | Result |
|---|---|
| Credential/secret scan | Final 35-file repository scope and 44-file local-evidence scope: zero credential assignments, sensitive header values, private-key markers, exact street addresses, or high-entropy token assignments; zero tracked `.body` files |
| Accounts created or terms accepted | None |
| Credentials/cookies/customer data used | None; no token, session value, exact address, or postcode supplied or logged |
| Paid/free-trial services | None; no billing details, provider account, proxy, or CAPTCHA service |
| Dependencies | Python standard library only; no installation or lock/declaration change |
| Direct monetary cost | EUR 0 |
| External requests | Exactly 25 GETs to `spesaonline.esselunga.it` in one gated invocation; 0 other network requests |
| External writes/mutations/messages | None; no POST, retailer state change/contact, account action, or third-party message |
| Git initialization/commit/push/deploy | None; existing operator repository at `db79998`; nothing staged, committed, pushed, published, or deployed |

## Audit handoff

- Audit prompt: `docs/audit/00-01-02-esselunga-online-data-spike-fix-01-audit.md`
- Current workflow state: `AUDIT_PENDING`
- Source-result implementation claim: `NOT_FEASIBLE`
- Claims requiring particular scrutiny: bundle-first selection in both shells and live row 6; robots exact/prefix/collision behavior; query-free invariant; redirect-hop context indicators; 25/25 budget termination; all 25 hash/byte reconciliations; 14 identical product shells; bundle route-literal analysis; zero prices/`not_applicable` scope; frozen/prior-evidence integrity; final sensitive scan and worktree boundary.
- Local evidence: `.local/esselunga-step-00-01-01/` (preserved) and `.local/esselunga-step-00-01-02/` (new fix evidence).
- Expected next action: independent fix audit only; no successor implementation or operator decision is authorized.

The independent auditor must choose both workflow verdict and source result separately. This implementation does not mark Step 0.1 complete or grant a green flag.

## Addenda

### 2026-09-08 — final verification retries

- One execution-wrapper attempt rejected an explicit Windows working-directory argument as invalid before starting the repository command; retrying from the already-correct session directory succeeded.
- One compact sensitive-data helper used an invalid reversed character range in an added coordinate regex after the first four categories returned zero. Its partial result was discarded; the authoritative documented five-expression scan was rerun and returned the recorded 35/44-file zero-match result.
- One link-check helper rejected the empty relative parent returned for root-level `IMPLEMENTATION_STATUS.md`; retrying with `.` as that artifact's base produced the recorded 31-link, zero-broken result.

These verifier-only failures caused no file write beyond this disclosure and no network request.
