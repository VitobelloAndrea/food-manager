---
artifact: implementation_prompt
framework_version: "1.0"
workflow: "WORKFLOW.md"
step_id: "0.7"
step_name: "Esselunga authenticated web-catalogue discovery experiment"
cycle: "initial"
status: "READY"
created_on: "2026-09-09"
implementation_summary: "docs/summary/00-07-01-esselunga-authenticated-web-catalogue-discovery.md"
audit_prompt: "docs/audit/00-07-01-esselunga-authenticated-web-catalogue-discovery-audit.md"
---

# Implementation prompt — Step 0.7: Esselunga authenticated web-catalogue discovery experiment

## Mission and decision context

Determine whether the operator's existing, legitimately established Esselunga customer session can support a private, zero-cost, browser-mediated price connector without automating authentication or bypassing any control.

The operator explicitly authorized this new Phase 0 step on 2026-09-09 after Step 0.6 completed with independent audit `PASS` and source result `BLOCKED_BY_CONTEXT`. The operator has already created the account and accepted the sales conditions personally. This prompt permits a dedicated persistent local Edge/Chrome profile outside the repository, manual login and 2FA by the operator when required, and one subsequent headless discovery run using the browser-managed session.

This is a narrow, step-scoped exception to the repository's public-only/customer-session baseline. It authorizes session reuse for this experiment only; it does not authorize automated account creation, credential entry, 2FA, terms acceptance, cookie/token extraction, stealth, full-catalogue collection, scheduled ingestion, publication, redistribution, commercial use, or a production connector.

The experiment must answer five technical questions from normal web-catalogue behavior:

1. Does a manually established session remain usable by a later headless run from the same dedicated profile?
2. Does ordinary catalogue/category navigation expose batch product records with current EUR prices?
3. Are catalogue total, page size, continuation/page controls, and promotion fields observable without crawling the catalogue?
4. What online service/store/account scope applies to the observed prices?
5. What bounded request estimate follows for one weekly full-catalogue snapshot, without performing that snapshot?

Technical reachability is not permission, official support, stability, completeness, or a database/display/retention/reuse right. The implementation must not make a legal conclusion.

## Required reading

Read completely before changing anything:

1. `AGENTS.md`
2. `WORKFLOW.md`
3. `IMPLEMENTATION_PLAN.md`
4. `IMPLEMENTATION_STATUS.md`
5. this implementation prompt
6. `docs/audit/00-07-01-esselunga-authenticated-web-catalogue-discovery-audit.md`
7. `docs/audit/00-06-01-esselunga-displayable-detail-follow-up-audit-report.md`
8. `docs/summary/00-06-01-esselunga-displayable-detail-follow-up.md`
9. `docs/research/00-06-01-esselunga-displayable-detail-follow-up.md`
10. `docs/audit/00-01-02-esselunga-online-data-spike-fix-01-audit-report.md`
11. `docs/summary/00-01-02-esselunga-online-data-spike-fix-01.md`
12. `docs/research/00-01-esselunga-online-data-spike.md`, including its dated correction
13. `OBJECTIVE.md`, `PLAN.md`, and `GROCERY_DATA_FEASIBILITY.md`, especially the Esselunga, authenticated-session, browser-automation, database-rights, price-scope, and CAPTCHA sections
14. `experiments/esselunga/README.md`, both existing Esselunga probes and tests, `.gitignore`, and all Step 0.6 evidence metadata needed for integrity comparison
15. `docs/summary/IMPLEMENTATION_SUMMARY_TEMPLATE.md` and `docs/audit/AUDIT_REPORT_TEMPLATE.md`
16. The 18,131-byte operator-supplied sales-conditions text with SHA-256 `FEF9AF40F84D9C879CA9EC934A82B0C01B8C787310DB22063A842B726F15830A`, supplied outside the repository; if those exact bytes are unavailable, require the operator to reattach them and do not run live
17. Current official Esselunga sales conditions and incorporated Help material shown to the operator during account use, plus `https://www.esselunga.it/it-it/privacy/privacy/privacy-policy.html`, `https://www.esselunga.it/it-it/privacy/privacy/cookie-policy.html`, and `https://www.esselunga.it/it-it/servizio-clienti/faq.html`. Do not accept updated terms on the operator's behalf and do not copy personal account pages into repository artifacts
18. Italian database-rights Article 102-bis at `https://www.normattiva.it/uri-res/N2Ls?urn%3Anir%3Astato%3Alegge%3A1941-04-22%3B633~art102bis-com5=` and EU Database Directive Articles 7–8 at `https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A01996L0009-20190606`, as risk context only rather than a request for legal advice

