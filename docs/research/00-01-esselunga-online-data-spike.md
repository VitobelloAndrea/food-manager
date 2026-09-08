---
artifact: research_report
framework_version: "1.0"
workflow: "WORKFLOW.md"
step_id: "0.1"
step_name: "Esselunga public online-data feasibility spike"
cycle: "initial"
observed_on: "2026-09-07"
source_result: "NOT_FEASIBLE"
parser_version: "esselunga-spike/0.1.0"
direct_cost_eur: "0"
---

# Research report — Step 0.1: Esselunga public online-data feasibility spike

## Result

`NOT_FEASIBLE` for the permitted public surface tested in this bounded run.

The run reproduced public discovery metadata but no current product price. The public product sitemap contained 17,868 product URLs, including stable-looking numeric path identifiers and descriptive slugs. Five sampled, robots-allowed product URLs each returned the same 6,962-byte Angular application shell, not product fields or a current price. No accepted price candidate was produced, so no price scope, availability, promotion, ingredients, or nutrition value is claimed.

This is a technical source result for the observed run, not a statement that Esselunga has no prices, that the site is approved for extraction, or that any route is stable, licensed, complete, physical-store scoped, real-time, or commercially reusable. The earlier feasibility study recorded a CAPTCHA at the location/store-entry boundary; this implementation did not revisit or bypass that flow.

## Method and environment

- Repository reference at start: `db79998f62dd5d255e63ae1457f2e37d66f1bb97` (`db79998`, operator-created baseline). All Step 0.1 work remains uncommitted.
- Host environment: Microsoft Windows build `10.0.26200.0`, x64; PowerShell `5.1.26100.9168`; `W. Europe Standard Time`.
- Interpreter: `C:\Users\andrea.vitobello\miniconda3\python.exe`, Python `3.13.13`.
- Dependencies: Python standard library only; no package installation or dependency declaration.
- Probe: [experiments/esselunga/probe.py](../../experiments/esselunga/probe.py), parser version `esselunga-spike/0.1.0`.
- Replay fixture: [synthetic_catalog.json](../../experiments/esselunga/fixtures/synthetic_catalog.json), deliberately synthetic and minimized; it is parser/safety evidence, not source-result evidence.
- Live mode required the exact `FOOD_MANAGER_RUN_LIVE_ESSELUNGA=1` gate. The gate was removed immediately after the one invocation.
- The transport issued sequential `GET` requests only, with fixed User-Agent `FoodManagerPersonalResearch/0.1`, a hard ceiling of 25, and a measured minimum request-start interval of `2.000148` seconds.
- Only `spesaonline.esselunga.it` was contacted. No address, postcode, account, credential, cookie, token, POST, search engine, third party, proxy, browser automation, mobile application, cart, checkout, or retailer mutation was used.

### Frozen prompt integrity

| Artifact | SHA-256 |
|---|---|
| Implementation prompt | `4EF84F9DF1CC2DE5467AB7E63ED41CD25183BA42406AFF4805ED429F0C549EC7` |
| Paired audit prompt | `720DD63FE29C2C24D13BC339A724A19B51E2C283B88B13FB71071E3D2B8A0D0D` |

Both values were computed before the `READY` → `IN_PROGRESS` transition and reproduced after the live run.

## Robots and request policy

Request 1 fetched `https://spesaonline.esselunga.it/robots.txt` before any other live discovery. The response was HTTP 200 `text/plain`, 472 bytes, SHA-256 `C6375A5F34890301E26532A907FF3C7EBC04D3A944B6C6ACF31714636AF89643`.

The captured wildcard group disallowed drive, prior/current orders, account/user-area, search, authentication, state/free-visit parameters, supermarket/drive/reservation `visit` paths, and PDF files. It declared `sitemap_index.xml`. The probe applies longest-match wildcard/end-anchor rules, prefers a matching specific user-agent group over the wildcard group, and treats an allow tie conservatively according to the standard rule that `Allow` wins. Every non-robots request was checked before transport. All 17 recorded policy-evaluation events were allowed; the count exceeds the 14 non-robots requests because safe redirect destinations were checked both before redirect recursion and on the resulting request. This duplicate policy logging did not duplicate HTTP traffic.

