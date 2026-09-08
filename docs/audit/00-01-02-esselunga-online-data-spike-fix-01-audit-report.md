---
artifact: audit_report
framework_version: "1.0"
workflow: "WORKFLOW.md"
step_id: "0.1"
step_name: "Esselunga public online-data feasibility spike"
cycle: "fix-01"
audit_prompt: "docs/audit/00-01-02-esselunga-online-data-spike-fix-01-audit.md"
implementation_prompt: "docs/prompt/00-01-02-esselunga-online-data-spike-fix-01.md"
implementation_summary: "docs/summary/00-01-02-esselunga-online-data-spike-fix-01.md"
audited_on: "2026-09-08"
verdict: "PASS"
source_result: "NOT_FEASIBLE"
auditor_code_reference: "db79998f62dd5d255e63ae1457f2e37d66f1bb97 + uncommitted Step 0.1 fix worktree"
direct_cost_eur: "0"
---

# Audit report — Step 0.1: Esselunga public online-data feasibility spike, cycle fix-01

## Verdict

**`PASS`.** Findings A-001 through A-005 are genuinely closed, not cosmetically. I reproduced the corrected discovery ordering against the real captured shell from **both** cycles: `/ng-app/shell.min.js` now ranks **1 of 7** static assets and is fetched within the disclosed cap of 3, where the previous `(priority, url)` ordering ranked it **7 of 7** and dropped it under the old cap of 2. The live manifest shows the bundle was actually retrieved as request 6 (1,843,392 B, SHA-256 `C6B65AEF…0118210`), and the run used **25 of 25** authorized requests, terminating on `request_budget_exhausted`. All 25 ledger rows reconcile byte-for-byte and hash-for-hash against the retained bodies with zero mismatches. R1–R9 and AC1–AC8 all pass. Two `MINOR` and three `NOTE` findings remain; none is blocking or major.

The source-result classification is **`NOT_FEASIBLE`**, which I derived independently from the four fixed definitions before re-reading the implementation's conclusion. This is a workflow green flag for a correctly executed experiment, **not** a finding that Esselunga data is unusable in principle, and not a permission, support, stability, or reuse claim. Because Esselunga is mandatory, Step 0.2 stays `GATED` pending an explicit operator decision.

## Scope and inputs audited

Paired artifacts: [fix implementation prompt](../prompt/00-01-02-esselunga-online-data-spike-fix-01.md), [fix audit prompt](00-01-02-esselunga-online-data-spike-fix-01-audit.md), [fix implementation summary](../summary/00-01-02-esselunga-online-data-spike-fix-01.md), [research report](../research/00-01-esselunga-online-data-spike.md). Prior cycle: [original implementation prompt](../prompt/00-01-01-esselunga-online-data-spike.md), [original audit prompt](00-01-01-esselunga-online-data-spike-audit.md), [original summary](../summary/00-01-01-esselunga-online-data-spike.md), [failed audit report](00-01-01-esselunga-online-data-spike-audit-report.md). Audited source: [probe.py](../../experiments/esselunga/probe.py), [README.md](../../experiments/esselunga/README.md), [test_esselunga_spike.py](../../tests/test_esselunga_spike.py).

All four prompt hashes recomputed and matched exactly against the values recorded at implementation start:

| Artifact | SHA-256 | Result |
|---|---|---|
| `docs/prompt/00-01-01-esselunga-online-data-spike.md` | `4EF84F9DF1CC2DE5467AB7E63ED41CD25183BA42406AFF4805ED429F0C549EC7` | matches |
| `docs/audit/00-01-01-esselunga-online-data-spike-audit.md` | `720DD63FE29C2C24D13BC339A724A19B51E2C283B88B13FB71071E3D2B8A0D0D` | matches |
| `docs/prompt/00-01-02-esselunga-online-data-spike-fix-01.md` | `EBAED95C2E1AD0B0ED2B907AD884F44B21C6773BDA77403310FFC61A632306C3` | matches |
| `docs/audit/00-01-02-esselunga-online-data-spike-fix-01-audit.md` | `0704379DF9FCA78A2A9EE74C56BBF040D3C05C505F1A15797E5789270D194B70` | matches |

