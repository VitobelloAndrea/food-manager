# Step 0.7 research — Esselunga authenticated web-catalogue discovery

## Result

The implementation source-result classification is **`BLOCKED_BY_PROTECTION`**. The sole authorized headful preparation invocation did not establish an authenticated catalogue state. After `robots.txt` and the ordinary supermarket shell loaded, the official page emitted a first-party catalogue-listing POST outside an allowlisted manual-authentication/service-context or automated catalogue action. The harness blocked that request before dispatch and stopped on `unexpected_state_changing_behavior`, as required. The operator reported that the page did not work.

No retry was made. A later request to try Chrome was refused because the frozen prompt permits exactly one preparation invocation and the one-use marker already exists. The headless discovery phase was consequently not invoked. Session reuse, authenticated EUR price scope, batch shape, pagination, continuation, promotions, catalogue total, and a weekly request estimate were not observed.

`BLOCKED_BY_PROTECTION` is the conservative fixed-vocabulary result: a mandatory safety-policy stop prevented the required observation. `NOT_FEASIBLE` would be unsupported because authenticated headless normal navigation did not complete; `REAUTH_REQUIRED` would be unsupported because preparation did not establish the required authenticated state; and neither authenticated-candidate result has any valid price candidate.

This is a technical result only. It establishes neither source permission nor official support, stability, completeness, or any database/display/retention/reuse right.

## Scope and implementation

The implementation is an isolated, one-shot Playwright harness:

- mutually exclusive `--offline`, `--prepare-profile`, and `--discover` modes;
- exact live gate `FOOD_MANAGER_RUN_LIVE_ESSELUNGA_AUTH=1`;
- separate one-use preparation/discovery markers;
- unconditional exact-root, containment, and reparse-point checks, including injected adapters;
- a dedicated browser-managed profile outside the repository, never traversed or exported;
- robots-first browser-context dispatch accounting, with redirect hops counted as requests;
- pre-dispatch blocks recorded separately from dispatched requests;
- preparation/discovery/combined request caps of 200/250/450;
- five-second sequential-action pacing and 5-action/3-page/20-candidate caps;
- first-party HTTPS navigation, protected-path and method controls, third-party/nonessential-resource blocking, and post-stop suppression;
- fail-closed typed current-EUR candidates with explicit `authenticated_online` scope and non-personal `operator_selected_context` alias;
- in-memory-only body inspection for robots and allowlisted discovery catalogue responses;
- deterministic fake replay with no socket, DNS, process, browser, or real-profile access.

No full catalogue, scheduled job, connector, API replay, injected request, mobile interface, account automation, or application work was implemented.

## Preconditions and immutable inputs

| Item | Verified value |
|---|---|
| Step 0.1 | `COMPLETE`; independent audit `PASS`; source result `NOT_FEASIBLE` |
| Step 0.6 | `COMPLETE`; independent audit `PASS`; source result `BLOCKED_BY_CONTEXT` |
| Step 0.7 before implementation | `READY`; next authorized implementation |
| Step 0.2 | `GATED` |
| Step 0.6 implementation prompt SHA-256 | `374EEDB60C40A8CB4B06C9A2C9E640084662FC033D03A61FF12C8D5E166F1D0E` |
| Step 0.6 audit prompt SHA-256 | `F190A0A281F27080437EE5F45916DE31B99047B11E2E87F198D1BDBAB81C0AB2` |
| Step 0.7 implementation prompt SHA-256 | `B465482C30F76E5565E2DE4903B105197FB5E3DA72B2291FB7B206314D7DF515` |
| Step 0.7 audit prompt SHA-256 | `7E3BF46799A69AF0FAE4C0E8B3BB3A3E342759A1F3F1F873981DE1E39AEEF2B0` |
| Operator-supplied sales-conditions bytes | `18,131` |
| Operator-supplied sales-conditions SHA-256 | `FEF9AF40F84D9C879CA9EC934A82B0C01B8C787310DB22063A842B726F15830A` |

