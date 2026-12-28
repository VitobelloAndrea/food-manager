---
artifact: implementation_summary
framework_version: "1.0"
workflow: "WORKFLOW.md"
step_id: "0.7"
step_name: "Esselunga authenticated web-catalogue discovery experiment"
cycle: "initial"
implementation_prompt: "docs/prompt/00-07-01-esselunga-authenticated-web-catalogue-discovery.md"
audit_prompt: "docs/audit/00-07-01-esselunga-authenticated-web-catalogue-discovery-audit.md"
status: "READY_FOR_AUDIT"
completed_on: "2026-09-09"
code_reference: "unversioned/uncommitted worktree"
source_result: "BLOCKED_BY_PROTECTION"
direct_cost_eur: "0.00"
---

# Implementation summary — Step 0.7: Esselunga authenticated web-catalogue discovery experiment

## Outcome

The bounded experiment and its safety/test harness are implemented and ready for independent audit. The exact source-result classification is **`BLOCKED_BY_PROTECTION`**.

The sole authorized Edge preparation invocation fetched and evaluated `robots.txt` first, then loaded the ordinary supermarket shell. The page emitted a first-party catalogue-listing POST while no allowlisted manual-auth/service-context or automated catalogue action was active. The harness refused that attempted request before dispatch and stopped on `unexpected_state_changing_behavior`. The operator reported that the page did not work. Preparation did not establish an authenticated catalogue state, so the headless discovery phase was not invoked and no retry—including the later requested Chrome retry—was permitted.

There were 22 dispatched GETs, zero redirects, 102 pre-dispatch blocks, peak passive concurrency 13, zero automated actions, zero listing pages, zero accepted candidates, and zero live retries. Session reuse was not tested; authenticated price scope and batch/pagination facts were not observed; the weekly full-catalogue request estimate is `unknown`.

Independent audit is pending. This result is not a permission, official-support, stability, completeness, or reuse-right determination.

## Scope delivered

Delivered:

- isolated Step 0.7 source and exact direct dependency pin;
- mutually exclusive offline/preparation/discovery modes and exact live gate;
- one-use invocation markers, unconditional path/profile guards, request/action/page/candidate/time budgets, robots policy, request ledger, sanitization, stop/classification logic, candidate parser, batch/pagination observation, and estimate contract;
- deterministic fake replay and 55 guarded offline tests;
- one authorized headful Edge preparation attempt and privacy-minimized local metadata;
- research report, summary, and current status handoff.

Not delivered because the mandatory preparation stop prohibited it: successful authentication preparation, headless discovery, live candidates, batch/pagination sampling, or a numeric weekly estimate. No full-catalogue extraction, production connector, scheduled job, application/other-retailer work, audit report, successor prompt, commit, push, deploy, publication, or third-party contact was performed.

## Requirement evidence

| Requirement | Implementation status | Evidence |
|---|---|---|
| R1 | Implemented; live prep consumed once, discovery not invoked | CLI mutually exclusive modes, exact gate, separate marker guards; `prepare-invocation.json`; ungated commands refused; one-use fake lifecycle tests |
| R2 | Implemented | Exact external-profile guard, reparse/containment tests, browser-managed persistent profile only, forbidden export-call scan; external profile existence checked but contents never traversed |
| R3 | Implemented | Structural 200/250/450 limits; tests block attempts 201/251/451 pre-dispatch; 5-second action pacing and 5/3/20 caps; live manifest records 22 requests, 102 blocks, peak concurrency 13 |
| R4 | Implemented and exercised | Conservative robots tests; live robots first; 401/403/429/challenge/redirect/login/terms/mutation/abnormal/transport/post-stop tests; live mandatory stop with no retry |
| R5 | Implemented | HTTPS/Esselunga/top-level/path/method route policy; third-party and nonessential pre-dispatch blocks; query-name-only descriptors; hostile URL and forbidden-call tests |
| R6 | Implemented; live observation unavailable | Synthetic explicit counts/continuation, duplicate/second-page and estimate tests; live result correctly reports all batch/pagination inputs and estimate as `unknown` |
| R7 | Implemented; no live candidate | Typed Decimal/EUR/UTC/identity/provenance/authenticated-scope contract; optional fields explicit only; ordinary/hostile/schema/duplicate tests; zero retained live candidates |
| R8 | Implemented and exercised | Three sanitized JSON metadata files only; live manifest contains counts/classes/status/robots hash/stop; post-live privacy scan; no raw authenticated content or sensitive state |
| R9 | Implemented | Final 55/55 suite passes with socket creation/connect, DNS, subprocess, Playwright entry point, installed-browser path, and real-profile path denied; deterministic replay has zero network/browser launches |
| R10 | Implemented | This summary, research report, status, version/hash/count/cost/external-action reconciliation, and explicit A-011/A-012/A-013 carry-forward |