No disallowed path was requested. A disallow would have stopped the whole run before transport. HTTP 401, 403, 429, CAPTCHA/challenge content, protected/out-of-host redirect, abnormal response, oversized body, transport error, or exhausted budget would also have stopped without retry or identity change. No stop condition occurred in this run.

## Live request ledger

Authoritative local evidence remains gitignored at [manifest.json](../../.local/esselunga-step-00-01-01/manifest.json) and [result.json](../../.local/esselunga-step-00-01-01/result.json). The run started `2026-09-07T13:47:50.695742Z`, ended `2026-09-07T13:48:20.254244Z`, made 15 of the permitted 25 requests, and used no cache for the live responses. Redirects were followed explicitly and counted as separate requests. URLs below contain scheme, host, and path only.

| # | UTC request start | Path/class | HTTP/content | Bytes | Redirect | Payload SHA-256 |
|---:|---|---|---|---:|---|---|
| 1 | `2026-09-07T13:47:50.695804Z` | `/robots.txt` (`robots`) | `200 text/plain` | 472 | none | `C6375A5F34890301E26532A907FF3C7EBC04D3A944B6C6ACF31714636AF89643` |
| 2 | `2026-09-07T13:47:52.696190Z` | `/` (`landing`) | `301`, no content type | 0 | same-host safe | `E3B0C44298FC1C149AFBF4C8996FB92427AE41E4649B934CA495991B7852B855` |
| 3 | `2026-09-07T13:47:54.696338Z` | `/commerce/` (`landing`) | `302 text/html` | 309 | same-host safe | `C81D884686C69542DD565F9A141D30B7EFDB1F3755DF016602A7293DD7A07AD7` |
| 4 | `2026-09-07T13:47:56.696645Z` | `/commerce/nav/onboarding` (`landing`) | `301`, no content type | 0 | same-host safe | `E3B0C44298FC1C149AFBF4C8996FB92427AE41E4649B934CA495991B7852B855` |
| 5 | `2026-09-07T13:47:58.697399Z` | `/commerce/nav/supermercato` (`landing`) | `200 text/html` | 6,962 | none | `E30BDAA3B9E12A5C357318802D904981A479814086A8243A63263854657B96D0` |
| 6 | `2026-09-07T13:48:00.697865Z` | `/ng-app/libs/angular-1.8.2.min.js` (`static_asset`) | `200 application/javascript` | 571,658 | none | `882AD9FAD42654A58E101653E0745A9079D4B282A95ED374CD8ADD17E8729101` |
| 7 | `2026-09-07T13:48:02.698309Z` | `/ng-app/libs/hammer.min.js` (`static_asset`) | `200 application/javascript` | 32,513 | none | `B813C3F73614B8069C31585D9220489DAB85738CCBD07D54F2CAFF355171DCE5` |
| 8 | `2026-09-07T13:48:04.698720Z` | `/sitemap_index.xml` (`sitemap`) | `200 application/xml` | 516 | none | `C14838DBFCC6CAB8F2B82A99E1BAAD53CD6CFB66297C067BBE279B2D9ED8DA11` |
| 9 | `2026-09-07T13:48:06.699100Z` | `/commerce/nav/supermercato/customer-faq` (`public_page`) | `200 text/html` | 6,962 | none | `E30BDAA3B9E12A5C357318802D904981A479814086A8243A63263854657B96D0` |
| 10 | `2026-09-07T13:48:08.699546Z` | `/sitemap_product.xml` (`sitemap`) | `200 application/xml` | 4,703,085 | none | `072D50647FB65FFA5CCDF8B30827C64D191063FBE39A209ADA4BFF1FBD763C4C` |
| 11 | `2026-09-07T13:48:11.816420Z` | product `101004` (`product_detail`) | `200 text/html` | 6,962 | none | `E30BDAA3B9E12A5C357318802D904981A479814086A8243A63263854657B96D0` |
| 12 | `2026-09-07T13:48:13.816705Z` | product `101007` (`product_detail`) | `200 text/html` | 6,962 | none | `E30BDAA3B9E12A5C357318802D904981A479814086A8243A63263854657B96D0` |
| 13 | `2026-09-07T13:48:15.817187Z` | product `101008` (`product_detail`) | `200 text/html` | 6,962 | none | `E30BDAA3B9E12A5C357318802D904981A479814086A8243A63263854657B96D0` |
| 14 | `2026-09-07T13:48:17.817397Z` | product `101009` (`product_detail`) | `200 text/html` | 6,962 | none | `E30BDAA3B9E12A5C357318802D904981A479814086A8243A63263854657B96D0` |
| 15 | `2026-09-07T13:48:19.817859Z` | product `101010` (`product_detail`) | `200 text/html` | 6,962 | none | `E30BDAA3B9E12A5C357318802D904981A479814086A8243A63263854657B96D0` |

