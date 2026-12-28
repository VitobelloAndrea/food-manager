---
artifact: research_report
framework_version: "1.0"
workflow: "WORKFLOW.md"
step_id: "0.6"
step_name: "Esselunga displayable-detail follow-up experiment"
cycle: "initial"
observed_on: "2026-09-08"
source_result: "BLOCKED_BY_CONTEXT"
parser_version: "esselunga-displayable-detail-followup/0.1.0"
direct_cost_eur: "0"
---

# Research report — Step 0.6: Esselunga displayable-detail follow-up experiment

## Result

The implementation source-result classification is **`BLOCKED_BY_CONTEXT`**. The one manually gated invocation fetched `robots.txt` first, then made one request for retained code `101004`. The detail request returned HTTP 401 `application/json`, so the probe stopped immediately without retry and without requesting codes `101007`, `101008`, `101009`, or `101010`. It used **2 of 10** authorized sequential GET requests.

No current price, product candidate, currency, availability, promotion, or price scope was observed on the sampled detail surface. The classification relies on the fixed definition's “current context stop” branch: the attempted public-looking detail route returned 401. It does **not** establish that a price exists behind authentication or another context, that no public Esselunga price exists, or that this undocumented route is official, supported, permitted for systematic reuse, stable, complete, or commercially reusable.

Independent audit is pending. This report is implementation evidence, not a workflow green flag.

## Method and environment

- Repository state: existing Git repository on `main`, HEAD `539f445ae771337300a1f9c89765d741068a8a82`; Step 0.6 changes are uncommitted.
- Environment: Microsoft Windows NT `10.0.26200.0`, AMD64; Windows PowerShell `5.1.26100.9168`; time zone `W. Europe Standard Time`.
- Interpreter: `C:\Users\andrea.vitobello\miniconda3\python.exe`, Python `3.13.13`.
- Dependencies: Python standard library only; no installation, lockfile, or dependency declaration.
- Probe: [displayable_detail_followup.py](../../experiments/esselunga/displayable_detail_followup.py), parser version `esselunga-displayable-detail-followup/0.1.0`.
- Tests: [test_esselunga_displayable_detail_followup.py](../../tests/test_esselunga_displayable_detail_followup.py).
- Live gate: exact environment value `FOOD_MANAGER_RUN_LIVE_ESSELUNGA=1`, removed in `finally` immediately after the invocation.
- Transport: fixed User-Agent beginning `FoodManagerPersonalResearch/0.1`, GET only, concurrency 1, minimum two seconds between request starts, hard ceiling 10, no automatic or manual retries.
- Scope exclusions: no account, credential, cookie, token, address, postcode, store selection, session bootstrap, POST, search, sitemap, landing page, bundle, other endpoint, other host, third party, browser automation, proxy, CAPTCHA service, or paid service.

### Frozen prompt integrity

| Artifact | SHA-256 |
|---|---|
| [Implementation prompt](../prompt/00-06-01-esselunga-displayable-detail-follow-up.md) | `374EEDB60C40A8CB4B06C9A2C9E640084662FC033D03A61FF12C8D5E166F1D0E` |
| [Paired audit prompt](../audit/00-06-01-esselunga-displayable-detail-follow-up-audit.md) | `F190A0A281F27080437EE5F45916DE31B99047B11E2E87F198D1BDBAB81C0AB2` |

Both hashes were reproduced before the `READY` to `IN_PROGRESS` transition, again before live access, and after the live invocation.

## Retained-code selection basis

The five fixed codes were not rediscovered. The probe read only retained Step 0.1 manifest metadata and required each manifest's first five `product_detail` ledger URLs to yield the exact ordered tuple `101004`, `101007`, `101008`, `101009`, `101010` before constructing the live evidence writer or transport.

| Retained metadata | SHA-256 | First five product codes |
|---|---|---|
| `.local/esselunga-step-00-01-01/manifest.json` | `C708A12276EE125C91FCE5FA1DAD9EC79A07ADEBF44C673D9EA975FE8B5D91D3` | `101004, 101007, 101008, 101009, 101010` |
| `.local/esselunga-step-00-01-02/manifest.json` | `FF96D1328B53A871C4BB124222221CC53CD60F2D7CEAB6DF544F6991F0C8B3B4` | `101004, 101007, 101008, 101009, 101010` |

Missing, malformed, hash-mismatched, or differently ordered retained metadata fails before output-root creation and transport. Both prior evidence roots were read only and remained unchanged.

## A-008 and A-009 carry-forward

### A-008 — robots agent matching

The follow-up does not inherit Step 0.1's minimum-prefix behavior. It uses a deliberate, conservative **case-insensitive exact-product-token-only** policy. A group for `FoodManagerPersonalResearch` is specific; every proper prefix, including `food`, `foodmanager`, and `foodmanagerpersonal`, is not specific and falls back to `*`. Multiple exact-token groups are combined. Within selected groups, the longest matching path rule wins and `Allow` wins a specificity tie.