## Acceptance evidence

| Criterion | Implementation evidence |
|---|---|
| AC1 | Compile, 55/55 final guarded tests, help, and deterministic replay passed after live; pre-live guarded suite also passed; default tests performed no network or browser launch. |
| AC2 | Exact gate and profile/evidence/tooling path tests pass for real/injected adapters; ungated live commands refuse before any creation; no session export or normal profile used. |
| AC3 | One preparation marker exists; no discovery marker exists; robots was first; 22/200 preparation and 22/450 combined requests; 102 blocks; 0/5 actions, 0/3 pages, 0/20 candidates; retry 0. |
| AC4 | Session reuse is accurately `not_tested`; it was not automatically repaired or claimed. |
| AC5 | Candidate contract passes synthetic tests; no live candidate or unsupported price/scope inference exists. |
| AC6 | Batch/total/page/continuation were not observed; the estimate is `unknown`; no full catalogue was downloaded. |
| AC7 | Evidence, research, summary, and status reconcile; privacy scan found no retained sensitive/account/address or raw authenticated material. |
| AC8 | `BLOCKED_BY_PROTECTION` is conservatively justified by the mandatory safety stop; the artifacts separate technical outcome from rights/support. |
| AC9 | Exact direct pin installed in isolated gitignored tooling using installed Edge; no browser download/paid service/proxy/account/terms/global change; EUR 0.00. |
| AC10 | Only Step 0.7 authorized paths/current status fields changed by this implementation; Step 0.6 remains `COMPLETE`, Step 0.2 remains `GATED`, and independent audit is next. |

## Files changed

### Step 0.7 implementation

- `experiments/esselunga/authenticated_catalogue_discovery.py`
- `experiments/esselunga/requirements-authenticated-catalogue-discovery.txt`
- `tests/test_esselunga_authenticated_catalogue_discovery.py`
- `docs/research/00-07-01-esselunga-authenticated-web-catalogue-discovery.md`
- `docs/summary/00-07-01-esselunga-authenticated-web-catalogue-discovery.md`
- current fields in `IMPLEMENTATION_STATUS.md`

### Gitignored local state