Summary: 12 HTTP 200, two 301, and one 302; eight `text/html`, two `application/javascript`, two `application/xml`, one `text/plain`, and two redirect responses without content type. Endpoint classes were one robots, four landing, two static asset, two sitemap, one public page, and five product detail requests. The minimum/maximum adjacent request-start deltas were `2.000148`/`3.116874` seconds.

## Response and parser observations

1. `/` redirected through `/commerce/`, then `/commerce/nav/onboarding`, and finally to `/commerce/nav/supermercato`. All destinations were same-host and robots-allowed.
2. The final public page was a client-rendered Angular shell. Its metadata described an online service and a large assortment, but it contained no server-rendered product or current-price record.
3. The selected static assets were the generic Angular and Hammer libraries. They contained no Esselunga product/price response contract. The application shell referenced additional first-party bundles, but the single live invocation was not extended or rerun after the bounded discovery queue completed.
4. The sitemap index exposed a product sitemap. The product sitemap contained 17,868 `<loc>` entries and supplied the five sample URLs, but no price, currency, availability, or area/service assignment.
5. The FAQ URL and all five product URLs returned byte-identical Angular shells. The product routes therefore supplied no independently reproducible product detail or price to this non-contextual HTTP probe.
6. The parser accepted zero live candidates and rejected zero mappings: no structured product mapping reached validation. It did not convert absence into zero and did not infer availability, area, or store scope.

### Live field matrix

Counts are for accepted live price candidates, not sitemap URL occurrences.

| Field | Accepted count (of 0) | Observation |
|---|---:|---|
| Source URL / retailer key | 0 | Five sitemap-selected URLs contained numeric path identifiers, but no price candidate satisfied the contract. |
| Name / brand / package | 0 | Descriptive URL slugs were not promoted into validated fields. |
| Current price / currency | 0 | No reproducible current EUR price was exposed in the responses. |
| Unit / reference / promotion price | 0 | Not exposed. |
| Promotion text or dates | 0 | Not exposed. |
| Explicit online availability | 0 | Not exposed; page reachability was not treated as availability. |
| Image URL | 0 | No accepted candidate. |
| Ingredients presence / nutrition presence | 0 | No accepted candidate. |
| Scope type / reference | 0 | Result scope is `not_applicable`; no price exists to scope. |
| UTC observation / field provenance | 0 | Request evidence has UTC times/hashes, but no candidate observation was created. |

There are no live sample price records to publish. The only tracked sample records are synthetic parser fixtures: four accepted examples exercise ordinary, promotion, explicit unavailable, and Italian-locale price cases; six explicit rejections cover missing/malformed/zero/negative price, duplicate identity, and schema drift. They are labeled `synthetic-replay-only` and cannot support a source classification.

## Classification decision

| Fixed classification | Evidence test | Result |
|---|---|---|
| `CONNECTOR_CANDIDATE` | At least 10 valid current EUR prices in one coherent public scope plus bounded discovery/pagination | Not met: 0 valid price candidates. Sitemap discovery alone is not catalog/price pagination. |
| `PARTIAL_PUBLIC_ONLY` | At least one valid reproducible public online price | Not met: 0 valid price candidates. |
| `BLOCKED_BY_CONTEXT` | Public metadata is reachable and useful current prices are proven to require a prohibited/protected context or trigger a current stop | Not selected: the redirect chain included onboarding, and earlier project research saw a context CAPTCHA, but this run did not request a prohibited flow or prove a current context-only price path. |
| `NOT_FEASIBLE` | No reproducible current product price on the permitted public surface | Met directly by all 15 request/evidence records and five sampled product paths. |