Do not edit any Step 0.1 or Step 0.6 prompt, summary, audit report, research report, source, test, fixture, or prior `.local/` evidence.

## Preconditions

- Step 0.6 must remain `COMPLETE` with independent audit `PASS`, source result `BLOCKED_BY_CONTEXT`, and prompt hashes `374EEDB60C40A8CB4B06C9A2C9E640084662FC033D03A61FF12C8D5E166F1D0E` and `F190A0A281F27080437EE5F45916DE31B99047B11E2E87F198D1BDBAB81C0AB2`.
- `IMPLEMENTATION_STATUS.md` must say Step 0.7 is `READY`, link this prompt and its paired audit prompt, and keep Step 0.2 `GATED`.
- Confirm both Step 0.7 prompt files exist and record their SHA-256 hashes before changing workflow state or making substantive implementation changes.
- Inspect the complete worktree. Preserve the uncommitted, independently audited Step 0.6 files and every unrelated user change.
- A locally available Python 3.12+ interpreter, `uv`, Playwright for Python `1.62.0`, and an installed Microsoft Edge or Google Chrome are required. The observed preparation environment had Python `3.13.13`, `uv 0.11.16`, Edge `152.0.4191.66`, and Chrome `152.0.7977.82`; recheck and record actual implementation-time versions.
- Playwright is not currently installed. One zero-cost `uv` dependency-resolution/install transaction for exactly `playwright==1.62.0` is authorized into a Step 0.7-specific gitignored environment. Do not run `playwright install`, download another browser, change a global environment, or add any other dependency.
- The operator must be present for the headful preparation run, manually enter credentials and 2FA, and manually choose an existing ordinary online service/store context if the site requires one. The agent and code must never receive, read, fill, print, record, or persist the credential/2FA values themselves.
- The operator confirms that the account and sales-conditions acceptance already exist. If the site asks to accept new or changed terms, create/modify an address, alter profile data, or perform another account mutation, stop before that action and request a new operator decision.
- Run all compilation, offline tests, dependency/version checks, path guards, synthetic replay, and socket-denied verification before either live invocation. A failed offline or privacy guard blocks live use.

## Authorized scope

Create an isolated authenticated discovery experiment, not a production connector. Authorized tracked implementation paths are:

```text
experiments/esselunga/authenticated_catalogue_discovery.py
experiments/esselunga/requirements-authenticated-catalogue-discovery.txt
tests/test_esselunga_authenticated_catalogue_discovery.py
docs/research/00-07-01-esselunga-authenticated-web-catalogue-discovery.md
docs/summary/00-07-01-esselunga-authenticated-web-catalogue-discovery.md
IMPLEMENTATION_STATUS.md                # current snapshot only
```

Authorized local-only paths are:

```text
.local/esselunga-step-00-07-01/          # sanitized evidence; gitignored
.local/esselunga-step-00-07-01-tooling/  # isolated dependency environment; gitignored
%LOCALAPPDATA%\FoodManager\esselunga-step-00-07-01-browser-profile\
                                             # browser-managed secrets; outside repository
```

Resolve every path absolutely and fail closed if the evidence/tooling roots escape the repository `.local/` directory, if the browser-profile root is inside the repository, or if the profile target is a reparse point/symlink or a non-dedicated pre-existing browser profile. Never inspect or reuse the operator's normal Edge/Chrome profile.

The live behavior has exactly two phases, each invoked manually and at most once:

1. `--prepare-profile`: visible/headful browser. Fetch and evaluate `https://spesaonline.esselunga.it/robots.txt` as the first in-scope browser-context request, then permit the operator to perform login/2FA and choose the existing online service/store context manually. Perform no automated catalogue traversal or extraction. Close only after a non-personal catalogue surface is visibly authenticated or a stop occurs.
2. `--discover`: headless browser using the same dedicated profile. Fetch/evaluate robots first, verify the session without entering credentials, then perform at most five sequential catalogue UI actions over at most three catalogue/listing pages and accept at most 20 product/listing candidates. Inspect only responses and rendered content produced by those ordinary UI actions. Do not download the full catalogue.