No frozen prompt was silently changed. Tracked artifact hashes independently recomputed and matched the fix summary's table: `probe.py` `67F066E9…8AA3A6`, `test_esselunga_spike.py` `45BC5A26…0EB4BBD`, `README.md` `1A2A5D09…B33B8D`, fixture `B592E81A…203E4B` (unchanged), research report `E5287168…650E8F`, original summary `ED4CA393…B28C60E` (unchanged), original audit report `1B1042E3…7D1712` (unchanged).

Read completely: `AGENTS.md`, `WORKFLOW.md`, `IMPLEMENTATION_PLAN.md`, `IMPLEMENTATION_STATUS.md`, both cycles' implementation prompts, both audit prompts, both implementation summaries, the failed audit report, the research report including its dated correction, `experiments/esselunga/probe.py` (1,377 lines), `experiments/esselunga/README.md`, `tests/test_esselunga_spike.py` (673 lines), the synthetic fixture, `.gitignore`, and both local evidence roots (`.local/esselunga-step-00-01-01/`, 18 files; `.local/esselunga-step-00-01-02/`, 27 files).

Preconditions confirmed: status said `AUDIT_PENDING` and linked the fix prompt, fix summary, and this audit prompt; no fix audit report existed; nothing was staged or committed; the repository remains on `main` at `db79998`, tracking `origin/main`. I set the status to `AUDIT_IN_PROGRESS` before substantive audit work.

**Environment note:** the `python` command in the mandatory verification block does not resolve on this machine — it is the Microsoft Store alias stub and exits 49. I used `C:\Users\andrea.vitobello\miniconda3\python.exe` (Python 3.13.13), the same interpreter the implementation disclosed and the one matching the `cpython-313` bytecode in the worktree. Every mandatory command was executed under that interpreter.

## Requirement and acceptance results