The chosen value is therefore `NOT_FEASIBLE`. This is more conservative than upgrading onboarding and historical CAPTCHA evidence into a current `BLOCKED_BY_CONTEXT` claim without a current price contract.

## Offline replay and contract evidence

The 3,585-byte synthetic fixture SHA-256 is `B592E81A32D5E3CECC2FFAD04448B9A933675DC363243C94188824217E203E4B`. Replay is deterministic and network-free: two synthetic pages, one pagination link, four accepted records, and six rejected records. The accepted contract requires source, sanitized Esselunga-owned source URL, stable retailer ID, non-empty name, positive `Decimal` current price, EUR currency, UTC observation, explicit `online_generic`/`online_area`/`unknown_online` scope, and required field provenance. Optional values remain null when missing.

The 23-test suite monkeypatches both `socket.create_connection` and `socket.socket.connect` to fail for every test class. It covers ordinary, promotion, unavailable, missing/malformed/locale/zero/negative/non-finite price, duplicate, pagination, schema drift, JSON-LD, 20-record cap, gate refusal, ceiling validation, request 26, robots disallow and precedence, 401/403/429, CAPTCHA, protected/safe redirects, interval/concurrency metadata, output-root containment, manifest sanitization, and end-to-end robots-first ordering with fakes.

Post-live mandatory verification completed with exit 0:

```text
Python 3.13.13
compileall: no output, exit 0
unittest: Ran 23 tests in 4.085s — OK
help: exit 0; advertised required offline/live modes and 1–25 ceiling
offline replay: 4 accepted, 6 rejected, 0 network requests, fixture hash reproduced
```

An explicit ungated CLI attempt exited 2 with `live mode refused`, made zero requests, and created no output root. This was an expected safety check, not a live invocation.

## Evidence integrity and privacy

| File | Bytes | SHA-256 |
|---|---:|---|
| `.local/esselunga-step-00-01-01/manifest.json` | 14,218 | `C708A12276EE125C91FCE5FA1DAD9EC79A07ADEBF44C673D9EA975FE8B5D91D3` |
| `.local/esselunga-step-00-01-01/result.json` | 2,046 | `FBC0C9F0808509C1261E1C58E5FE46D9D45CFE892F6736B8753A779B2187FFDA` |
| Tracked synthetic fixture | 3,585 | `B592E81A32D5E3CECC2FFAD04448B9A933675DC363243C94188824217E203E4B` |

Each raw-response hash appears in the request ledger and manifest. Raw bodies remain only below the gitignored `.local/` root; none is copied into this report or tracked as a fixture. `git check-ignore` confirmed the manifest is excluded by `.gitignore`.

The tracked implementation plus local evidence manifest/result/raw bodies were scanned without printing possible values. Credential-like assignment, sensitive header-value, private-key marker, and exact street-address patterns each returned 0 matches. A separate scan found 0 prohibited vendor/bypass names in implementation code and tests. The manifest contains no request/response header collection and all recorded URLs omit query and fragment values.

## Failed attempts, warnings, and limitations

- Expected gate refusal: live mode without the exact environment gate exited 2 before transport/output creation.
- Live source limitation: the five public product requests returned only the common Angular shell; no product mapping reached the price validator.
- Discovery limitation: the two automatically selected scripts were generic libraries rather than the Esselunga application bundle. The application bundle was not fetched after the process ended because only one live invocation was authorized. No second invocation or ad hoc HTTP request was made.
- Evidence-size warning: the allowed public product sitemap was 4,703,085 bytes and contained 17,868 locations. It is retained only as local raw evidence, not tracked or treated as a catalog/price payload.
- Policy-led limitation: robots-disallowed search, state/free-visit, account/auth, order, and `visit` paths were not attempted. The historical CAPTCHA boundary was not probed.
- Manifest note: safe redirect destinations create duplicate policy-evaluation entries but only one HTTP request per request-ledger row. The exact external-request count is 15.
- Local verification note: one read-only multi-file SHA-256 command hit its 10-second tool timeout after printing the first three hashes. It made no write or network request; the remaining hashes were recomputed successfully in a smaller batch with a 60-second ceiling.
- Structural-check note: the first PowerShell relative-link validator mishandled the repository-root status path because `Split-Path` returned an empty parent. It emitted argument errors, so its nominal zero-broken count was discarded. The corrected fail-fast validator checked 27 relative links and reported 0 broken.
- Git warnings: `git diff --check` exited 2 only for four trailing-double-space Markdown hard breaks in changed `IMPLEMENTATION_STATUS.md` header lines, including the pre-existing repository-reference line. Git also warned that LF will become CRLF when it next touches `.gitignore` and `IMPLEMENTATION_STATUS.md`; no conversion was performed.
- Final-scan note: the first combined sensitive-data scan used `Get-Content -Raw`, which returned null for the two zero-byte redirect bodies and caused the local-evidence phase to exit 1 after the tracked-file counts. Those partial counts were discarded. The retry used byte-safe file reads, covered every tracked Step 0.1 and local evidence file, and returned 0 for all four sensitive patterns.
- No dependency, retry, live rerun, challenge, denial, skipped mandatory offline check, cost, account, credential, or external mutation occurred.