Use the browser's normal first-party web application. Do not call Playwright's standalone request client, inject `fetch`/XHR, construct or replay a private endpoint request, read a mobile-app interface, or synthesize a state-changing request. Browser-emitted POST is permitted only when the unmodified official web UI generates it from an allowlisted read-only catalogue/search/pagination action; never click or invoke cart, checkout, order, account, profile, address, loyalty-management, or purchase controls.

## Requirements and deliverables

| ID | Requirement | Evidence expected |
|---|---|---|
| R1 | Implement mutually exclusive deterministic `--offline`, manually gated `--prepare-profile`, and manually gated `--discover` modes. The exact live gate is `FOOD_MANAGER_RUN_LIVE_ESSELUNGA_AUTH=1`. Enforce one preparation and one discovery invocation through separate evidence markers, with no rerun. | CLI, offline tests, invocation markers, and sanitized manifest |
| R2 | Use only the dedicated external browser profile. Let Edge/Chrome manage cookies, local storage, trusted-device state, and refresh state implicitly; never call a cookie/storage export API, inspect browser cookie databases, print session state, or place browser secrets inside the repository. Authentication, 2FA, and service/store selection are operator actions only. | Path/security guards, code inspection, tests, and secret scan |
| R3 | Enforce the browser request/action budgets structurally. Preparation may dispatch at most 200 in-scope browser-context HTTP(S) requests; discovery may dispatch at most 250. Every dispatched request and redirect hop counts. A request refused before network dispatch is recorded separately as a blocked attempt and does not increment `requests_used`. Discovery allows at most five automated UI actions, at most three catalogue/listing pages, and at most 20 accepted candidates. Automated actions are sequential and at least five seconds apart. Browser-native passive subresource concurrency is permitted only as required by normal rendering and its measured peak must be recorded. | Budget/action tests and two manifests with authorized/used/blocked counts |
| R4 | Fetch and evaluate robots as the first in-scope browser-context request in each live invocation. Automated discovery must stop immediately, without retry, on robots disallow, 401, 403, 429, CAPTCHA/challenge, explicit bot/access denial, login/terms/profile/address requirement, protected or abnormal redirect, unexpected top-level host, abnormal response/error rate, transport/browser failure, request/action/candidate/page budget exhaustion, or loss of authenticated context. The preparation phase may hand control to the operator for normal login only after robots is recorded; it must not automate or bypass that flow. | Robots tests, stop-condition fakes, request ledger, and termination evidence |
| R5 | Restrict top-level navigation and catalogue data examination to HTTPS Esselunga web properties reached from `spesaonline.esselunga.it`; stop on a top-level non-Esselunga redirect. Block nonessential third-party analytics, advertising, media, image, and font requests before dispatch where Playwright permits. Record only sanitized host/path classes and query-parameter names; never record query values, fragments, headers, request bodies, response headers, auth/account paths, or personal URLs. | Navigation/route policy, hostile URL tests, and sanitized manifest |
| R6 | Discover batch/pagination shape without crawling: determine, when explicitly exposed, batch record count, page size, total result count, page/continuation semantics, stable listing identity, and whether the second sampled page advances without duplication. Compute a transparent weekly full-catalogue request estimate from observed values and state every assumption; if total/page semantics are absent, report the estimate as unknown rather than extrapolating. | Research table, formula/inputs, pagination tests, and evidence summary |
| R7 | Parse candidate records fail-closed. Require stable retailer listing identity, non-empty name, positive decimal current price, explicit EUR currency, UTC observation time, source URL/path class, and explicit `authenticated_online` scope with a non-personal local context alias. Preserve unit/reference price, promotion text/conditions/dates, package, brand, GTIN, and online availability only when explicitly exposed. Never infer shelf stock, generic/national price, promotion, availability, or loyalty eligibility. | Typed contract and synthetic ordinary/hostile tests |
| R8 | Retain only privacy-minimized evidence under `.local/esselunga-step-00-07-01/`: request/category counts, timestamps, methods, sanitized endpoint classes, status/content classes, raw-byte counts and in-memory SHA-256, page/action counts, peak concurrency, stop reason, parser version, and at most 20 sanitized candidate records. Retain no raw authenticated body, HTML, HAR, trace, video, screenshot, header, cookie, token, address, postcode, account/customer datum, order/list/cart datum, or browser-profile content. | Local manifest/result, retention tests, and sensitive-data scan |
| R9 | Keep default tests/replay deterministic and network-free, with Playwright/browser launch replaceable by an injected fake. Cover dependency absence, exact gate, absolute-path containment, existing profile/evidence markers, browser lifecycle, session valid/expired, request concurrency/counting, robots, UI-action pacing/caps, pagination, duplicate records, parser/schema failures, every stop condition, and post-stop suppression. | Socket/DNS/process-launch-denied test run and synthetic replay |
| R10 | Write the research report and summary with exact versions, prompt hashes, dependency acquisition, user/manual actions, live invocation count, requests/actions/pages/candidates, session-persistence result, observed scope/fields, pagination/count evidence, weekly request-estimate formula, classification, terms/rights limitation, warnings/failures/retries, profile/evidence retention, cost, and Git/external-action state. Explicitly carry forward Step 0.6 findings A-011/A-012/A-013 without reusing their defects. | Research report, implementation summary, status, and scans |