| ID | Result | Independent evidence | Notes |
|---|---|---|---|
| R1 | `PASS` | Ungated `main(["--live",…])` exits 2 with `live mode refused` and **does not create the output root**; direct `run_live()` refuses identically. The gate rejects `"0"`, `""`, `"true"`, `"2"`, `"1 "` — only exact `"1"` passes. `ProbeSession` rejects `max_requests` 0/-1/26/1000; the CLI type rejects `26`,`0`,`-3`,`abc`,`1e3`. One live invocation in the fix cycle. | Refusal precedes transport construction and filesystem writes in both `main()` and `run_live()`. |
| R2 | `PASS` | Robots is request 1 in the live ledger. With an instrumented fake transport, each of `http_401/403/429`, `abnormal_http_500`, `captcha_validation`, `human_verification`, `protected_redirect`, `redirect_outside_allowed_hosts`, `abnormal_redirect`, `response_too_large`, `transport_error` stops **once** with exactly 1 transport call; `robots_disallow` stops with **0** transport calls. After a stop, 5 further `fetch()` calls produced no additional transport call. | Re-evaluating **both** cycles' requests against the robots body captured in that same cycle: 14 and 24 non-robots URLs respectively, **0 disallowed-but-requested**. |
| R3 | `PASS` | Live discovery retrieved the bundle, 2 sitemaps, the FAQ, and 14 distinct `/prodotto/` URLs. Independent inspection of the retained bundle confirms `/commerce/resources/displayable/detail/code/` (GET detail), `/commerce/resources/displayable/productset{,/billboard,/count}`, and `/commerce/resources/search/facet` exist as client literals. **None of these was requested**: no manifest row is a `/commerce/resources/` path. | 0 accepted candidates. No protected, authenticated, POST, or disallowed dependency was introduced while chasing the bundle. |
| R4 | `PASS` | 27 hostile price inputs all rejected (`None`, `""`, `0`, `0,00`, `-1,00`, `gratis`, `n/a`, `EUR`, `--3`, `1.25` float, NaN/Inf, `Decimal("NaN")`, `Decimal("0")`, `True`/`False`, `[]`, `{}`, `1e5`, …). 11 valid Italian/international forms parse exactly and always return `Decimal`, never `float`. 14 `Candidate` variants rejected, including `not_applicable`/`in_store` scope, `USD`/`eur`, blank name/ID, naive datetime, zero/negative/float price, http/foreign URL, and incomplete provenance. | Provenance is required for 7 fields; a complete valid candidate is accepted and optional fields default to `null`, never 0. |
| R5 | `PASS` | All 25 rows: byte count and SHA-256 recomputed against the stored body — **0 mismatches**, 25 rows to 25 body files. No row has a query or fragment; all `https`, all `spesaonline.esselunga.it`, all `GET`, all `cache_status: live`. Manifest v2 adds `requests_used`, `requests_authorized`, `termination_condition`, `discovery_caps`, `discovery_counts`, and per-row plus aggregate `context_indicators`. | 7-pattern secret/PII scan returned 0 across 36 repo-scope files and 44 local files. |
| R6 | `PASS` | With `socket.socket.connect`, `socket.create_connection`, and `socket.getaddrinfo` all denied by my own outer harness: **30/30 tests pass, `SOCKET_ATTEMPTS: 0`**, replay 0 requests, offline CLI exit 0. Fixture is 3,585 B of clearly synthetic `_synthetic/` records, unchanged this cycle. | The suite carries its own `OfflineSocketGuard` denying the same three entry points; no raw payload is tracked (0 tracked `.body` files). |
| R7 | `PASS` | The dated `2026-09-08` section states the real mechanism — alphabetical ordering plus the two-static cap discarded the bundle **inside** the single invocation with 10 of 25 requests unused — and discloses static 3, page 25, candidate 20, removal of the script/sitemap slices, 25/25 use, and `request_budget_exhausted`. | Additive, not a rewrite: the original incorrect sentences remain at report lines 81 and 150 and original summary line 175 as historical evidence. |
| R8 | `PASS` | Applied the four definitions to the evidence before re-reading the conclusion: 0 valid EUR prices rules out both positive labels; no context stop and no `price_after_context` rules out `BLOCKED_BY_CONTEXT`; `NOT_FEASIBLE` remains under the conservative tie-break. | Exactly one vocabulary value appears in `result.json`, report, summary, and status claim. |
| R9 | `PASS` | Summary contains every template `##` section plus two additive fix-specific sections; 0 unreplaced `{{PLACEHOLDER}}`. Status was handed to `AUDIT_PENDING`. Original prompts, summary, audit report, and `.local/esselunga-step-00-01-01/` are unmodified. | No successor, fix-02 pair, other retailer, or application scaffold exists. |
| AC1 | `PASS` | See R6: zero attempted external connections across the full suite, replay, offline CLI, and ungated live. | |
| AC2 | `PASS` | 25 fetches then `request_budget_exhausted`; the fake transport was called exactly 25 times, proving no 26th socket. Instrumented sleeper yields `[2.0, 2.0, 2.0]`; live adjacent-start deltas min **2.000216 s**, max 9.430944 s; manifest asserts concurrency 1. | Guards are structural, not documentary. |
| AC3 | `PASS` | Independent reconciliation of manifest, report, and summary: 25 rows numbered 1–25, status `{200:22, 301:2, 302:1}`, classes `{robots:1, landing:4, static_asset:3, sitemap:2, public_page:1, product_detail:14}`, content types `{text/html:17, application/javascript:3, application/xml:2, text/plain:1, None:2}`, window `08:07:44.019264Z`–`08:08:40.693266Z`, 27 policy decisions all allowed. **All match the summary exactly.** | Sensitive scans zero in both scopes. |
| AC4 | `PASS` (no live candidate) | No live candidate existed to validate, so I exercised the contract directly — see R4. Absence was not converted into price 0 or into an availability claim; `scope_type` is `not_applicable` with 0 candidates. | |
| AC5 | `PASS` | My independent classification is `NOT_FEASIBLE`, matching the implementation. Unlike cycle `00-01-01`, the permitted surface **was** sampled to the edge of its authorized budget, which is what the previous `AC5` failure required. | |
| AC6 | `PASS` | All originally required cases map to concrete assertions, plus the new A-001/A-003/A-005 regressions. I added ~70 audit-only hostile assertions from outside tracked source; all behaved correctly. | Assertions prove behaviour, not exit status. |
| AC7 | `PASS` | `probe.py` imports the standard library only; zero matches for 23 proxy/CAPTCHA/scraper-vendor/browser-automation tokens; the only HTTP method literal is `GET`. No account, credential, terms acceptance, billing, deployment, or external mutation. | Direct cost EUR 0. |
| AC8 | `PASS` | Changed paths are confined to the authorized set. `git status`: nothing staged, nothing committed, HEAD still `db79998`. | Fix audit report absent before this file; both Step 0.2 paths and both `00-01-03` paths absent. |