## Maintenance and source risks

- Product routes are client-rendered and returned a shell without a public price contract in this context.
- Discovery and any useful contract may depend on mutable, undocumented frontend bundles and session/location state.
- Robots rules, redirects, sitemap shape/size, frontend asset names, client contracts, and source controls can change without notice.
- A stable-looking sitemap ID is not proven GTIN, official API support, permission, assortment completeness, or reusable product data.
- No price scope was demonstrated. An eventual online price could be generic, service-area, fulfillment, store-related, loyalty-conditional, or otherwise contextual and must not be inferred.
- The result does not establish physical shelf price, real-time availability, legal permission, production support, stability, or commercialization rights.

## Cost and external actions

Direct monetary cost was exactly EUR 0. No account was created or used, no terms were accepted, no credential or customer/personal address was supplied, and no paid/free-trial service or billing detail was used. External actions were the 15 read-only GET requests recorded above. There were no external writes, retailer contact, publication, deployment, Git initialization, stage, commit, push, or successor implementation.

Independent audit must validate the method and `NOT_FEASIBLE` classification separately. Because Esselunga is mandatory, even an audit `PASS` with this negative result requires an explicit operator decision before Step 0.2; this report does not make that routing decision.

## 2026-09-08 — fix cycle `00-01-02` additive correction

This section corrects the failed initial cycle without rewriting its historical evidence. The initial report and summary said the application bundle was not fetched because the live process had ended and only one invocation was authorized. That causal description was wrong. During the one `00-01-01` invocation, `discover_targets()` found `/ng-app/shell.min.js`, but alphabetical ordering placed it last among seven scripts and the internal two-static-asset cap discarded it while 10 of 25 authorized requests remained. The same run also had an undisclosed eight-page cap and a 20-candidate cap. Findings A-001 through A-005 in the independent audit report identify these defects.

Cycle `00-01-02` re-ran the bounded experiment once, using the same 25-request ceiling and a new gitignored evidence root. It selected the application bundle first, used all authorized requests, and retained the source-result classification `NOT_FEASIBLE`. The bundle changed the technical detail—not the result classification: it exposed unsupported client contract patterns, but the run reproduced no current price and established no online price scope.

### Corrected method, caps, and policy

| Field | Fix-cycle value |
|---|---|
| Original implementation / audit prompt SHA-256 | `4EF84F9DF1CC2DE5467AB7E63ED41CD25183BA42406AFF4805ED429F0C549EC7` / `720DD63FE29C2C24D13BC339A724A19B51E2C283B88B13FB71071E3D2B8A0D0D` |
| Fix implementation / audit prompt SHA-256 | `EBAED95C2E1AD0B0ED2B907AD884F44B21C6773BDA77403310FFC61A632306C3` / `0704379DF9FCA78A2A9EE74C56BBF040D3C05C505F1A15797E5789270D194B70` |
| Probe / manifest version | `esselunga-spike/0.1.1` / `2` |
| Live evidence root | `.local/esselunga-step-00-01-02/` |
| Total request cap | 25 for the single manually gated invocation |
| Static-asset cap | 3 requests, raised from 2; first-party/non-`libs/` scripts rank ahead of the named vendor libraries Angular, Hammer, jQuery, Remodal, Slick, and Swiper |
| Non-static page cap | 25 requests, raised from 8, but always subordinate to the invocation-wide 25-request ceiling |
| Accepted-candidate cap | 20, unchanged |
| Script-reference / sitemap declaration cap | None; every script reference and every valid same-host sitemap declaration is considered, while request and discovery caps still bound transport |
| Requests used versus authorized | **25 of 25** |
| Actual termination condition | **`request_budget_exhausted` after request 25; request 26 was never attempted** |
| Stop condition | Run-level request-budget exhaustion only; no HTTP denial, challenge, protected redirect, robots disallow, abnormal response, oversized body, or transport error |