## Source-result definitions

Select exactly one result:

- `AUTHENTICATED_BATCH_CANDIDATE`: the headless run reused the operator-established session; at least 10 distinct valid EUR-price candidates appeared in one coherent authenticated online context; a real batch boundary and forward pagination/continuation were demonstrated without duplication; and an evidence-based weekly request estimate was calculable.
- `AUTHENTICATED_PARTIAL`: at least one valid scoped authenticated EUR price was reproduced, but session reuse, batch coverage, pagination, catalogue total, or the request estimate remained materially incomplete.
- `REAUTH_REQUIRED`: the preparation phase established an authenticated catalogue state, but the subsequent headless run could not reuse it and required login/2FA before any valid price observation.
- `BLOCKED_BY_PROTECTION`: robots disallow, 401/403/429, CAPTCHA/challenge, explicit access denial, protected/abnormal redirect, or another mandatory protection stop prevented the required observation.
- `NOT_FEASIBLE`: authenticated headless normal web navigation completed within policy without a protection/context stop but exposed no reproducible valid current EUR price suitable even for a narrow connector.

Choose conservatively and report both the workflow state and source result. Only `AUTHENTICATED_BATCH_CANDIDATE` is a qualifying technical result for the Step 0.2 gate. It still does not authorize a weekly full-catalogue run or establish source permission.

## Non-goals

Not authorized:

- a full-catalogue download, exhaustive enumeration, scheduled/weekly job, price history, production connector, database, application scaffold, API, UI, product matching, or another retailer;
- more than one preparation plus one discovery invocation, more than 450 combined dispatched in-scope browser-context HTTP(S) requests, more than five automated discovery actions, three catalogue/listing pages, or 20 accepted candidates;
- automated account creation, login, credential entry, password-manager access, 2FA, trusted-device enrollment, terms acceptance, profile/address changes, store/service selection, logout, cart, order, checkout, purchase, payment, loyalty action, or customer support contact;
- reading, exporting, copying, serializing, replaying, or logging cookies, storage state, CSRF values, tokens, credentials, request/response headers, request bodies, personal URLs, or browser databases;
- stealth plugins, automation-fingerprint concealment, user-agent rotation, proxy/VPN rotation, CAPTCHA solving, WAF/rate-limit evasion, retries after a stop, identity/IP evasion, or third-party scraping/paid services;
- direct calls to undocumented endpoints, mobile-app reverse engineering, standalone HTTP replay of browser traffic, injected browser `fetch`, or publication of route/token inventories;
- product images, full descriptions, order history, lists, cart contents, account data, precise address/postcode, or raw authenticated payload retention;
- accepting the supplied terms as proof of systematic extraction rights or making a legal/commercial-permission conclusion;
- editing Step 0.1/0.6 artifacts, creating a full-catalogue successor, implementing Step 0.2, committing, pushing, deploying, publishing, or contacting Esselunga.