Offline hostile tests cover exact-token case variation, every representative proper prefix, generic collision tokens, wildcard fallback, empty `Disallow`, wildcard patterns, end anchoring, longest path precedence, and allow/disallow ties. The policy and its consequence are present in the machine-readable manifest.

### A-009 — extraction counts

No application bundle was read or extracted in Step 0.6, and no route-literal or extracted-token count is reported. Therefore there is no extraction expression or raw/unique normalization count to reproduce for this cycle.

## Offline and safety verification

The default replay is an embedded, minimized synthetic dataset. It exercises ordinary nested detail data, Italian decimal syntax, optional fields, duplicate identity, and a missing price. It deterministically returns 2 accepted synthetic candidates, 2 rejections, and 0 network requests; it is parser evidence only and contributes nothing to the source classification.

The final suite contains 39 tests. It covers:

- exact live gate and refusal before retained-evidence read, output creation, or transport construction;
- exact retained hashes/code order and invalid-evidence refusal;
- robots-first structure, exact-agent policy, wildcard fallback, longest path matching, disallow, and A-008 collision cases;
- GET-only fixed host/path/codes, request 11 refusal, one direct attempt per code in `run_live`, sequential pacing, and permitted redirect accounting;
- 401/403/429, all declared CAPTCHA/challenge markers, protected/out-of-host/query/missing/code-changing/loop redirects, abnormal HTTP, shell/non-JSON/empty/malformed/oversized responses, transport errors, and post-stop suppression;
- positive Decimal EUR, locale parsing, missing/zero/negative/float/non-finite prices, source identity, UTC, explicit scope, provenance, duplicates, and non-inferred availability;
- manifest/result/body reconciliation and conservative classification.

An outer harness denied socket construction, `socket.create_connection`, and DNS resolution while running the full 39-test suite, replay, and ungated live check. Final result: 39 tests successful; 0 socket-creation attempts; 0 connection attempts; 0 DNS attempts; replay requests 0; ungated live exit 2; ungated output root absent.

## Robots decision

Request 1 fetched `https://spesaonline.esselunga.it/robots.txt`. It returned HTTP 200 `text/plain`, 472 bytes, SHA-256 `C6375A5F34890301E26532A907FF3C7EBC04D3A944B6C6ACF31714636AF89643`. The captured file contained one wildcard group and 15 allow/disallow rules. Under the exact-product-token policy, `*` was selected. The fixed detail path for `101004` was evaluated after robots capture and was not disallowed.

This decision means only that the captured robots rules did not prohibit that path for this user-agent selection. It is not permission, official support, a reuse right, or evidence of production fitness.

## Live request evidence

Authoritative local evidence is gitignored at [manifest.json](../../.local/esselunga-step-00-06-01/manifest.json) and [result.json](../../.local/esselunga-step-00-06-01/result.json). The invocation began `2026-09-08T20:36:16.925695Z` and ended `2026-09-08T20:36:19.025766Z`.

| # | UTC request start | Method / sanitized path class | HTTP / content | Bytes | Redirect | Response / stop | Payload SHA-256 |
|---:|---|---|---|---:|---|---|---|
| 1 | `2026-09-08T20:36:16.925822Z` | GET `/robots.txt` (`robots`) | 200 `text/plain` | 472 | none | `robots_policy` / none | `C6375A5F34890301E26532A907FF3C7EBC04D3A944B6C6ACF31714636AF89643` |
| 2 | `2026-09-08T20:36:18.951707Z` | GET `/commerce/resources/displayable/detail/code/101004` (`displayable_detail`) | 401 `application/json` | 310 | none | `access_denied` / `http_401` | `BD212794646A26D8EDB8CE35DB5296EFF56211EC9C98C7483C2D2CFFF39993E5` |

The adjacent request-start interval was `2.025885` seconds. Both rows were live/cache-miss observations, both used GET, and neither URL contained a query or fragment. There was no redirect, retry, fan-out, or request for another code. The 401 body remains local; the report records only its status/content class, byte count, and hash, not its contents or headers.

### Evidence reconciliation

| Artifact | Bytes | SHA-256 |
|---|---:|---|
| `.local/esselunga-step-00-06-01/manifest.json` | 3,554 | `1CF8F4D327F13126B38BACEAAEDA747C67C400E5E2F1BD82CA9160BE36028C45` |
| `.local/esselunga-step-00-06-01/result.json` | 1,921 | `B54652EFE3B10D44359C35EE915644799329521282AA08B0EB123B49420F7AF5` |
| `.local/esselunga-step-00-06-01/responses/01-robots.body` | 472 | `C6375A5F34890301E26532A907FF3C7EBC04D3A944B6C6ACF31714636AF89643` |
| `.local/esselunga-step-00-06-01/responses/02-displayable_detail.body` | 310 | `BD212794646A26D8EDB8CE35DB5296EFF56211EC9C98C7483C2D2CFFF39993E5` |

The two ledger rows reconcile to two retained bodies with zero request-number, file-count, byte-count, or payload-hash mismatches. Manifest and result agree on 2 used / 10 authorized, code `101004`, zero candidates, `http_401`, and `BLOCKED_BY_CONTEXT`.