- `.local/esselunga-step-00-07-01-tooling/.venv/`: isolated Python/Playwright tooling;
- `.local/esselunga-step-00-07-01/prepare-invocation.json`: one-use preparation marker;
- `.local/esselunga-step-00-07-01/prepare-manifest.json`: sanitized live request/stop metadata;
- `.local/esselunga-step-00-07-01/implementation-result.json`: reconciled classification metadata;
- `%LOCALAPPDATA%\FoodManager\esselunga-step-00-07-01-browser-profile\`: retained external browser-managed profile, never evidence and never traversed.

### Preserved unrelated/pre-existing worktree changes

The initial worktree already contained modified `IMPLEMENTATION_PLAN.md` and `IMPLEMENTATION_STATUS.md`, plus untracked Step 0.6 source/test/research/summary/audit files and the frozen Step 0.7 prompt pair/next-chat prompt. Those changes belong to the operator/prior audited work and were preserved. No Step 0.1/0.6 artifact or prior `.local` evidence was edited.

## Design and contract decisions

- Parser/evidence implementation version: `esselunga-authenticated-catalogue-discovery/0.1.0`; evidence schema 1.
- Installed Edge default reduced-version UA shape is retained with fixed suffix `FoodManagerPersonalResearch/0.2`; no automation concealment or build spoofing.
- Robots group selection uses the longest proper-prefix match for the product token and combines equal specificity; this closes A-013. Wildcard is fallback only.
- Request/profile/evidence guards run before injected adapters too, closing A-012.
- HTTP 429 and all mandatory protection/abnormal stops cannot become a normal no-price result, closing A-011.
- Every dispatched request/redirect hop consumes budget; pre-dispatch blocks do not. Passive rendering concurrency is measured rather than serialized.
- Manual preparation POST is restricted to authentication/service-context/ordinary first-party classes after robots and initial catalogue navigation; discovery POST is allowed only during a named read-only catalogue/pagination UI action. The live page violated this narrow initial-state boundary, so fail-closed behavior was correct.
- Evidence contains host class, path class, resource class, method, query names only, and response status; it never retains path/query values, fragments, headers, request bodies, personal URLs, or session material.
- Candidate records require stable listing ID, non-empty name, positive `Decimal` current price, explicit EUR, UTC time, retailer, `authenticated_online` scope, `operator_selected_context`, source class, and field provenance. Optional fields remain null unless explicit. Availability is not shelf stock.
- A numeric weekly estimate requires an explicit total and page size plus a non-overlapping advancing second page. Otherwise it is `unknown`.

## Verification evidence

| Command/check | Mode | Result | Exact output/evidence summary |
|---|---|---|---|
| Frozen prompt/attachment hashes | Offline/read-only | Pass | Step 0.6 `374E...F1D0E` / `F190...0AB2`; Step 0.7 `B465...F515` / `7E3B...F2B0`; terms 18,131 bytes / `FEF9...830A` |
| `uv venv --python $python ...` | Isolated local | Pass | Python 3.13.13 environment under Step 0.7 tooling root |
| `uv pip install --python ... 'playwright==1.62.0'` | One dependency transaction | Pass | Playwright 1.62.0, 36.4 MiB wheel; three normal transitive packages; no browser download |
| `-m compileall -q experiments tests` | Offline | Pass before/after live | No output/errors |
| `-m unittest discover ... -v` | Offline/outer denial guards | Pass before/after live | Final `Ran 55 tests ... OK`; socket, DNS, subprocess, Playwright launch, real browser, and real profile denied |
| `... --help` | Offline | Pass before/after live | Three exclusive modes and bounded flags displayed |
| `... --offline` | Synthetic replay | Pass before/after live | 3 fake requests, 2 actions, 2 pages, 20 synthetic candidates; zero network/browser launches |
| Ungated prepare/discover | Offline refusal | Pass | Both exit 2 `live_gate_refused`; evidence/profile absent at pre-live check |
| Static forbidden API scan | Offline/read-only | Pass | No cookie/storage export, headers/request body, context request client, injected evaluation/fetch, HAR/trace/video/screenshot, stealth/proxy or mutation automation calls |
| Live `--prepare-profile ...` | Headful/browser | Mandatory stop | Exit 2; 22 GET, 0 redirects, 102 pre-dispatch blocks, peak 13, 0 action/page/candidate, `unexpected_state_changing_behavior` |
| Post-live privacy/evidence reconciliation | Offline/read-only | Pass | Three JSON metadata files; no raw/sensitive artifact; discovery marker absent; gate absent; external profile not traversed |
| `git diff --check` | Offline/read-only | Warning | Known Markdown trailing-double-space hard breaks and LF-to-CRLF warnings in dirty governance/status files; no normalization performed |

Implementation-time versions: Python `3.13.13`; uv `0.11.16`; Playwright `1.62.0`; Edge used `152.0.4191.66`; Chrome available but unused `152.0.7977.82`.

## Live requests and source evidence

| Field | Value |
|---|---|
| Live run performed | Yes: one preparation; no discovery |
| Manual gate used | Exact `FOOD_MANAGER_RUN_LIVE_ESSELUNGA_AUTH=1`, removed afterward |
| UTC start/end | `2026-09-09T16:35:46.953082Z` / `2026-09-09T16:36:49.079305Z` |
| Total HTTP requests | 22 dispatched GET of 200 preparation and 450 combined; 0 redirect hops; 102 blocked attempts |
| Hosts and endpoint classes | HTTPS Esselunga first party only dispatched: robots, catalogue, static asset, first-party other; three third-party script attempts blocked |
| Status/content types | All 22 dispatched responses HTTP 200; robots classified text; other preparation bodies/headers not captured |
| Location/service context | Not established or retained; only non-personal alias contract exists |
| Browser-native passive concurrency | Peak 13 |
| Actions/pages/candidates | 0 / 0 / 0 |
| Session persistence | Not tested |
| Authenticated price scope | Not observed |
| Batch/pagination | Not observed |
| Weekly request estimate | `unknown` |
| Cache/replay behavior | Browser-managed profile retained; no session export/replay; no live retry; synthetic replay only offline |
| Stop condition encountered | `unexpected_state_changing_behavior` on first pre-dispatch-blocked catalogue-listing POST |
| Raw retention | Public robots bytes inspected in memory; no raw body retained; sanitized metadata only |

Evidence hashes at creation: preparation marker `B9A43CC42CC0DA6FF103368BFF32D1697023637C6168FF1BC4761340097BDFFE`; preparation manifest `4E83591F22105B572BB689809AA557B73CAB70C2C19BB907FD9D6F297D518D79`; implementation result `3CFC2611AABABFCC547758446488F95CD1FEA085BA2557D970F32BCC57DCB461`. Final source/test/direct-requirement hashes are `998CF38CB9C0583EE2392FF224C3703414112044A64D47AF0C09BE924006B699`, `6DE65108623D7AEE6AC1419879D9AC602B9DFE3C14C2ECB15B13584A7982DD66`, and `CFA2186C0470FEAC813F1AC67C71E54A53021EC949026946255874958D245E82`, respectively. The live invocation used the immediately preceding source/test hashes `4D4AC924E75FDF659A277BD885090DC29A259EC519273BDD6C64B4499561F6E4` and `4D73DB1CC31A124ABB272B31B17176F7493A026C4FDD75815E28993872C3E0D9`; post-live changes added prompt stop polling and fail-closed personal-shape validation with regression tests, with no live retry. Exact byte counts and mapping are in the research report.

## Deviations and failed attempts

There was no live-scope deviation and no live retry. The single preparation stopped as designed; discovery was skipped.

Offline implementation iterations were recorded, not hidden: the optional `py` launcher was absent, while the required explicit Python 3.13.13 executable worked; an initial 48-test run had one regex error and one threshold failure, followed by one response-count ordering failure; all were fixed. An auxiliary inline outer-harness command failed at Python parsing because of PowerShell quote handling before it executed tests. Moving exact real-path denial into the suite first overmatched temporary fake profiles, causing three offline failures; the guard was narrowed and the suite passed. Post-live hardening added prompt stop polling and personal-shape rejection plus two regression tests, yielding final 55/55. An informational `python -m pip` command failed because uv’s environment contains no pip module; `uv pip freeze` succeeded and no second dependency transaction occurred. A final evidence-scan wrapper had a quoting syntax error before its PowerShell command ran; the corrected privacy scan passed.

The operator requested a Chrome retry after the live stop. It was refused because a second preparation would conflict with the immutable prompt, the no-retry invariant, and the retained one-use marker.

## Unresolved risks and limitations

- The live stop may reflect a conservative mismatch between the initial official UI’s automatic catalogue POST and the prompt’s requirement that browser-generated POST be tied to an allowlisted UI action. It cannot be investigated by retry in this cycle.
- No authenticated session persistence, current EUR price, price scope, promotion, batch, total, continuation, page advancement, or request estimate was established.
- `BLOCKED_BY_PROTECTION` does not satisfy the Step 0.2 technical gate.
- The external profile is a local secret store even though no successful authentication is claimed; audit must not traverse it.
- Technical reachability, an existing account, and the supplied terms do not establish permission for systematic extraction, retention, display, redistribution, commercial use, or a weekly full-catalogue run.
- Source behavior and policies can change; no stability or completeness claim is made.
- `git diff --check` warnings are inherited/documented rather than normalized to avoid rewriting unrelated worktree content.

The audit should independently verify source classification, request/block counts, one-use state, no discovery, manifest minimization, profile non-traversal, exact dependency/hashes, A-011/A-012/A-013 closure, and the absence of unsupported rights/price claims.

## Security, cost, and external actions

| Item | Result |
|---|---|
| Credential/secret scan | Pass: no retained credentials, 2FA values, cookies, tokens, headers/bodies, personal URLs, address/postcode, customer/account, order/list/cart data, or profile content |
| Accounts created or terms accepted | None by agent/code; operator’s account/acceptance pre-existed; no new acceptance claimed |
| Paid/free-trial services | None |
| Direct monetary cost | EUR 0.00 |
| External reads | Named official policy/legal pages; one PyPI dependency transaction; one bounded live Esselunga preparation |
| External writes/mutations/messages | Dedicated external browser profile created/retained; no automated account/profile/address/cart/order/checkout/payment mutation; no messages/contacts |
| Browser/proxy/CAPTCHA tooling | Installed Edge only; no browser download, stealth, proxy/VPN rotation, or CAPTCHA service |
| Git initialization/commit/push/deploy | None |

To remove the retained profile later, the operator may close associated Edge processes and manually delete `%LOCALAPPDATA%\FoodManager\esselunga-step-00-07-01-browser-profile\`. This implementation intentionally did not delete it.

## Audit handoff

- Audit prompt: `docs/audit/00-07-01-esselunga-authenticated-web-catalogue-discovery-audit.md`
- Current workflow state: `AUDIT_PENDING`
- Claims requiring particular scrutiny: exact stop/classification; one-use/no-retry enforcement; 22 dispatched versus 102 pre-dispatch blocks; no discovery/session/price/batch evidence; evidence privacy; profile non-traversal; dependency isolation; A-011/A-012/A-013.
- Expected next action: fresh independent Step 0.7 audit; no successor implementation is authorized.

## Addenda

None.