The Step 0.6 implementation, tests, research, summary, audit report, and prior `.local` evidence were hashed/inspected before work and preserved. No Step 0.1 or Step 0.6 artifact was edited.

## Policy and rights-context review

Reviewed on 2026-09-09:

- the exact operator-supplied sales-conditions text outside the repository, plus the current Spesa Online footer linking “condizioni generali di vendita”; the supplied text makes the sales conditions and incorporated Help relevant to service use, makes prices/promotions contextual and current at order/modification time, identifies online-only promotions, and describes variable-weight and service-area limitations;
- [Esselunga privacy policy](https://www.esselunga.it/it-it/privacy/privacy/privacy-policy.html), shown as updated 2026-07-01, describing browsing and voluntarily supplied account data;
- [Esselunga cookie policy](https://www.esselunga.it/it-it/privacy/privacy/cookie-policy.html), shown as updated 2026-07-01, describing technical/session/persistent browser storage and tracking technologies;
- [Esselunga FAQ](https://www.esselunga.it/it-it/servizio-clienti/faq.html), including existing-account, 2FA/trusted-device, address/store, profile, order, and Fìdaty context relevant to keeping all such actions operator-only;
- [Italian Copyright Act Article 102-bis](https://www.normattiva.it/uri-res/N2Ls?urn%3Anir%3Astato%3Alegge%3A1941-04-22%3B633~art102bis-com5=), defining database-maker investment and extraction/re-use concepts and restricting substantial as well as certain repeated/systematic extraction;
- [EU Database Directive 96/9/EC, Articles 7–8](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A01996L0009-20190606), addressing substantial extraction/re-utilization, repeated/systematic insubstantial extraction, and lawful-user treatment of insubstantial parts.

These sources motivated minimization and the absence of a full-catalogue run. They are risk context, not legal advice or a finding of permission. No updated terms were accepted by the agent or code.

## Environment and dependency acquisition

| Component | Observed version/action |
|---|---|
| Python | `3.13.13` at `C:\Users\andrea.vitobello\miniconda3\python.exe` |
| uv | `0.11.16 (135a36367 2026-05-21 x86_64-pc-windows-msvc)` |
| Microsoft Edge used | `152.0.4191.66` |
| Google Chrome available but unused | `152.0.7977.82` |
| Playwright | exact direct requirement `playwright==1.62.0` |
| Isolated tooling | `.local/esselunga-step-00-07-01-tooling/.venv/` |
| Browser download | none; `playwright install` was not run |
| Direct cost | EUR `0.00` |

The authorized dependency work used `uv venv` followed by one `uv pip install ... 'playwright==1.62.0'` dependency transaction. It downloaded a 36.4 MiB Playwright wheel and resolved the normal transitive packages `greenlet==3.5.5`, `pyee==13.0.1`, and `typing-extensions==4.16.0`. No global environment was changed.

## Safety design and carried findings

### A-011 — protection/throttling classification

HTTP 401, 403, and 429; robots denial; challenge/access denial; abnormal response rate; and protected/abnormal redirect are terminal protection results. A no-candidate run that did not complete normally cannot fall through to `NOT_FEASIBLE`. Tests cover 429 and other terminal outcomes directly.

### A-012 — unconditional path validation

Evidence, tooling, and browser-profile roots are validated before every live/fake adapter execution. Injecting an adapter does not bypass the exact-root, containment, or reparse checks. The live profile is accepted only at the dedicated `%LOCALAPPDATA%\FoodManager\esselunga-step-00-07-01-browser-profile\` alias, outside the repository.

### A-013 — conservative robots agent selection

The parser selects the longest case-insensitive proper-prefix product group for `FoodManagerPersonalResearch`; it combines equally specific groups and uses wildcard only when no specific prefix matches. Longest path rules apply, with `Allow` winning an equal-length tie. A test proves a restrictive `FoodManager` group is not ignored in favor of a permissive wildcard.

## Offline verification

The final suite contains 55 tests. Every test runs under guards that deny `socket.create_connection`, `socket.socket.connect`, DNS resolution, `subprocess.Popen`, the Playwright live entry point, and filesystem access to the real installed browser executables and the real dedicated profile. The deterministic replay reports 0 network requests and 0 browser launches.

Covered cases include:

- exact gate and mutually exclusive modes;
- dependency absence/version mismatch;
- evidence/tooling/profile exact-root containment and reparse points;
- pre-existing evidence/profile and separate one-use markers;
- fake browser lifecycle and valid/expired session outcomes;
- robots-first order, disallow, wildcard, equal-specificity groups, longest rule, query rules, and A-013 proper prefix;
- phase attempts 201 and 251 and combined attempt 451 blocked before dispatch;
- passive request concurrency measurement and request completion/failure;
- action 6, page 4, candidate 21, five-second pacing, duplicate identity, and second-page overlap;
- 401/403/429, challenge/access denial, abnormal error rate, foreign top-level host, protected/sensitive paths, unexpected methods/POST, third-party/nonessential resources, transport failure, and post-stop suppression;
- positive decimal EUR parsing, UTC/scope/context/provenance contracts, explicit optional fields only, malformed/oversized payload, schema drift, and duplicate payload identity;
- observed total/page size/continuation and reproducible estimate formula versus `unknown`;
- forbidden browser export/capture/request-injection API absence and evidence minimization.

Final mandatory commands passed:

```powershell
& $stepPython -m compileall -q experiments tests
& $stepPython -m unittest discover -s tests -p 'test_esselunga_authenticated_catalogue_discovery.py' -v
& $stepPython experiments/esselunga/authenticated_catalogue_discovery.py --help
& $stepPython experiments/esselunga/authenticated_catalogue_discovery.py --offline
```

The same set was rerun after the live stop. The final test result was `Ran 55 tests ... OK`; replay was deterministic with three synthetic requests, two actions, two pages, 20 candidates, an advancing non-duplicate second page, and zero real external effects. Those synthetic candidates and estimate are test evidence only and are not source observations.

Ungated `--prepare-profile` and `--discover` commands each exited 2 with `live_gate_refused` before evidence/profile creation or browser construction.

## Sole live preparation invocation

The exact invocation was:

```powershell
$env:FOOD_MANAGER_RUN_LIVE_ESSELUNGA_AUTH = '1'
try {
    & $stepPython experiments/esselunga/authenticated_catalogue_discovery.py --prepare-profile --max-requests 200 --output-root '.local/esselunga-step-00-07-01'
} finally {
    Remove-Item Env:FOOD_MANAGER_RUN_LIVE_ESSELUNGA_AUTH -ErrorAction SilentlyContinue
}
```

| Field | Observation |
|---|---|
| UTC interval | `2026-09-09T16:35:46.953082Z`–`2026-09-09T16:36:49.079305Z` |
| Browser | Installed Edge `152.0.4191.66`, headful; genuine reduced major-version UA plus fixed `FoodManagerPersonalResearch/0.2` suffix |
| Requests | 22 of 200 preparation; 22 of 450 combined |
| Methods/status | 22 dispatched GET; all 22 HTTP 200; no dispatched POST |
| Redirect hops | 0 |
| Endpoint/resource classes | robots document 1; catalogue document 1; catalogue XHR 3; static script 7; static stylesheet 5; static other 1; static XHR 2; first-party-other XHR 1; first-party-other other 1 |
| Robots | First dispatched in-scope request; HTTP 200; `text`; 472 bytes; SHA-256 `C6375A5F34890301E26532A907FF3C7EBC04D3A944B6C6ACF31714636AF89643`; sampled catalogue entry path not disallowed |
| Pre-dispatch blocks | 102: 31 nonessential resources, 3 third-party scripts, 1 unexpected POST trigger, 67 post-stop suppressions |
| Blocked POST attempts | 12 catalogue-listing XHR attempts: 1 stop trigger plus 11 post-stop suppressions; none dispatched |
| Peak passive concurrency | 13 |
| Automated catalogue actions/pages/candidates | 0 / 0 / 0 |
| Manual/operator result | Browser opened and operator was instructed to enter any credentials/2FA/context only in the window; operator reported the page did not work; no successful login/2FA/context selection is claimed |
| Stop | `unexpected_state_changing_behavior`; one official-page catalogue-listing POST was refused before dispatch because no allowlisted manual-auth/service-context or automated catalogue action was active |
| Retry | 0; no Edge retry and no Chrome retry |
| Profile | Dedicated external profile created and retained; existence checked only; contents never opened, traversed, hashed, copied, exported, printed, or deleted |

The gate was removed in `finally` and verified absent.

## Discovery, price, batch, and estimate result

| Question | Result |
|---|---|
| Preparation succeeded | No |
| Headless discovery invoked | No; prohibited after unsuccessful preparation |
| Browser-managed session reused | Not tested |
| Valid current EUR candidates | 0 |
| Authenticated online price scope | Not observed |
| Unit/reference price | Not observed |
| Promotions/conditions/dates | Not observed |
| Package/brand/GTIN | Not observed |
| Online availability | Not observed; no shelf-stock inference |
| Batch boundary/count | Not observed |
| Page size/catalogue total | Not observed |
| Continuation/second-page advancement | Not observed |
| Weekly full-catalogue request estimate | `unknown`; no explicit total, page size, advancing second page, or observed per-page catalogue-request rate |

No full catalogue was requested or downloaded. The implementation formula would be `initial_shell_requests + ceil(total_count / page_size) × observed_catalogue_requests_per_page`, but none of the required live inputs was established, so applying it would be unsupported.

## Sanitized evidence and integrity

Only three JSON metadata files are retained under the gitignored Step 0.7 evidence root:

| Evidence | Bytes | SHA-256 |
|---|---:|---|
| [prepare-invocation.json](../../.local/esselunga-step-00-07-01/prepare-invocation.json) | 146 | `B9A43CC42CC0DA6FF103368BFF32D1697023637C6168FF1BC4761340097BDFFE` |
| [prepare-manifest.json](../../.local/esselunga-step-00-07-01/prepare-manifest.json) | 42,607 | `4E83591F22105B572BB689809AA557B73CAB70C2C19BB907FD9D6F297D518D79` |
| [implementation-result.json](../../.local/esselunga-step-00-07-01/implementation-result.json) | 2,306 | `3CFC2611AABABFCC547758446488F95CD1FEA085BA2557D970F32BCC57DCB461` |

The manifest contains only request/category counts, UTC times, methods, sanitized host/path/resource classes, query-parameter names without values, status/content classes, robots byte/hash metadata, caps, peak concurrency, stop/retry metadata, and zero candidates. There is no discovery marker or manifest.

Tracked implementation integrity before handoff:

| File | Bytes | SHA-256 |
|---|---:|---|
| `experiments/esselunga/authenticated_catalogue_discovery.py` | 78,792 | `998CF38CB9C0583EE2392FF224C3703414112044A64D47AF0C09BE924006B699` |
| `experiments/esselunga/requirements-authenticated-catalogue-discovery.txt` | 19 | `CFA2186C0470FEAC813F1AC67C71E54A53021EC949026946255874958D245E82` |
| `tests/test_esselunga_authenticated_catalogue_discovery.py` | 43,794 | `6DE65108623D7AEE6AC1419879D9AC602B9DFE3C14C2ECB15B13584A7982DD66` |

The live invocation ran the immediately preceding source/test revisions with SHA-256 `4D4AC924E75FDF659A277BD885090DC29A259EC519273BDD6C64B4499561F6E4` and `4D73DB1CC31A124ABB272B31B17176F7493A026C4FDD75815E28993872C3E0D9`. After observing that the browser remained open while all post-stop traffic was already being suppressed, the implementation added a polling-boundary stop check and a regression test; no second live invocation was made. The final hashes above identify the audit handoff.

No raw authenticated response body, HTML, HAR, trace, video, screenshot, header, request body, credential, 2FA value, cookie, token, browser storage, personal URL, address/postcode, account/customer datum, order/list/cart datum, or browser-profile content was retained. The only raw bytes examined and represented by hash/length were public `robots.txt`; preparation response bodies were not inspected.

## Failures, retries, warnings, and deviations

- The first composite version preflight stopped because the optional Windows `py` launcher is not installed. The required explicit Python executable was available at 3.13.13; the preflight was rerun without `py` and passed.
- Initial local test iteration: 48 tests produced one regex error and one abnormal-rate assertion failure; both implementation defects were corrected. The next run exposed one response-count ordering failure, which was corrected; 48/48 then passed.
- The suite was expanded to 53 tests. An auxiliary inline outer-harness command had a PowerShell/Python quoting `SyntaxError` before tests executed. No external action occurred. Denial was moved into the test base.
- The first exact-path-denial run blocked temporary fake profile paths too broadly and produced three offline failures. The guard was narrowed to exact real browser/profile paths; the full suite then passed.
- Post-live safety hardening added an explicit operator-wait polling-boundary stop check so the UI exits promptly once a route callback has already suppressed traffic, plus fail-closed rejection of URL/email/home-path/auth-shaped candidate strings while query values/fragments remain discarded. Two regression tests brought the final suite to 55 tests; 55/55 passed. The evidence remains from the sole earlier invocation and its executed source hash is recorded above; no live retry occurred.
- An informational `python -m pip --version` check failed because the uv-created environment intentionally contains no pip module. It performed no install. `uv pip freeze --python $stepPython` succeeded and showed the exact direct Playwright requirement plus three normal transitive packages.
- The first final evidence-scan tool wrapper had a JavaScript quoting `SyntaxError` before the PowerShell scan started. The corrected scan then passed with three allowed JSON files, 22 requests, 102 blocks, zero candidates/raw authenticated bodies/secret patterns/forbidden artifacts, no discovery marker, and no live gate.
- The live preparation exited 2 at the mandatory `unexpected_state_changing_behavior` stop. Live retries were zero.
- The operator requested a Chrome retry after the stop. It was not executed because it conflicts with the frozen one-preparation/no-retry invariant and existing marker.
- `git diff --check` reports the already documented Markdown trailing-double-space hard breaks and LF-to-CRLF future-normalization warnings in the dirty governance/status files. No line-ending normalization was performed.
- The source and tests intentionally contain safety terms and in-memory `response.body()` calls for public robots and allowlisted discovery catalogue responses. Static review confirmed absence of header/request-body capture, session export, injected fetch, screenshots/HAR/trace/video, stealth/proxy tooling, or account/cart/order/checkout automation.

There was no live scope deviation: one authorized preparation was attempted, stopped, and not retried; discovery was correctly skipped.

## Privacy, security, cost, and external actions

- Credential/2FA handling: operator-only in the dedicated browser. Code checks only whether a password control is visible and never reads its value.
- Browser state: browser-managed only in the retained external profile; no export or replay by code.
- Accounts/terms: no account was created and no terms were accepted by the agent/code. The existing-account claim comes from the operator.
- Retailer actions: one headful first-party browsing invocation, 22 dispatched GETs, no dispatched POST, no cart/order/checkout/payment/profile/address mutation, and no discovery.
- Other network actions: one PyPI dependency transaction and read-only review of the named official policy/legal sources. No third party was messaged or contacted.
- Browser downloads, paid/free-trial services, proxies, CAPTCHA tools, commits, pushes, deployments, and publication: none.
- Direct monetary cost: exactly EUR `0.00`.

The external profile remains available for audit-state verification but must not be traversed. If the operator later wants to remove it, close all associated Edge processes and delete `%LOCALAPPDATA%\FoodManager\esselunga-step-00-07-01-browser-profile\` manually; this implementation did not delete it.

## Conclusion and routing

Step 0.7 is ready for independent audit with source result `BLOCKED_BY_PROTECTION`. It does not satisfy the Step 0.2 technical gate, and Step 0.2 remains `GATED`. The only next authorized action is the fresh independent audit defined by `docs/audit/00-07-01-esselunga-authenticated-web-catalogue-discovery-audit.md`.