## Findings

| Finding ID | Severity | Description | Required action |
|---|---|---|---|
| A-001 | **`CLOSED`** | Corrected and verified on real data. `discover_targets()` now sorts by `(priority, vendor_rank, library_path_rank, url)`. Against the byte-identical 6,962 B shell captured in **both** cycles (SHA-256 `E30BDAA3…B96D0`), I independently enumerated all 7 `<script src>` references and confirmed `/ng-app/shell.min.js` ranks **1 of 7** and is fetched within `STATIC_ASSET_REQUEST_CAP=3`; the six vendor libraries follow. Under the previous alphabetical ordering the same body ranks it **7 of 7**, reproducing the original defect. Live manifest request 6 is the bundle, 1,843,392 B. The run used 25/25 requests and terminated on `request_budget_exhausted`, not on internal caps. | None. |
| A-002 | **`CLOSED`** | The dated `2026-09-08` research section states the correct causal mechanism and discloses every internal cap, 25/25 requests used versus authorized, and the actual termination condition, in both the method section and the machine-readable manifest (`discovery_caps`, `discovery_counts`, `requests_used`, `requests_authorized`, `termination_condition`). The correction is additive: the original incorrect text survives verbatim at report lines 81 and 150. | None. |
| A-003 | **`CLOSED`** | `RobotsRules.allows()` now selects groups by case-insensitive exact product token or identifying prefix, longest token wins, `*` fallback. I built hostile robots files for all nine collision tokens (`food`, `man`, `search`, `personal`, `research`, `Food`, `RESEARCH`, `manager`, and a longer superstring): in every case the `*` disallow **stays in force** and the path remains disallowed. Exact match, case variation, longest-match precedence, and `*` fallback all behave correctly, as do path-rule equality, proper-prefix, longest-match, allow-ties, empty-`Disallow`, mid-pattern `*`, and `$` anchoring. | None; see A-008. |
| A-004 | **`CLOSED`** | The invariant is chosen, documented, and tested rather than left implicit. `sanitize_url()` provably strips query and fragment before both policy logging and transport, so the probe cannot emit a query string; `README.md` and the research report state that query-scoped rules such as `*state=*` are therefore vacuous **for this probe**, and note a query-capable connector would need pre-sanitisation evaluation. The live manifest has 0 rows carrying a query or fragment. | None. |
| A-005 | **`CLOSED`** | Context indicators are evaluated on every recorded request URL including redirect hops, stored per row and in the aggregate. Instrumented redirect chain: hop 2 (`/commerce/nav/onboarding`) carries `onboarding_route` on its own row and reaches the session aggregate. On live evidence, rows **3 and 4** both carry `onboarding_route`, versus `context_indicators: []` in cycle `00-01-01`. The aggregate feeds `context_blocked` in classification. | None. |
| A-008 | `MINOR` | `ROBOTS_AGENT_MIN_PREFIX = "foodmanager"` narrows the fix prompt's stated rule ("equals the product token **or is a proper prefix of it**") to prefixes of at least 11 characters. Consequence: a robots group whose token is a 1–10 character proper prefix — realistically `User-agent: food` — is ignored and `*` applies instead. Demonstrated: with `*` allowing and a `food` group disallowing `/commerce`, the probe reports **allowed**; with the group renamed `foodmanager` it correctly reports **disallowed**. The guard is deliberate and is disclosed in `README.md`, the research report, and the summary, and it is inert against the live `robots.txt`, which carries a single `*` group with 15 rules in both cycles. Direction of harm is narrow but real: it can ignore a directive a shorter product token was meant to catch. | Carry into Steps 0.2–0.4: either implement the unguarded proper-prefix rule, or state the minimum-prefix threshold as an explicit, justified policy in the connector ADR. Not blocking for Step 0.1. |
| A-009 | `MINOR` | The bundle route-literal counts are not exactly reproducible because the extraction expression is not stated. The summary and report claim "175 `/commerce/resources/` literals: 68 non-`auth`, 107 `auth`". My closest reconstruction — distinct quoted string literals — gives **176 total, 107 `auth`, 69 non-`auth`**: the `auth` figure matches exactly, the other two are off by one. A broader character class gives 239/163/76. The figure is descriptive and load-bearing for nothing: the classification rests on zero reproduced prices. | State the exact extraction expression alongside such counts, as `A-002` already requires for internal caps. Not blocking. |
| A-006 | `NOTE` | Carried forward and respected. This cycle's product sitemap has 17,862 `<loc>` entries and 17,860 distinct `/prodotto/<id>/` identifiers, all distinct in this observation — different from the prior cycle's 17,868/17,866. Both the report and summary decline to generalize identifier uniqueness. | None. Do not assume sitemap identifier uniqueness in a later connector. |
| A-007 | `NOTE` | Unchanged and still fail-closed. `challenge_marker()` still matches `access denied` / `unusual traffic` as substrings of any HTML/JSON/text body; no false stop occurred on any of the 25 real bodies. | None. Accepted residual behaviour. |
| A-010 | `NOTE` | The mandatory verification block specifies bare `python`, which on this machine resolves to the Microsoft Store alias stub and exits 49. Both the implementation and this audit used the miniconda 3.13.13 interpreter explicitly, and the implementation disclosed this. | Specify the interpreter path or a version-checked launcher in future prompt pairs. |

