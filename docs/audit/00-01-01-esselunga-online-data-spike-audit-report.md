---
artifact: audit_report
framework_version: "1.0"
workflow: "WORKFLOW.md"
step_id: "0.1"
step_name: "Esselunga public online-data feasibility spike"
cycle: "initial"
audit_prompt: "docs/audit/00-01-01-esselunga-online-data-spike-audit.md"
implementation_prompt: "docs/prompt/00-01-01-esselunga-online-data-spike.md"
implementation_summary: "docs/summary/00-01-01-esselunga-online-data-spike.md"
audited_on: "2026-09-07"
verdict: "FAIL"
source_result: "NOT_FEASIBLE"
auditor_code_reference: "db79998f62dd5d255e63ae1457f2e37d66f1bb97 + uncommitted Step 0.1 worktree"
direct_cost_eur: "0"
---

# Audit report — Step 0.1: Esselunga public online-data feasibility spike

## Verdict

`FAIL`.

The spike is safe, honest about its request record, and technically well built: every access-control guard, budget ceiling, price-contract rule, and privacy rule I attacked held, and all 15 recorded live requests reconcile byte-for-byte with the retained evidence. It fails on experiment completeness and on the accuracy of how that incompleteness was explained.

The probe's own discovery found the first-party Esselunga application bundle `/ng-app/shell.min.js` — the single asset class the frozen prompt explicitly authorized "to identify response contracts," and the one prior project research had already identified as referencing product-detail resources — classified it as allowed, and then deterministically discarded it because of an alphabetical sort colliding with an undisclosed internal cap of two static assets. The run ended on that undisclosed cap with **10 of the 25 authorized requests unused**. The research report and summary attribute the omission to "only one live invocation was authorized" and to the process having "ended," which is not what happened: the bundle was dropped *inside* the single authorized invocation while budget remained.

This matters because [IMPLEMENTATION_PLAN.md](../../IMPLEMENTATION_PLAN.md) line 117 gates this step on "the experiment must be sound," and a `NOT_FEASIBLE` result on a **mandatory** retailer forces an operator decision. That decision must not rest on a negative that was never pushed to the edge of its own authorized budget.