Robots was re-fetched first and reproduced the prior 472-byte body and SHA-256 `C6375A5F34890301E26532A907FF3C7EBC04D3A944B6C6ACF31714636AF89643`. The corrected matcher selects a case-insensitive exact `FoodManagerPersonalResearch` group or an identifying prefix beginning with `FoodManager`, uses the longest matching product token, and falls back to `*`. Unrelated groups named `food`, `man`, `search`, `personal`, or `research` no longer suppress the wildcard group. Hostile offline tests cover exact match, prefix, longest match, case-insensitivity, fallback, and each named collision.

The probe intentionally transports only sanitized scheme/host/path URLs. It never emits a query string, so query-scoped robots rules such as `*state=*` and `*freevisit=*` are vacuous for this probe; an offline transport test asserts that invariant. This is a deliberate limitation, not an assumption that those rules are unimportant to a future query-capable client.

Every request URL and response body is now evaluated for context indicators. The redirect chain's `/commerce/nav/onboarding` hop was therefore retained as `onboarding_route` in the per-request and aggregate manifest fields. It does not by itself prove `BLOCKED_BY_CONTEXT`, because the run found no `price_after_context` evidence and triggered no current context stop.

### Fix-cycle request evidence

The run began at `2026-09-08T08:07:44.019264Z` and ended at `2026-09-08T08:08:40.693266Z`. The authoritative [manifest](../../.local/esselunga-step-00-01-02/manifest.json) SHA-256 is `FF96D1328B53A871C4BB124222221CC53CD60F2D7CEAB6DF544F6991F0C8B3B4`; [result.json](../../.local/esselunga-step-00-01-02/result.json) is `587BDFB4252C8517E1D940628BA76270D9B357D8B23BE3813E3FF3E1FB9E8B15`. All 25 ledger rows reconcile to exactly one retained body: zero hash, byte-count, or file-count mismatches.