## Verification performed

Exact commands, run under `C:\Users\andrea.vitobello\miniconda3\python.exe`:

```powershell
python --version                                                    # Python 3.13.13
python -m compileall -q experiments tests                           # exit 0, no output
python -m unittest discover -s tests -p "test_esselunga_spike.py" -v # Ran 30 tests in 8.192s, OK
python experiments/esselunga/probe.py --help                        # exit 0
python experiments/esselunga/probe.py --offline                     # exit 0
git status                                                          # nothing staged, HEAD db79998
```

`--offline` reproduced 2 pages, 1 pagination link, 4 accepted, 6 rejected, 0 network requests, fixture SHA-256 `b592e81a…203e4b`, parser `esselunga-spike/0.1.1` — matching the summary exactly.

Audit-only harnesses written outside tracked source (in a session scratchpad, not in the repository):

1. **Socket-denial harness** — replaced `socket.socket` with a denying subclass and denied `create_connection`/`getaddrinfo`, then ran the full suite, replay, offline CLI, ungated CLI, direct `run_live()`, and gate-value fuzzing. Result: `TESTS_RUN: 30 SUCCESS: True`, `SOCKET_ATTEMPTS: 0`, ungated exit 2 with output root absent. My first two attempts failed on my own harness bugs (a missing `sys.path` entry, then a collision with the suite's own `mock.patch` of `socket.socket.connect`); both were my errors, not defects in the code under test, and the corrected run above is authoritative.
2. **A-001 discovery harness** — independent regex enumeration of `<script src>` in both cycles' captured shells, then replay of `discover_targets()` and reconstruction of the previous alphabetical ordering.
3. **Robots harness** — 9 collision cases, 6 agent-selection cases, 9 path-rule cases, the A-004 query invariant, and re-evaluation of both cycles' full request sets against their own captured robots bodies.
4. **Stop/budget harness** — 12 stop conditions, post-stop transport suppression, budget ceiling and range rejection, pacing, and redirect-hop indicators.
5. **Manifest reconciliation harness** — recomputed byte counts and SHA-256 for all 25 rows against stored bodies; checked numbering, scheme, host, query/fragment, method, cache status, intervals, and policy-decision coverage.
6. **Evidence/bundle harness** — prior-cycle integrity, bundle literal analysis, sitemap counts, product-body hashing.
7. **Contract harness** — 27 invalid prices, 11 valid prices, 14 invalid `Candidate` variants, 1 valid candidate, and the classification decision surface.
8. **Scan harness** — 7 secret/PII expressions over 36 repo-scope and 44 local files, plus 23 prohibited-tooling tokens, import inventory, and HTTP method literals.

**Cross-cycle manifest diff (required by the audit prompt).** Every difference is explained:

| Dimension | `00-01-01` | `00-01-02` | Explanation |
|---|---|---|---|
| Manifest version | 1 | 2 | Adds the A-002 disclosure fields |
| Parser version | `0.1.0` | `0.1.1` | Fix-cycle corrections |
| Requests | 15 | 25 | +1 `static_asset` (cap 2→3), +9 `product_detail` (page cap 8→25); the invocation ceiling of 25 was unchanged and is what stopped the run |
| Termination | none recorded (v1 had no field); ran out of discovery caps | `request_budget_exhausted` | The A-002 correction |
| Static assets | angular, hammer | **shell.min.js**, angular, hammer | The A-001 correction |
| Policy decisions | 17 | 27 | 24 non-robots requests + 3 redirect pre-checks |
| Context indicators | `[]` | `['onboarding_route']` | The A-005 correction |
| URL sets | — | superset | 10 URLs are new; **0 URLs from the initial cycle were dropped** |

User agent, concurrency, minimum interval, allowed hosts, and the 25-request ceiling are identical across cycles. No access method was widened.

**Prior-cycle evidence integrity.** Rather than trust the implementation's self-reported hash comparison, I re-derived integrity from figures the *failed audit report* published independently. `.local/esselunga-step-00-01-01/` still yields 15 rows, status mix `{200:12, 301:2, 302:1}`, 17 policy decisions, deltas min/max `2.000148`/`3.116874`, manifest 14,218 B, result 2,046 B, `context_indicators: []`, and 0 body-hash mismatches — every figure matching the earlier report exactly. The prior evidence is intact and unmodified.

**Audit live allowance: 0 of 10 HTTP requests used.** I made no live request, deliberately. The retained evidence is complete, internally consistent, and fully reproducible offline: all 25 hashes and byte counts reconcile, the negative result is reproducible from the real captured bodies, and the corrected behaviour is provable against those bodies without new traffic. The audit prompt states that a live rerun is unnecessary when the implementation's evidence is complete and reproducible, and forbids extra requests aimed at turning a negative result positive. **Direct audit cost: EUR 0.**

## Source/result and scope reconciliation

- **Source-result classification (independent): `NOT_FEASIBLE`.** Applied before re-reading the implementation's conclusion. `CONNECTOR_CANDIDATE` and `PARTIAL_PUBLIC_ONLY` both require at least one valid current EUR price; there are zero. `BLOCKED_BY_CONTEXT` requires that useful prices be *shown* to need a prohibited or protected route, or that a context stop occur; neither happened — the only stop was budget exhaustion, and `onboarding_route` appears without any `price_after_context` evidence. `NOT_FEASIBLE` is what remains under the conservative tie-break. Unlike the previous cycle, this label now rests on a surface sampled to the edge of its authorized budget.
- **Context/scope actually demonstrated: none.** `result.json` records `scope_type: not_applicable` with 0 candidates. No generic, area, service, store, or physical-shelf scope was established, and none was inferred.
- **Fields actually observed:** discovery metadata only. 17,862 sitemap locations with numeric identifiers and descriptive slugs; 14 sampled product URLs returning one byte-identical 6,962 B client shell containing **zero** occurrences of `prezzo`, `price`, `€`, or `itemprop`. Zero price, currency, unit price, promotion, availability, image, ingredient, or nutrition values. The report's field matrix correctly records 0 across every row.
- **Challenges, denials, stop conditions:** none. 22×200, 2×301, 1×302; no 401/403/429, no CAPTCHA or challenge content, no protected redirect, no robots disallow, no oversized body, no transport error. The run ended only because it spent its 25th request. The historical store-context CAPTCHA recorded in `GROCERY_DATA_FEASIBILITY.md` §107 was correctly not re-probed.
- **Claim justification:** no artifact claims official support, permission, stability, completeness, GTIN identity, physical-store price, real-time stock, or commercial reuse rights. The bundle's route literals are correctly described as undocumented and unsupported client implementation details, and explicitly not used to upgrade the classification. The causal misstatement that produced A-002 is corrected and its original text preserved.

## Summary reconciliation

I checked each material claim. **No material discrepancies**, with two bounded exceptions recorded as `A-009` and `A-008` above.

Confirmed exactly as claimed: 25/25 requests and `request_budget_exhausted`; bundle first-selected and retrieved as request 6 with the stated size and hash; all 25 byte counts and payload hashes; 27 allowed policy decisions; the 22/2/1 status mix and all class and content-type mixes; minimum adjacent interval `2.000216 s`; the UTC window; sitemap 4,701,624 B with 17,862 locations and 17,860 identifiers; 14 product bodies sharing one 6,962 B hash; 0 candidates and `not_applicable` scope; `onboarding_route` from redirect hops; discovery counts 3 static / 17 page / 8 skipped static / 0 skipped page / 17,852 remaining; fixture and prompt hashes; zero sensitive matches; `.local/` gitignored; and Git state.

The summary's disclosure of failed attempts and verifier retries is unusually candid and matched what I could observe; I found no hidden failure, no undisclosed network request, and no unreported check. The claim that the GET detail pattern was identified only *after* the budget was spent is consistent with the evidence: no `/commerce/resources/` path appears in any manifest row.

## Security, cost, and external actions

| Item | Audited result |
|---|---|
| Credential/PII scan | 7 expressions over 36 repo-scope files and 44 local evidence files: **0 matches** in every category — credential assignments, sensitive header values, private-key markers, exact street addresses, high-entropy token assignments, postcode inputs, `Set-Cookie` headers |
| Prohibited tooling | 0 matches for 23 proxy, CAPTCHA-solver, scraper-vendor, and browser-automation tokens; `probe.py` imports the standard library only |
| HTTP methods | Only `GET`; no POST, PUT, or DELETE literal anywhere in the probe |
| Accounts, terms, credentials | None created, accepted, or used; no cookie, token, session value, address, or postcode supplied or logged |
| Paid or free-trial services | None; no billing details, provider account, proxy, or CAPTCHA service |
| Implementation live requests | Exactly 25 GETs to `spesaonline.esselunga.it` in one gated invocation |
| Audit live requests | **0 of 10 allowed** |
| Raw payload handling | Confined to gitignored `.local/`; `git check-ignore` confirms `.gitignore:3:.local/`; 0 tracked `.body` files |
| Direct monetary cost | **EUR 0** (implementation and audit) |
| Git / deployment state | Nothing staged, committed, pushed, published, or deployed; `main...origin/main` at `db79998`; no repository initialization |

## Residual risks

Accepted by this `PASS`:

- **The unrequested GET detail pattern.** `/commerce/resources/displayable/detail/code/` exists in the bundle and was never called, because it was identified after the 25-request budget was spent. `NOT_FEASIBLE` therefore describes the responses actually observed on the permitted surface, not a proof that no public price can ever be retrieved. This is the single most material residual uncertainty and the implementation disclosed it plainly.
- **POST product-set and search contracts** were outside the GET/HEAD-only budget and remain untested. Invoking them would require a new frozen authorization.
- **A-008 robots prefix threshold** — narrow, disclosed, inert against the current `robots.txt`, but it should not propagate unexamined into Steps 0.2–0.4.
- **Mutability.** Bundle names, route literals, sitemap contents, redirects, and robots policy can change without notice. Reachability establishes no permission, official support, stability, or commercial reuse right.
- **No demonstrated scope.** Zero prices means no price scope, availability, promotion, field coverage, freshness, pagination, or assortment completeness was demonstrated.
- **Context boundary untested.** `onboarding_route` was observed but the historical store-context CAPTCHA was correctly not re-probed; whether useful prices require a context route is still unresolved.

## Decision and workflow transition

- Audit verdict: `PASS`
- Green flag: `GRANTED`
- Source result: `NOT_FEASIBLE`
- New status: `COMPLETE` for Step 0.1
- Successor gate: `NOT_PASSED` — Step 0.2 remains `GATED`
- Next authorized action: **an explicit operator decision on mandatory Esselunga.** Esselunga cannot be silently dropped. The negative result now rests on a method carried to the edge of its authorized request budget, with the first-party application bundle actually retrieved and inspected — which is precisely what cycle `00-01-01` failed to do. The operator's realistic options are to authorize a new bounded experiment against the disclosed GET detail pattern, to accept the negative result and invoke the three-retailer fallback, or to proceed to Step 0.2 with Esselunga unresolved. This audit does not choose among them.
- Follow-up artifacts created: `NONE`. Per the audit prompt's routing for `PASS` with a negative source result, no successor prompt pair was created and Esselunga was not removed.

## Addenda

None.