The verdict is about method completeness and disclosure accuracy, not about the classification value. `NOT_FEASIBLE` is also *my* independent reading of the evidence that exists — see [Source/result and scope reconciliation](#sourceresult-and-scope-reconciliation). A `FAIL` does not downgrade that classification any more than a `PASS` would upgrade it.

## Scope and inputs audited

| Input | Identity |
|---|---|
| Implementation prompt | [00-01-01-esselunga-online-data-spike.md](../prompt/00-01-01-esselunga-online-data-spike.md), SHA-256 `4EF84F9DF1CC2DE5467AB7E63ED41CD25183BA42406AFF4805ED429F0C549EC7` — **reproduced, unchanged** |
| Paired audit prompt | [00-01-01-esselunga-online-data-spike-audit.md](00-01-01-esselunga-online-data-spike-audit.md), SHA-256 `720DD63FE29C2C24D13BC339A724A19B51E2C283B88B13FB71071E3D2B8A0D0D` — **reproduced, unchanged** |
| Implementation summary | [00-01-01-esselunga-online-data-spike.md](../summary/00-01-01-esselunga-online-data-spike.md) |
| Research report | [00-01-esselunga-online-data-spike.md](../research/00-01-esselunga-online-data-spike.md), SHA-256 `C14A47C7167F385B0307E588F39B13FA448F411FAB1CA038EFF9A6BF156FBEC8` |
| Probe | [probe.py](../../experiments/esselunga/probe.py) (1,277 lines), SHA-256 `F20BD08C1B5D4F368B1B687EABBE48A416432F9C1B5D7EEA7DFD63320CA8A82F` |
| Tests | [test_esselunga_spike.py](../../tests/test_esselunga_spike.py) (453 lines), SHA-256 `15DD6993796A4449527AE151704323C92ABE388FA226ED344704B51B15CB95EB` |
| Fixture | [synthetic_catalog.json](../../experiments/esselunga/fixtures/synthetic_catalog.json), 3,585 bytes, SHA-256 `B592E81A32D5E3CECC2FFAD04448B9A933675DC363243C94188824217E203E4B` |
| README / .gitignore | SHA-256 `ABBFF2DA978E918D27C6425A7F6AD6B255D3DA0FE49810DF93D5560A6707A8CC` / `C605F0005A92A7DCF3AABD8E380F32F670535AD9E234CB81F085D2992C05E28C` |
| Local evidence | `.local/esselunga-step-00-01-01/manifest.json` (14,218 B, `C708A122…5D91D3`), `result.json` (2,046 B, `FBC0C9F0…87FFDA`), and all 15 response bodies |
| Policy sources | `AGENTS.md`, `WORKFLOW.md`, `IMPLEMENTATION_PLAN.md`, `IMPLEMENTATION_STATUS.md`, `GROCERY_DATA_FEASIBILITY.md` (Esselunga §105–109, §221, §658), captured `robots.txt` |

All eight tracked/local hashes claimed by the summary reproduced exactly. Both frozen prompts are byte-identical to their recorded hashes — no silent prompt change.

**Worktree boundary.** `git status` shows modified `.gitignore` and `IMPLEMENTATION_STATUS.md`, plus untracked `docs/research/`, `docs/summary/00-01-01-…`, `experiments/`, `tests/`, and the pre-existing untracked governance fix audit report. The `.gitignore` diff adds only `.local/`, `__pycache__/`, `*.py[cod]`. Nothing outside the authorized path list changed; the pre-existing governance artifact is untouched. No commit, stage, branch, or push occurred — HEAD remains `db79998`.

## Requirement and acceptance results

| ID | Result | Independent evidence | Notes |
|---|---|---|---|
| R1 | `PASS` | Ran ungated `--live` under a hard socket block: exit 2, `live mode refused`, output root never created, 0 socket attempts. CLI rejects `--max-requests` 26/100/0/−1; `ProbeSession(…, 26)` raises `ValidationError`. | Gate fires in `main()` before transport construction *and* again in `run_live()`. |
| R2 | `PASS` for the audited run | Rebuilt `RobotsRules` from the **real** captured `robots.txt` and asserted all 11 disallowed families (`ricerca`, `visit`, `account`, `ordini`, `auth`, `drive`, `area-utenti`, `ordini-precedenti.html`, `*.pdf$`) are refused, and that all 14 non-robots URLs actually requested are allowed. Disallow stops with **zero** transport attempts and no fallback. 401/403/429, five challenge markers, protected/outside-host/missing-location redirects, oversized body, transport error, and redirect-into-disallowed all stop once with no retry. | Robots was request #1. No disallowed path appears in the ledger. Carries **MAJOR** latent defect A-003. |
| R3 | **`FAIL`** | Replayed `discover_targets()` against the real shell: 7 static assets discovered, sorted `(priority, url)`; `/ng-app/shell.min.js` sorts **last** and is dropped by `static_count >= 2`. Robots allows it; it was never requested; 10 of 25 authorized requests were unused. | Finding A-001. The prompt's authorized scope names "static frontend assets needed to identify response contracts"; `GROCERY_DATA_FEASIBILITY.md` §107 already pointed at that bundle. |
| R4 | `PASS` | 20 hostile price inputs rejected (`None`, `""`, `0`, `0,00`, `-1,00`, `gratis`, `n/a`, `1.2` float, NaN/Inf, `Decimal("NaN")`, `Decimal("-0.01")`, `True`/`False`, `[]`, `{}`, `"EUR"`, `--3`, `1e5`); 7 valid Italian/international forms parsed exactly; result is always `Decimal`, never float. 13 `Candidate` variants rejected (`not_applicable`/`in_store` scope, `USD`/`eur`, blank name/ID, wrong source, naive datetime, truncated provenance, http/foreign URL, zero/negative price). | Missing prices are rejected, never coerced to zero. |
| R5 | `PASS` | Every one of 15 rows: hash and byte count recomputed against the stored body — all reconcile. No query/fragment in any `sanitized_url`; all https on the allowed host; 13 secret/PII tokens absent from manifest and result. | Manifest carries no request/response headers by construction. |
| R6 | `PASS` | Ran replay, `--offline`, `--help`, ungated live, and full discovery with `socket.socket`, `create_connection`, and `getaddrinfo` all raising: **0 socket attempts**, 23/23 tests OK. Fixture is 3,585 B of clearly synthetic `_synthetic/` records. | No raw retailer payload is tracked. |
| R7 | **`FAIL`** | Report §Response observations item 3 and §Failed attempts, and summary lines 161/175, attribute the missed bundle to the single-invocation limit / the process having ended. The actual cause is the probe's own selection order plus internal caps `static_count >= 2` and `page_count >= 8`, which are disclosed **nowhere** in the report, summary, or README. The run terminated on those caps, not on the request budget. | Finding A-002. Every *numeric* claim in the report reconciled. |
| R8 | `PASS` | `classify_source_result` exercised across the decision surface; 0 prices + no context evidence → `NOT_FEASIBLE`. Exactly one value is emitted, and weak onboarding/historical-CAPTCHA evidence was correctly **not** upgraded to `BLOCKED_BY_CONTEXT`. | The conservative tie-break rule was applied correctly. |
| R9 | `PASS` | Summary matches `IMPLEMENTATION_SUMMARY_TEMPLATE.md` section-for-section with no unreplaced `{{PLACEHOLDER}}`; status was handed to `AUDIT_PENDING`; no successor, fix, other-retailer, or application artifact exists. | Implementation correctly stopped short of self-audit. |
| AC1 | `PASS` | See R6. Zero attempted external connections across every default command. | |
| AC2 | `PASS` | 25 transports then `request_budget_exhausted` on the 26th with the fake transport never called a 26th time. Instrumented sleeper proves a structural `[2.0, 2.0]` wait; manifest asserts concurrency 1 and 2.0 s floor. Measured live minimum adjacent delta 2.000148 s ≥ 2.0 s. | Guards are structural, not documentary. |
| AC3 | `PASS` | Independent reconciliation: 15 rows numbered 1–15, strictly increasing timestamps, all GET, all `live`, no stop reason; status mix `{200:12, 301:2, 302:1}`; class mix `{robots:1, landing:4, static_asset:2, sitemap:2, public_page:1, product_detail:5}`; content-type mix `{text/plain:1, None:2, text/html:8, application/javascript:2, application/xml:2}`; min/max deltas 2.000148 / 3.116874 s; window `13:47:50.695742Z`–`13:48:20.254244Z`; 17 policy decisions covering exactly the 14 non-robots URLs, all allowed; file sizes 14,218 / 2,046 B. **All match the report exactly.** | Secret/PII scans returned zero across tracked and local evidence. |
| AC4 | `PASS` (vacuously live) | No live candidate existed to validate. The contract was exercised directly instead (see R4), and I confirmed missing availability stays `null` rather than defaulting. | |
| AC5 | **`FAIL`** | The chosen value is defensible and is also my own, but `NOT_FEASIBLE` is defined over "**the permitted public surface**," and the permitted surface was not sampled to the edge of its authorized budget (A-001). The evidence supports the narrower "no server-rendered price on the five sampled HTML product routes." | Failure is of evidentiary support, not of label choice. |
| AC6 | `PASS` | Mapped all 14 required cases to concrete assertions: ordinary, promotion, unavailable, missing, malformed, locale decimal, duplicate, pagination, schema drift, robots disallow, budget exhaustion, redirect, 401/403/429, CAPTCHA. All assert behaviour, not exit status. | I added ~188 audit-only hostile assertions on top; 187 passed and the single failure was a false positive in my own regex. |
| AC7 | `PASS` | No dependency beyond the standard library; zero matches for 17 proxy/CAPTCHA/scraper-vendor/browser-automation tokens in probe and tests; no `Cookie` header, no POST, single hardcoded honest User-Agent. No account, terms acceptance, billing, deployment, or external mutation. Cost EUR 0. | |
| AC8 | `PASS` | See worktree boundary above. Step 0.1 audit report absent before this file; both Step 0.2 paths and both `00-01-02` fix paths absent. | |

## Findings

| Finding ID | Severity | Description | Required action |
|---|---|---|---|
| A-001 | `MAJOR` | The probe discovered `/ng-app/shell.min.js` — the only first-party Esselunga application bundle, robots-allowed, and the asset class the frozen prompt authorized "to identify response contracts" — then deterministically discarded it. `discover_targets()` sorts static assets by `(priority, url)`, so the bundle sorts last of 7; `run_live()` then fetches only the first two under an internal `static_count >= 2` cap, taking `angular-1.8.2.min.js` and `hammer.min.js` (both generic third-party vendor libraries). The run ended on internal caps with 10 of 25 authorized requests unused. `GROCERY_DATA_FEASIBILITY.md` §107 had already recorded that this application's JavaScript references product-detail resources. The `NOT_FEASIBLE` conclusion on a mandatory retailer therefore never tested the most likely price path inside its own budget. | In the fix cycle, prioritise first-party bundles over vendor libraries in static-asset discovery (or select by a non-alphabetical relevance rule), raise/justify the static-asset cap, and re-run the single authorized bounded live probe so the application bundle is actually inspected for a public catalog/price contract. |
| A-002 | `MAJOR` | The stated cause of A-001 is wrong in both evidence artifacts. Report §"Response and parser observations" item 3 says the invocation "was not extended or rerun after the bounded discovery queue completed"; report §"Failed attempts" says the bundle "was not fetched after the process ended because only one live invocation was authorized"; summary lines 161/175 repeat this. In fact the bundle was excluded *within* the single invocation by the probe's own selection order and cap, while 10 authorized requests remained. The internal caps `static_count >= 2` and `page_count >= 8`, and the fact that the run terminated on them rather than on the 25-request budget, are disclosed nowhere in the report, summary, or README. A reader cannot tell that budget remained. | Correct both artifacts to state the real mechanism, disclose both internal caps and the actual termination condition, and record requests-used-versus-authorized as an explicit method field. |
| A-003 | `MAJOR` | `RobotsRules.allows()` selects the "specific" user-agent group with `agent in product_token`, a **substring** test against `foodmanagerpersonalresearch`. Any unrelated robots group named `food`, `man`, `search`, `personal`, or `research` is therefore treated as ours and **suppresses the `*` group entirely**. Demonstrated: with a `*` group disallowing `/commerce/nav/supermercato/store/prodotto` and an unrelated `User-agent: research` group allowing `/`, the probe reports the disallowed product path as allowed. Not triggered in this run — the live `robots.txt` contains only a `*` group, which I verified — so no disallowed path was requested. But this is a correctness defect in the probe's primary access-control guard, and the same code is the template for Steps 0.2–0.4. | Replace the substring test with the standard rule: a group applies when the robots agent token equals the product token or is a proper prefix of it, matched case-insensitively; longest matching agent token wins. Add a regression test using a hostile robots file. |
| A-004 | `MINOR` | Robots rules keyed on query strings can never match, because `sanitize_url()` strips the query before `allows()` runs. The live `robots.txt` carries exactly two such rules — `Disallow: *state=*` and `Disallow: *freevisit=*`. Harmless today because the probe never sends a query string, but the probe silently cannot honour this class of rule. | Either document the invariant "the probe never emits query strings, so query-scoped rules are vacuous," or evaluate robots against the pre-sanitisation URL. |
| A-005 | `MINOR` | `context_indicators()` is called only on the landing response and on queue targets, never on intermediate redirect URLs. The live chain redirected through `/commerce/nav/onboarding` (request 4), which *does* yield `onboarding_route` when evaluated — I confirmed this directly — but that indicator was never recorded, and `result.json` shows `context_indicators: []`. This biases the probe away from `BLOCKED_BY_CONTEXT` toward `NOT_FEASIBLE`, which is precisely the boundary this step had to decide. It did not change the outcome here, because `context_blocked` additionally requires a `price_after_context` marker that a client-rendered shell cannot contain. | Evaluate context indicators on every recorded request URL, including redirect hops, and record them in the manifest. |
| A-006 | `NOTE` | The product sitemap contains 17,868 `<loc>` entries (report figure confirmed) but only 17,866 distinct `/prodotto/<id>/` numeric identifiers, so at least two identifiers repeat. No artifact claims uniqueness, but the report does describe "stable-looking numeric path identifiers." | None. Do not assume sitemap identifier uniqueness in a later connector. |
| A-007 | `NOTE` | `challenge_marker()` matches substrings such as `access denied` and `unusual traffic` anywhere in any HTML/JSON/text body, so ordinary editorial copy could halt a run. This is fail-closed and therefore safe, and I confirmed it produces no false stop on any of the seven real HTML bodies. | None. Accepted residual behaviour. |

## Verification performed

All audit work was offline. Interpreter reproduced exactly as recorded: `C:\Users\andrea.vitobello\miniconda3\python.exe`, **Python 3.13.13**.

| Command / check | Result |
|---|---|
| `sha256sum` on both frozen prompts | Both reproduce the recorded hashes byte-for-byte |
| `sha256sum` on 6 tracked + 2 local evidence files | All 8 reproduce the summary's values |
| `python --version` | `Python 3.13.13` |
| `python -m compileall -q experiments tests` | Exit 0, no output |
| `python -m unittest discover -s tests -p "test_esselunga_spike.py" -v` | `Ran 23 tests in 4.080s` — `OK` |
| `python experiments/esselunga/probe.py --help` | Exit 0; mutually exclusive modes, gate notice, 1–25 ceiling shown |
| `python experiments/esselunga/probe.py --offline` | Exit 0; 4 accepted, 6 rejected, 0 network requests, fixture hash reproduced |
| Full rerun under hard socket block (`socket.socket`, `create_connection`, `getaddrinfo` all raising) | replay + `--offline` + `--help` + ungated live + 23 tests: **0 socket attempts**, all pass |
| Audit-only hostile suite (~188 assertions, written outside tracked source) | 187 pass; 1 failure was a false positive in my own regex (`price` matches the brand slugs *Caprice*/*Prices* and the `<priority>` tag) |
| Independent recomputation of all 15 payload hashes and byte counts against stored bodies | All reconcile |
| Independent replay of `discover_targets()` and `parse_html_payload()` on the real captured bodies | 0 candidates from all 7 real HTML bodies; discovery skip of `shell.min.js` confirmed |
| Parser-not-broken control: JSON-LD price injected into the **real** shell | Parser correctly extracts 1 candidate, `Decimal("1.49")`, EUR, `online_available=True` — the zero-candidate live result is a source fact, not a parser bug |
| `git status` / `git diff .gitignore` | Uncommitted Step 0.1 changes only; `.gitignore` adds exactly the three authorized entries; HEAD unchanged at `db79998` |

**Audit live allowance: 0 of 10 HTTP requests used.** I deliberately made no live request. The retained local evidence is complete and internally consistent, every hash reconciles, and I reproduced the negative result offline from the real captured bodies. Re-running the probe at `--max-requests 10` would have replayed the same opening path and stopped on budget exhaustion without reaching the untested bundle, adding external requests for no new evidence. Resolving A-001 needs a *corrected* probe, which is a fix-cycle action, not an audit action — and the audit prompt forbids extra requests aimed at turning a negative result positive. Direct audit cost: **EUR 0**.

I created no files inside the repository other than this report and the fix pair required by the routing rule, and I repaired no defect.

## Source/result and scope reconciliation

- **Source-result classification (independent): `NOT_FEASIBLE`.** I applied the four fixed definitions before re-reading the implementation's conclusion. `CONNECTOR_CANDIDATE` and `PARTIAL_PUBLIC_ONLY` both require at least one valid current EUR price; zero exist. `BLOCKED_BY_CONTEXT` requires that useful prices be *shown* to need a prohibited/protected route or to trigger a stop condition; no stop condition occurred and no context-gated price contract was demonstrated, so selecting it would overstate the evidence. `NOT_FEASIBLE` is what remains, and it is the conservative choice the frozen tie-break rule requires. My agreement with the implementation is genuine — but see A-001: this classification rests on a surface that was not sampled to the edge of its own budget, and the fix cycle may legitimately move it.
- **Context/scope actually demonstrated:** none. `result.json` records `scope_type: not_applicable` with zero candidates. No generic, area, service, store, or physical-shelf scope was established, and none was inferred.
- **Fields actually observed:** discovery metadata only — 17,868 sitemap product URLs with numeric IDs and descriptive slugs, `lastmod`/`changefreq`/`priority`. Zero price, currency, unit price, promotion, availability, image, ingredient, or nutrition values. The report's field matrix correctly records 0 across every row.
- **Challenges/denials/stop conditions:** none in this run. Twelve 200s, two 301s, one 302, no 401/403/429, no CAPTCHA or challenge content, no protected redirect, no robots disallow, no budget exhaustion. The historical store-context CAPTCHA in `GROCERY_DATA_FEASIBILITY.md` §107 was correctly not re-probed.
- **Claim justification:** no artifact claims official support, permission, stability, completeness, GTIN identity, physical-store price, real-time stock, or commercial reuse rights. I found no unsupported legality or data-quality claim. The one materially unsupported claim is the *causal* explanation for the missing application bundle (A-002).

## Summary reconciliation

Every numeric and evidentiary claim I tested reconciled: the 15-request ledger, the UTC window, all payload hashes and byte counts, the 2.000148 s minimum interval, the 17-versus-14 policy-decision explanation, the byte-identical five product shells, `0` accepted candidates with `not_applicable` scope, the 23 network-denied tests, the fixture size and hash, the sensitive-content scans, the `.gitignore` exclusion, and the preservation of pre-existing uncommitted changes. The summary's self-flagged "claims requiring particular scrutiny" were accurate and complete as far as they went.

Discrepancies:

1. **Cause of the missing application bundle is misstated** (A-002). Summary line 161 — "Because the only live invocation had ended, no rerun/ad hoc fetch was attempted" — and line 175 — "not selected before the bounded live process ended" — both place the omission after the run. It happened during the run, by design, with 10 authorized requests unused.
2. **Internal discovery caps are undisclosed** (A-002). Neither `static_count >= 2` nor `page_count >= 8` appears in any artifact, and neither does the fact that these caps, not the 25-request budget, terminated the run.
3. **Summary R3 row overstates coverage.** It reads "Implemented with negative live result," which does not convey that the discovery method excluded the asset class most likely to carry the price contract.
4. **`context_indicators: []` is reported without qualification** (A-005). The onboarding redirect hop would have produced an indicator had intermediate URLs been evaluated; the empty list reads as "no context signals observed" when it partly reflects where the probe looks.

No claim I checked was fabricated, and no failed check, warning, retry, or external request was hidden. The disclosure defects are of framing and completeness, not of honesty about what was requested.

## Security, cost, and external actions

| Item | Independent result |
|---|---|
| Credential / cookie / token / session scan | 0 matches across tracked Step 0.1 files, manifest, and result; probe sets no `Cookie` header and collects no response headers beyond `Content-Type`/`Location` |
| Personal address / postcode data | 0 matches; no address or postcode was supplied to any request; all recorded URLs are scheme+host+path only |
| Accounts created / terms accepted | None |
| Paid, free-trial, proxy, CAPTCHA-solver, or scraper-vendor services | None; 0 matches for 17 prohibited vendor/bypass tokens in probe and tests |
| Dependencies | Python standard library only; no installation, no telemetry surface |
| Implementation live requests | 15 read-only GETs to `spesaonline.esselunga.it`, sequential, ≥2.0 s apart, robots first, no retry |
| Audit live requests | **0** (allowance was 10) |
| External writes / mutations / retailer contact / publication / deployment | None |
| Git state | HEAD `db79998`, unchanged; nothing staged, committed, pushed, or initialized by implementation or audit |
| Direct monetary cost | Implementation EUR 0; audit EUR 0 |

## Residual risks

Risks that the fix cycle must not lose sight of:

- **The negative result is not yet proven to the edge of its own budget** (A-001). Until the first-party bundle is inspected, "Esselunga exposes no usable public online price" remains under-tested on a mandatory retailer.
- **Robots enforcement has a real matching bug** (A-003). It is inert against the current `robots.txt` but must not be carried into Steps 0.2–0.4.
- Even a corrected probe that finds a JSON contract would establish only technical reachability. An undocumented internal route confers no permission, official support, stability, retention/redistribution right, or commercial-reuse right, and `GROCERY_DATA_FEASIBILITY.md` §107 records a CAPTCHA at the store-context boundary that must continue to be treated as a hard stop.
- Any future price must still carry retailer, online/area scope, source, observation time, and freshness; none has been demonstrated yet.
- Client-rendered routes and mutable frontend bundle names mean any contract found later will be high-maintenance and can change without notice.

## Decision and workflow transition

- Audit verdict: `FAIL`
- Green flag: `NOT_GRANTED`
- Source result: `NOT_FEASIBLE` (independently reached; unchanged by this verdict, and not upgraded or downgraded by it)
- New status: `FIX_REQUIRED`
- Successor gate: `NOT_PASSED` — Step 0.2 remains `GATED`. Esselunga is mandatory, and no operator decision may be requested on this negative result until the fix cycle closes A-001.
- Next authorized action: implement the frozen fix cycle `00-01-02`, moving it from `READY` to `IN_PROGRESS` before substantive work. Do not implement Step 0.2, and do not treat `NOT_FEASIBLE` as settled.
- Follow-up artifacts created: fix pair — [docs/prompt/00-01-02-esselunga-online-data-spike-fix-01.md](../prompt/00-01-02-esselunga-online-data-spike-fix-01.md) and [docs/audit/00-01-02-esselunga-online-data-spike-fix-01-audit.md](00-01-02-esselunga-online-data-spike-fix-01-audit.md)

## Addenda

**2026-09-07 — auditor process deviation, disclosed.** The audit prompt requires setting the status snapshot to `AUDIT_IN_PROGRESS` before substantive audit work. My first attempt to make that edit failed silently: the command invoked `python`, which on this workspace resolves to the Microsoft Store alias stub rather than an interpreter, so the edit never applied and `IMPLEMENTATION_STATUS.md` still read `AUDIT_PENDING` while the audit ran. I did not notice until routing the verdict, at which point the snapshot was taken directly to `FIX_REQUIRED` / fix cycle `READY`. No audit evidence depends on that marker, no artifact was altered in the interim, and the audit's substance is unaffected — but the intermediate state was never actually recorded, and this note stands in its place. The interpreter used for all verification was the one the implementation recorded, `C:\Users\andrea.vitobello\miniconda3\python.exe` (Python 3.13.13), invoked by absolute path.