| # | UTC | Class / sanitized path | HTTP / content | Bytes | Payload SHA-256 |
|---:|---|---|---|---:|---|
| 1 | `08:07:44.019397Z` | robots `/robots.txt` | 200 `text/plain` | 472 | `C6375A5F34890301E26532A907FF3C7EBC04D3A944B6C6ACF31714636AF89643` |
| 2 | `08:07:46.019822Z` | landing `/` | 301 none | 0 | `E3B0C44298FC1C149AFBF4C8996FB92427AE41E4649B934CA495991B7852B855` |
| 3 | `08:07:48.020244Z` | landing `/commerce/` | 302 `text/html` | 309 | `C81D884686C69542DD565F9A141D30B7EFDB1F3755DF016602A7293DD7A07AD7` |
| 4 | `08:07:50.020614Z` | landing `/commerce/nav/onboarding` | 301 none | 0 | `E3B0C44298FC1C149AFBF4C8996FB92427AE41E4649B934CA495991B7852B855` |
| 5 | `08:07:52.020893Z` | landing `/commerce/nav/supermercato` | 200 `text/html` | 6,962 | `E30BDAA3B9E12A5C357318802D904981A479814086A8243A63263854657B96D0` |
| 6 | `08:07:54.021495Z` | static `/ng-app/shell.min.js` | 200 `application/javascript` | 1,843,392 | `C6B65AEFBA7D26BDD105711FB3A94C179DEDDD989EA94FAB940FBED5F0118210` |
| 7 | `08:07:57.090509Z` | static `/ng-app/libs/angular-1.8.2.min.js` | 200 `application/javascript` | 571,658 | `882AD9FAD42654A58E101653E0745A9079D4B282A95ED374CD8ADD17E8729101` |
| 8 | `08:07:59.091098Z` | static `/ng-app/libs/hammer.min.js` | 200 `application/javascript` | 32,513 | `B813C3F73614B8069C31585D9220489DAB85738CCBD07D54F2CAFF355171DCE5` |
| 9 | `08:08:01.091700Z` | sitemap `/sitemap_index.xml` | 200 `application/xml` | 516 | `C14838DBFCC6CAB8F2B82A99E1BAAD53CD6CFB66297C067BBE279B2D9ED8DA11` |
| 10 | `08:08:03.092836Z` | public page `/commerce/nav/supermercato/customer-faq` | 200 `text/html` | 6,962 | `E30BDAA3B9E12A5C357318802D904981A479814086A8243A63263854657B96D0` |
| 11 | `08:08:05.093415Z` | sitemap `/sitemap_product.xml` | 200 `application/xml` | 4,701,624 | `93D4CD5653BA2621159332299717ECA32FF3BA1D22CFDB2F0EA1E84CBBCE83A8` |
| 12 | `08:08:14.524359Z` | product `101004` | 200 `text/html` | 6,962 | `E30BDAA3B9E12A5C357318802D904981A479814086A8243A63263854657B96D0` |
| 13 | `08:08:16.524846Z` | product `101007` | 200 `text/html` | 6,962 | `E30BDAA3B9E12A5C357318802D904981A479814086A8243A63263854657B96D0` |
| 14 | `08:08:18.525089Z` | product `101008` | 200 `text/html` | 6,962 | `E30BDAA3B9E12A5C357318802D904981A479814086A8243A63263854657B96D0` |
| 15 | `08:08:20.525512Z` | product `101009` | 200 `text/html` | 6,962 | `E30BDAA3B9E12A5C357318802D904981A479814086A8243A63263854657B96D0` |
| 16 | `08:08:22.527129Z` | product `101010` | 200 `text/html` | 6,962 | `E30BDAA3B9E12A5C357318802D904981A479814086A8243A63263854657B96D0` |
| 17 | `08:08:24.527345Z` | product `101012` | 200 `text/html` | 6,962 | `E30BDAA3B9E12A5C357318802D904981A479814086A8243A63263854657B96D0` |
| 18 | `08:08:26.529131Z` | product `101014` | 200 `text/html` | 6,962 | `E30BDAA3B9E12A5C357318802D904981A479814086A8243A63263854657B96D0` |
| 19 | `08:08:28.529576Z` | product `101019` | 200 `text/html` | 6,962 | `E30BDAA3B9E12A5C357318802D904981A479814086A8243A63263854657B96D0` |
| 20 | `08:08:30.529920Z` | product `101020` | 200 `text/html` | 6,962 | `E30BDAA3B9E12A5C357318802D904981A479814086A8243A63263854657B96D0` |
| 21 | `08:08:32.530562Z` | product `101021` | 200 `text/html` | 6,962 | `E30BDAA3B9E12A5C357318802D904981A479814086A8243A63263854657B96D0` |
| 22 | `08:08:34.531254Z` | product `101026` | 200 `text/html` | 6,962 | `E30BDAA3B9E12A5C357318802D904981A479814086A8243A63263854657B96D0` |
| 23 | `08:08:36.531900Z` | product `101029` | 200 `text/html` | 6,962 | `E30BDAA3B9E12A5C357318802D904981A479814086A8243A63263854657B96D0` |
| 24 | `08:08:38.532691Z` | product `101033` | 200 `text/html` | 6,962 | `E30BDAA3B9E12A5C357318802D904981A479814086A8243A63263854657B96D0` |
| 25 | `08:08:40.533097Z` | product `101035` | 200 `text/html` | 6,962 | `E30BDAA3B9E12A5C357318802D904981A479814086A8243A63263854657B96D0` |

Aggregate evidence: 22 HTTP 200, two 301, one 302; 17 HTML, three JavaScript, two XML, one plain-text, and two no-content-type responses. Endpoint classes were one robots, four landing, three static assets, two sitemaps, one FAQ/public page, and 14 product-detail pages. All 27 policy decisions were allowed. Request starts were 2.000216–9.430944 seconds apart. The product sitemap contained 17,862 locations and 17,860 product identifiers in this observation; no uniqueness is assumed across the source or across observations. All 14 product URLs again returned the same shell hash and no current price.