## Response, parsed fields, and scope

HTTP 401 is a mandatory pre-parse stop. The response was classified as an access denial, retained locally, and not passed to the candidate mapper. Therefore `mappings_examined`, accepted candidates, and rejections are all 0. No absent value was converted to zero, `available`, or a price observation.

| Field | Accepted live count (of 0) | Interpretation |
|---|---:|---|
| Stable listing/product identity | 0 | The requested retained path code is evidence of what was attempted, not an accepted product mapping. |
| Name / brand / package | 0 | Not accepted from the 401 response. |
| Current price / currency | 0 | No current EUR price observed. |
| Unit/reference/promotion price | 0 | Not observed. |
| Promotion text/conditions | 0 | Not observed. |
| Availability | 0 | Not observed; route reachability is not availability or shelf stock. |
| Online scope / reference | 0 | No price exists to scope; `scope_types_observed` is empty. |
| Candidate UTC/provenance | 0 | Request evidence has UTC and hashes, but no candidate was created. |

The experiment established no generic-online, area, service, store, physical-shelf, loyalty, promotion, availability, or stock scope.

## Classification decision

| Fixed value | Evidence test | Decision |
|---|---|---|
| `CONNECTOR_CANDIDATE` | At least 10 valid current EUR prices plus bounded discovery/pagination | Not met: 0 prices; the fixed experiment has no discovery/pagination. |
| `PARTIAL_PUBLIC_ONLY` | At least one reproducible valid public online price | Not met: 0 prices. |
| `BLOCKED_BY_CONTEXT` | Useful price shown to require protected context, or a current context stop occurs | **Selected:** the first detail request returned current HTTP 401 and triggered the mandatory stop. No claim is made that a useful price exists behind that stop. |
| `NOT_FEASIBLE` | No reproducible price in permitted public responses without a context-stop classification | Not selected because the observed 401 meets the fixed current-context-stop branch. |

Exactly one source-result value is selected: `BLOCKED_BY_CONTEXT`. The evidence says “no price was observed on the sampled surface.” It cannot establish “no public price exists.”

## Failures, retries, warnings, and deviations

- The first edited offline suite ran 38 tests with one failure: integer `1` passed an availability membership check because Python equates `1` and `True`. The contract now requires an actual `bool`; the corrected suite passed before live access.
- After adding a distinct out-of-host redirect reason, one offline test still expected the older generic reason. The expectation was corrected; no runtime safety behavior was weakened.
- The first outer socket-denial command had Windows command-line quoting damage and exited with `SyntaxError` before loading the test module. It made no network request and wrote no repository/evidence file. The base64-encoded retry is the authoritative passing run.
- The first post-live suite found one state-dependent test that expected the live evidence root to remain empty. The test was corrected to use a temporary mocked expected root and to assert both empty-root acceptance and existing-evidence refusal. The full post-live suite then passed, and a second outer socket-denied run passed.
- The live source response itself was HTTP 401. This is the expected mandatory stop behavior, not a retried error. Codes `101007` through `101010` were intentionally skipped after the stop.
- No requirement, host, method, code set, request ceiling, access means, or cost limit was widened. No live retry or second invocation occurred.
- Git reports expected LF-to-CRLF future-normalization warnings for the modified status file and Markdown trailing-double-space hard breaks when `git diff --check` examines changed status header lines. No line-ending conversion was run.

## Risks and limitations

- The experiment did not learn the successful response contract because the first detail request returned 401. The parser is validated only against synthetic hostile/ordinary mappings.
- `BLOCKED_BY_CONTEXT` identifies a current access/context stop; it does not prove what context is required, whether a price exists behind it, or whether that context could be used within project policy.
- The route is an undocumented client implementation detail and can change or disappear without notice.
- Robots non-disallow does not establish permission. Public release/commercial rights remain deferred and unresolved.
- No price scope, field coverage, discovery, pagination, assortment coverage, freshness, availability, or stability was demonstrated.
- The historical location/store CAPTCHA boundary was not revisited and remains prohibited.
- No future monetary cost or quota dependency was introduced. Any further live experiment requires a new frozen authorization.

## Security, cost, and external actions

Direct monetary cost was exactly **EUR 0**. No account was created or used, no terms were accepted, no credential, cookie, token, address, postcode, store choice, or customer data was supplied, and no paid/free-trial, proxy, CAPTCHA, browser, or third-party service was used. External activity was exactly two read-only GET requests to `spesaonline.esselunga.it`; there were no external writes, mutations, contacts, messages, publications, deployments, Git initialization, staging, commits, or pushes.

Raw response bodies remain only in `.local/esselunga-step-00-06-01/`, which `.gitignore` excludes. No raw retailer body or catalog is tracked. The live gate is absent after the invocation.

Step 0.1 remains `COMPLETE` with audit `PASS` and `NOT_FEASIBLE`. Step 0.2 remains `GATED`. The only next action is the independent Step 0.6 audit.