## Constraints and invariants

- Direct monetary cost is exactly EUR 0. Open-source `playwright==1.62.0`, locally owned compute, and installed Edge/Chrome are allowed; no browser download or paid/free-trial service is allowed.
- Use the installed browser's genuine default User-Agent with the fixed suffix `FoodManagerPersonalResearch/0.2`; do not spoof another browser build or conceal automation. Record the sanitized value and browser version without any session data.
- The external persistent profile is a credential-bearing local secret store. It is permitted only at the exact dedicated resolved root and is never evidence. Do not traverse, hash, back up, synchronize, print, or delete it. Tell the operator how to remove it manually after the experiment if desired.
- The browser may refresh its own authenticated state normally. Code must not extract refresh material or submit credentials. A later login requirement is a normal `REAUTH_REQUIRED` outcome, not a target for workaround.
- Only automated UI actions are serialized. Browser-native passive subresource concurrency is an explicit exception required for ordinary rendering; count all request starts and record observed peak concurrency.
- Every live phase fetches robots as its first in-scope browser-context request and honors the captured rules for automated catalogue paths. Non-disallow is not permission. Launch with browser background networking/update features disabled where supported; do not claim visibility into traffic outside the instrumented Playwright context.
- No automatic or manual retry is permitted after a stop. If preparation does not establish the required state, do not run discovery.
- No sensitive values may appear in terminal output, exception messages, manifests, reports, fixtures, tests, Git diff, or process command lines.
- Every accepted price retains retailer, authenticated online scope alias, source path class, observation time, currency, and field provenance. Account/service promotions remain conditional and must not be generalized.
- Weekly request estimates must separate initial shell/static load from catalogue page/data requests and must give a formula, observed inputs, assumptions, and an uncertainty label. Do not claim catalogue completeness from a sample.
- A-011: all throttling/abnormal/protection stops must classify as context/protection outcomes, never fall through to `NOT_FEASIBLE`.
- A-012: validate evidence and profile roots unconditionally, including injected/fake transports and browser adapters.
- A-013: use a documented/tested conservative robots agent-selection policy; a proper-prefix group must not be silently ignored in favor of a more permissive wildcard group.

## Network, external-action, and cost budget

| Item | Authorized limit |
|---|---|
| Default tests/replay | Zero network and zero real browser/process launch |
| Dependency acquisition | One `uv` transaction for exactly `playwright==1.62.0` into `.local/esselunga-step-00-07-01-tooling/`; PyPI only; no browser download |
| Profile preparation | One manually gated headful invocation; robots first in the instrumented browser context; maximum 200 dispatched context HTTP(S) requests; operator performs login/2FA/context selection |
| Headless discovery | One manually gated invocation; robots first in the instrumented browser context; maximum 250 dispatched context HTTP(S) requests; five sequential UI actions; three catalogue/listing pages; 20 candidates |
| Combined retailer ceiling | 450 dispatched in-scope browser-context HTTP(S) requests across both invocations; every dispatched request/redirect counts and pre-dispatch blocks are separate; no retry/rerun |
| Automated methods | Normal page/UI navigation only; no constructed request. Browser-generated read-only catalogue POST is observable only when emitted by an allowlisted UI action |
| Accounts/credentials | Existing operator account only; operator types login/2FA manually; browser profile stores session state implicitly outside the repository |
| External mutations | Dedicated profile/session creation and ordinary service/store session selection only; no account/profile/cart/order/checkout mutation |
| External messages/contacts | None |
| Direct monetary cost | EUR 0 |

Mandatory stops are robots disallow; 401/403/429; CAPTCHA/challenge; explicit bot/access denial; new-terms acceptance; login during discovery; address/profile mutation request; protected/abnormal redirect; unexpected top-level host; unexpected state-changing action; sensitive-data capture risk; abnormal response/error rate; transport/browser/process failure; profile/evidence path violation; or any request/action/page/candidate/time budget exhaustion. Record the exact stop without retry.

## Acceptance criteria