### Application-bundle result

The application bundle was request 6 and the first selected static asset. It was 1,843,392 bytes with SHA-256 `C6B65AEFBA7D26BDD105711FB3A94C179DEDDD989EA94FAB940FBED5F0118210`. Local, network-free inspection after the run found 175 quoted `/commerce/resources/` route patterns: 68 without an `/auth/` segment and 107 with one. The relevant non-authenticated-looking patterns include:

- GET product detail: `/commerce/resources/displayable/detail/code/{product-code}`;
- POST product-set and count resources under `/commerce/resources/displayable/productset`;
- POST search/facet and suggestion resources under `/commerce/resources/search/`;
- onboarding and area/service resources that remain context-sensitive.

These are client implementation details, not a documented or supported API. The fix-cycle budget permitted GET/HEAD only, so the POST catalog/search contracts were not invoked. Authenticated, cart, account, checkout, and protected paths were also not invoked. The GET detail pattern requires a product code, but it was identified during offline inspection only after the single run had already used its 25th request; no second invocation was made. Consequently the bundle strengthens the evidence that useful internal contracts exist, but it does not reproduce a current public price or prove that a price is obtainable without context.

### Corrected result and scope

| Fixed classification | Fix-cycle evidence | Decision |
|---|---|---|
| `CONNECTOR_CANDIDATE` | Requires at least 10 valid current EUR prices plus bounded discovery/pagination | Not met: zero accepted prices |
| `PARTIAL_PUBLIC_ONLY` | Requires at least one reproducible public online price | Not met: zero accepted prices |
| `BLOCKED_BY_CONTEXT` | Requires evidence that a useful price needs or triggers a prohibited/protected context | Not selected: `onboarding_route` was observed, but no `price_after_context` evidence or current context stop occurred |
| `NOT_FEASIBLE` | No reproducible current price on the permitted public responses observed | Selected conservatively |

The re-derived source result is `NOT_FEASIBLE`, with `scope_type: not_applicable`, zero valid candidates, and zero rejected mappings because no structured product mapping reached the validator. No generic, area, service, store, physical-shelf, promotion, or availability scope was demonstrated. This result does not claim that Esselunga lacks prices, that the client routes are permitted for systematic use, or that any observed interface is supported, stable, complete, licensed, or commercially reusable.

### Fix verification, failures, privacy, and cost

The final offline suite ran 30 tests under blocks on `socket.create_connection`, `socket.socket.connect`, and `socket.getaddrinfo`; all passed. Coverage includes the real shell from both cycles, bundle-first selection within the cap, exact/prefix/longest/fallback robots groups, all substring-collision names, query stripping, redirect-hop indicators, request 26, robots disallow, 401/403/429, CAPTCHA, protected/out-of-host/missing-location redirects, oversized and abnormal bodies, transport errors, price validation, fixture replay, manifest fields, and source classification.

The first compile after editing failed offline with an indentation error in the newly added captured-shell test; it was corrected before live access and the complete suite then passed. Several read-only PowerShell evidence helpers initially failed because of an empty pipeline element or PowerShell 5's lack of the `??` operator; each result was discarded and rerun with compatible syntax. One ungated harness returned only its precondition line, so the exact ungated CLI check was repeated and produced exit 2, `live mode refused`, no output root, and zero requests. The first outer socket-block harness had a command-line quoting `SyntaxError`; the corrected version ran all 30 tests plus replay and ungated live with zero socket attempts. No live request was retried and the gated invocation was not repeated.

Sensitive-data scans over 34 repository files and both local evidence roots (44 files) found zero credential-like assignments, sensitive header values, private-key markers, exact street-address patterns, or high-entropy token assignments. No `.body` file is tracked; `.gitignore` excludes `.local/`. The live gate was removed. No account, credential, cookie, session value, exact address, postcode, paid/free-trial service, proxy, CAPTCHA solver, browser automation, mobile API, retailer contact, external write, publication, deployment, stage, commit, or push was used. External activity was exactly the 25 read-only GET requests above. Direct monetary cost remained EUR 0.

Independent fix audit is required. This additive correction does not grant a green flag, mark Step 0.1 complete, or request the operator decision that a negative result on mandatory Esselunga would eventually require.