| ID | Criterion |
|---|---|
| AC1 | The complete default suite and replay pass with socket creation, DNS, subprocess/browser launch, and Playwright live entry points denied; zero network and zero real browser launch occur. |
| AC2 | Live modes refuse without the exact gate; the external dedicated profile path is validated outside the repository for real and injected adapters; no regular browser profile, cookie/storage export API, credential value, or sensitive command-line argument is used. |
| AC3 | At most one preparation and one discovery invocation can occur. Manifests prove robots first in the instrumented context, no more than 200/250 dispatched phase requests and 450 combined, separate pre-dispatch blocked-attempt counts, no more than five paced sequential actions, three pages, 20 candidates, exact stop behavior, and no retry/rerun. |
| AC4 | The result states whether the headless run reused the prepared authenticated session. An expired/invalid session is reported as `REAUTH_REQUIRED` or a more conservative protection result; it is never repaired automatically. |
| AC5 | Every accepted live candidate independently satisfies stable identity, non-empty name, positive decimal EUR price, UTC observation time, authenticated-online context alias, sanitized source class, and provenance; no missing value becomes zero, generic scope, promotion, availability, or stock. |
| AC6 | Batch/page count, total, continuation, and second-page advancement are recorded only when observed. Any weekly full-catalogue request estimate is arithmetically reproducible from recorded inputs and explicitly uncertain; otherwise it is `unknown`. No full catalogue was downloaded. |
| AC7 | Evidence/report/summary reconcile on versions, hashes, invocations, request/action/page/candidate counts, session result, scope, fields, pagination, estimate, termination, warnings, cost, and external actions. No raw authenticated content or sensitive/account/address data is retained or printed. |
| AC8 | Exactly one fixed source-result value is conservatively justified. The artifacts distinguish technical feasibility from terms, permission, official support, completeness, stability, and full-catalogue authorization. |
| AC9 | Only `playwright==1.62.0` was added to the isolated gitignored tooling environment; installed Edge/Chrome was used; no browser, paid service, proxy, CAPTCHA tool, account, terms, or global environment was created/changed; direct cost is EUR 0. |
| AC10 | Only authorized Step 0.7 paths and current plan/status fields changed during implementation; Step 0.6 remains `COMPLETE`, Step 0.2 remains `GATED` until audit routing, the summary exists, and status is `AUDIT_PENDING` with the paired audit named next. |

## Mandatory verification

Use and record exact resolved paths and versions. The observed local candidates are:

```powershell
$python = 'C:\Users\andrea.vitobello\miniconda3\python.exe'
$uv = 'C:\Users\andrea.vitobello\.local\bin\uv.exe'
$edge = 'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'
& $python --version
& $uv --version
(Get-Item -LiteralPath $edge).VersionInfo.FileVersion
```

Before dependency installation, verify prompt hashes, worktree boundaries, `.local/` ignore status, exact external profile resolution, and that no Step 0.7 evidence/invocation marker exists. Install the sole dependency into the isolated root without downloading a browser:

```powershell
& $uv venv --python $python '.local/esselunga-step-00-07-01-tooling/.venv'
& $uv pip install --python '.local/esselunga-step-00-07-01-tooling/.venv/Scripts/python.exe' 'playwright==1.62.0'
$stepPython = (Resolve-Path -LiteralPath '.local/esselunga-step-00-07-01-tooling/.venv/Scripts/python.exe').Path
& $stepPython -c "import playwright; print('playwright import ok')"
```

Do not run `playwright install`. Use the existing Edge executable. Then run all offline checks before live:

```powershell
& $stepPython -m compileall -q experiments tests
& $stepPython -m unittest discover -s tests -p 'test_esselunga_authenticated_catalogue_discovery.py' -v
& $stepPython experiments/esselunga/authenticated_catalogue_discovery.py --help
& $stepPython experiments/esselunga/authenticated_catalogue_discovery.py --offline
```

Also, before live:

1. run the full Step 0.7 suite/replay under an outer harness that denies socket construction/connection, DNS, subprocess creation, Playwright launch, and access to real browser/profile paths;
2. prove ungated prepare/discover refuse before profile/evidence creation or browser construction;
3. use fakes to prove attempted phase request 201/251 and combined request 451 are blocked before dispatch and recorded separately, and exercise action 6, page 4, candidate 21, timing, browser concurrency measurement, robots disallow/matching, 401/403/429, CAPTCHA/challenge, new terms, login loss, protected/out-of-host redirects, unexpected POST/action, malformed/oversized payload, schema drift, duplicate page/identity, transport/browser failure, and post-stop suppression;
4. prove no code path calls cookie/storage export, reads a browser database, captures headers/request bodies, takes screenshots/video/traces/HAR, injects fetch, or launches a non-dedicated profile;
5. validate the operator-supplied terms hash and record current official-policy review dates/URLs without claiming permission;
6. scan source/tests before live for credentials, tokens, cookies, header/body logging, personal paths/data, stealth/proxy/CAPTCHA packages, and account/cart/order/checkout automation.

Only if all offline checks pass, execute preparation once while the operator is present:

```powershell
$env:FOOD_MANAGER_RUN_LIVE_ESSELUNGA_AUTH = '1'
try {
    & $stepPython experiments/esselunga/authenticated_catalogue_discovery.py --prepare-profile --max-requests 200 --output-root '.local/esselunga-step-00-07-01'
} finally {
    Remove-Item Env:FOOD_MANAGER_RUN_LIVE_ESSELUNGA_AUTH -ErrorAction SilentlyContinue
}
```

If preparation establishes the non-personal authenticated catalogue state without a mandatory stop, run discovery once:

```powershell
$env:FOOD_MANAGER_RUN_LIVE_ESSELUNGA_AUTH = '1'
try {
    & $stepPython experiments/esselunga/authenticated_catalogue_discovery.py --discover --max-requests 250 --max-actions 5 --max-pages 3 --max-candidates 20 --output-root '.local/esselunga-step-00-07-01'
} finally {
    Remove-Item Env:FOOD_MANAGER_RUN_LIVE_ESSELUNGA_AUTH -ErrorAction SilentlyContinue
}
```

Never rerun either live phase. Afterward:

1. remove the gate and verify it is absent;
2. rerun all offline checks with network and process/browser launch denied;
3. reconcile evidence/result/report/summary counts and hashes without opening or traversing the external profile;
4. scan repository, terminal-safe metadata, and `.local/esselunga-step-00-07-01/` for sensitive values and forbidden raw artifacts without printing matches;
5. verify no full catalogue, HAR, trace, screenshot, video, body, HTML, cookie, token, address, postcode, or customer data was retained;
6. run `git status --short --untracked-files=all`, `git diff --check`, prompt/link/placeholder checks, and prior-artifact integrity checks;
7. report every command, warning, failure, retry (expected zero), request/action/page/candidate count, manual action, dependency download, stop, source scope, classification, cost, and external action.

## Required handoff

1. Create `docs/summary/00-07-01-esselunga-authenticated-web-catalogue-discovery.md` from `docs/summary/IMPLEMENTATION_SUMMARY_TEMPLATE.md`.
2. Record exact evidence for R1–R10 and AC1–AC10, commands/results, prompt/dependency/evidence hashes, user/manual actions, profile handling, live request/action/page/candidate counts, session reuse, batch/pagination observations, request estimate, classification, warnings/failures, direct cost, external actions, and worktree state.
3. Update only current fields in `IMPLEMENTATION_STATUS.md`: set Step 0.7 to `AUDIT_PENDING`, link this prompt, its summary, and paired audit prompt, preserve Step 0.6 `COMPLETE`, keep Step 0.2 `GATED`, and name the independent Step 0.7 audit as next.
4. Stop. Do not mark Step 0.7 complete, grant a green flag, perform the formal audit, write an audit report, create a full-catalogue or Step 0.2 successor/fix prompt, or implement any other source/application work.

## Final response

Lead with the technical outcome and exact source-result classification. State explicitly that independent audit is pending. Link the research report, summary, source, tests, and sanitized evidence metadata. State whether session reuse worked; exact requests/actions/pages/candidates; observed authenticated price scope; batch/pagination facts; weekly request estimate or `unknown`; stop condition; dependency/external actions; direct cost; sensitive-data retention result; and Git state. Do not describe the source as permitted, official, supported, stable, complete, or authorized for a weekly full-catalogue run.
