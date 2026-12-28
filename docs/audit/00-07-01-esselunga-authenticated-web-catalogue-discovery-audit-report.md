---
artifact: audit_report
framework_version: "1.0"
workflow: "WORKFLOW.md"
step_id: "0.7"
step_name: "Esselunga authenticated web-catalogue discovery experiment"
cycle: "initial"
audit_prompt: "docs/audit/00-07-01-esselunga-authenticated-web-catalogue-discovery-audit.md"
implementation_prompt: "docs/prompt/00-07-01-esselunga-authenticated-web-catalogue-discovery.md"
implementation_summary: "docs/summary/00-07-01-esselunga-authenticated-web-catalogue-discovery.md"
audited_on: "2026-09-09"
verdict: "PASS"
source_result: "BLOCKED_BY_PROTECTION"
auditor_code_reference: "unversioned/uncommitted worktree"
direct_cost_eur: "0.00"
---

# Audit report — Step 0.7: Esselunga authenticated web-catalogue discovery experiment

## Verdict

**`PASS`**, with independently determined source result **`BLOCKED_BY_PROTECTION`**.

The sole authorized headful preparation invocation fetched `robots.txt` as its first in-scope browser-context request, dispatched 22 first-party HTTPS GETs (all HTTP 200, zero redirect hops), refused 102 request attempts before network dispatch, performed zero automated actions, sampled zero listing pages, accepted zero candidates, and stopped at the mandatory `unexpected_state_changing_behavior` boundary without any retry. Discovery was never invoked and is now structurally impossible in this cycle. Every request, action, page, candidate, privacy, path, dependency, and cost boundary held; all ten recomputed SHA-256 values match; and no credential, cookie, token, header, body, address, or customer datum exists anywhere in the retained evidence.

`PASS` is the workflow green flag for the method and evidence. It is **not** a positive source finding. `BLOCKED_BY_PROTECTION` is a technical classification only: it establishes no permission, official support, stability, catalogue completeness, or any retention, display, redistribution, commercial, or weekly full-catalogue extraction right. It does not qualify the Step 0.2 technical gate.

## Scope and inputs audited

### Frozen and handoff hashes — all reconciled, zero mismatch

| Artifact | Required SHA-256 | Recomputed | Bytes |
|---|---|---|---|
| Step 0.6 implementation prompt | `374EEDB6…F1D0E` | **match** | 20,334 |
| Step 0.6 audit prompt | `F190A0A2…0AB2` | **match** | 14,116 |
| Step 0.7 implementation prompt | `B465482C…F515` | **match** | 32,444 |
| Step 0.7 audit prompt | `7E3BF467…F2B0` | **match** | 19,188 |
| Final implementation source | `998CF38C…6699` | **match** | 78,792 |
| Final test source | `6DE65108…DD66` | **match** | 43,794 |
| Direct requirement file | `CFA2186C…5E82` | **match** | 19 |
| Preparation invocation marker | `B9A43CC4…DFFE` | **match** | 146 |
| Preparation manifest | `4E83591F…D79` | **match** | 42,607 |
| Implementation-result metadata | `3CFC2611…B461` | **match** | 2,306 |

Full values were compared byte-for-byte against the table in the audit brief; the abbreviations above are for readability only. No frozen or finalized artifact was edited to make a hash match; no frozen or finalized artifact was edited at all.

### Prior-artifact integrity

All six independently audited Step 0.6 artifacts reproduce the hashes published in [the Step 0.6 audit report](00-06-01-esselunga-displayable-detail-follow-up-audit-report.md) exactly: implementation prompt `374EEDB6…`, audit prompt `F190A0A2…`, summary `31595F7A…`, research `30E71F99…`, probe `BA0EACDC…`, tests `7D2ECABB…`. Prior `.local/` evidence roots (`esselunga-step-00-01-01`, `-00-01-02`, `-00-06-01`) were last written 2026-09-07 and 2026-09-08, before the Step 0.7 window, and are unmodified.

### Independent corroboration of a live claim without any network access

Step 0.6's independently audited evidence, written 2026-09-08, records `spesaonline.esselunga.it/robots.txt` with body SHA-256 `C6375A5F34890301E26532A907FF3C7EBC04D3A944B6C6ACF31714636AF89643` at 472 bytes. The Step 0.7 preparation manifest records the identical hash and byte count for its first dispatched request. Two independent cycles, a day apart, agree on the exact bytes of the real file. This is direct cross-cycle evidence that the robots-first fetch genuinely occurred and was not fabricated.

### Terms input (audit-prompt item 16)

The implementation prompt fixes the operator-supplied sales-conditions text at 18,131 bytes / `FEF9AF40…830A` but records **no path**; the file is supplied outside the repository. It is therefore unavailable for independent byte-level verification, and its absence authorized no fetch — none was made. Cross-artifact consistency was verified instead: the byte count and hash agree across the implementation prompt, the next-chat prompt, the research report, and the summary. See finding `A-006`.

### Audit boundaries actually observed

Zero network requests. Zero real browser or browser-process launches. Zero access to `%LOCALAPPDATA%\FoodManager\esselunga-step-00-07-01-browser-profile\` beyond a single existence test that returned "exists" — no traversal, listing, read, hash, copy, export, or deletion. The operator's normal browser profile was never touched. `--prepare-profile` and `--discover` were never invoked; the live gate `FOOD_MANAGER_RUN_LIVE_ESSELUNGA_AUTH` was absent from the audit environment throughout and was never set. No marker was cleared or replaced. No implementation defect was repaired. Direct audit cost EUR 0.00.

## Requirement and acceptance results

| ID | Result | Independent evidence | Notes |
|---|---|---|---|
| R1 | `PASS` | `--help` shows a required mutually exclusive `--offline`/`--prepare-profile`/`--discover` group. Ungated `main(["--prepare-profile"])`, `main(["--discover"])`, and a gated-flag variant each returned `2` with `{"error": "live_gate_refused"}` before path resolution, directory creation, dependency import, marker creation, or browser construction. Seven near-miss gate values (`""`, `"0"`, `"true"`, `"TRUE"`, `"1 "`, `" 1"`, `"yes"`) were all refused; only exact `"1"` is accepted | One-use enforced by separate markers; see AC3 |
| R2 | `PASS` | Forbidden-API scan over the source returns **zero** hits for cookie/storage export, `storage_state`, browser cookie databases, `context.request`/API request client, `page.evaluate`/`add_init_script`/injected fetch, header or request-body capture, HAR/trace/video/screenshot, stealth/proxy/CAPTCHA tooling, browser download, direct HTTP libraries, subprocess, and account/cart/order automation. The only credential-adjacent call is `page.locator("input[type='password']:visible").count()` — a count, never a value read. Path guards rejected 7/7 hostile roots (wrong evidence root, `..` traversal, out-of-repository evidence, non-exact tooling, profile inside repository, wrong profile name, profile parent) while accepting the case-normalised exact root | Session state is browser-managed only; the profile is a secret store and was not opened |
| R3 | `PASS` | Audit-authored ledger drive: prepare stops at exactly 200 dispatched with attempt 201 recorded as a pre-dispatch `phase_request_budget` block; discover stops at exactly 250 with attempt 251 blocked; with 200 prior requests the combined counter reaches exactly 450 and never exceeds it; with an over-large prior count the independent `combined_request_budget_exhausted` stop fires at 150 dispatched / 450 combined. Blocked attempts never increment `requests_used`. Live manifest: `requests_used` 22, `blocked_attempts` 102, `peak_passive_request_concurrency` 13, 0 actions/pages/candidates | Ceilings are structural, not advisory. Peak concurrency mechanism verified in code; see `A-004` |
| R4 | `PASS` | Robots is request ordinal 1 in the live manifest, and **no** blocked attempt carries a timestamp earlier than it. Robots-first is enforced structurally: at `requests_used == 0` any non-robots or non-GET request is blocked and stops on `robots_not_first`. Audit fakes confirm immediate no-retry stops on robots disallow, 401/403/429, challenge markers, protected/foreign redirect, unexpected method, and post-stop traffic. Live `retries` = 0; no discovery invocation exists | Preparation handed control to the operator only after robots was recorded |
| R5 | `PASS` | Descriptor sanitisation test: a URL carrying `token=SECRET123`, `email=…`, `postcode=20100`, a path segment and a `#fragment-secret` yields only `{scheme, host_class, path_class, query_names, method, resource_class}` with zero leakage of any value, path, or fragment. All 22 dispatched requests are `https` + `esselunga_first_party`; the 3 third-party attempts were blocked pre-dispatch. Enumerating **every** string in the 42,607-byte manifest produced 175 distinct values: class labels, ISO-8601 UTC timestamps, versions, two SHA-256 hashes, and 9 bare query-parameter names — no URL, path, header, body, cookie, or personal datum | Query **names** only, never values |
| R6 | `PASS` | No batch, page-size, total, or continuation value was observed, and the manifest records `weekly_request_estimate.value = "unknown"` with `formula: null`, empty inputs, and an explicit no-extrapolation assumption. Audit checks confirm the estimate stays `unknown` both with no inputs and with a total plus page size but no advancing second page. The offline replay's estimate is arithmetically reproducible: `0 + ceil(25/10) × 1 = 3` | Local inventory (3 JSON files, 45,059 bytes total) proves no full catalogue |
| R7 | `PASS` | A valid synthetic record yields `Decimal("1.29")`, `EUR`, `authenticated_online`, `operator_selected_context`, UTC `Z` time, and full provenance. **11/11** hostile records were rejected fail-closed: zero price, negative price, missing currency, non-EUR currency, empty identity, empty name, an email-shaped name, a URL-shaped name, a Windows home-path-shaped name, null price, and `NaN`. Zero live candidates exist | No missing value degrades to zero, generic scope, promotion, availability, or stock |
| R8 | `PASS` | Exactly three sanitized JSON files exist under the gitignored evidence root; all three hashes and byte counts match. Manifest `retention` block reports 0 raw authenticated bodies, 0 HTML/HAR/trace/video/screenshot, 0 headers/request bodies, 0 session/account values, `profile_traversed_or_exported: false`. Only one request carries `raw_bytes`/`in_memory_sha256` — the 472-byte public robots document; the other 21 carry neither. Secret scan over source, tests, research, summary, and all evidence found no email, postcode, JWT/bearer, cookie assignment, card/IBAN, phone, or foreign home path | The only 40+-character literals are SHA-256 hashes |
| R9 | `PASS` | The full suite ran under an audit-authored outer harness denying `socket.connect`, `connect_ex`, `create_connection`, `getaddrinfo`, `gethostbyname`, `subprocess.Popen`, `subprocess.run`, `os.system`, `playwright.sync_playwright`, and filesystem access to the real Edge executables and the real dedicated profile: **`Ran 55 tests … OK`**, denial violations **`[]`**. The replay ran under the same harness reporting `network_requests: 0`, `browser_launches: 0`, violations `[]` | Behaviour is asserted, not skipped |
| R10 | `PASS` | Every material count, hash, version, timestamp, stop reason, and cost in the research report and summary reconciles with the manifest and source. A-011/A-012/A-013 independently re-tested and closed for this cycle (see below). Worktree contains only authorized paths; nothing staged, committed, pushed, or published | One disclosed pre-live/post-live source divergence; see `A-003` |
| AC1 | `PASS` | 55/55 under outer denial with zero socket, DNS, subprocess, Playwright-launch, and real-profile attempts; replay deterministic and network-free | |
| AC2 | `PASS` | Exact gate structural and refused first; 7/7 hostile roots rejected; an **injected fake adapter** pointed at a non-exact evidence root was rejected with `evidence_path_not_exact` — the adapter never ran and no directory was created (A-012 closed) | No regular profile or sensitive argument used |
| AC3 | `PASS` | `prepare-invocation.json` exists and `discover-invocation.json` does not. Calling `validate_phase_ownership` on the real evidence root returns `prepare_already_invoked` for prepare and `preparation_not_successful` for discover — a second preparation and any discovery are both structurally impossible. Robots first; 22/200 phase and 22/450 combined; 102 pre-dispatch blocks counted separately; 0/5 actions, 0/3 pages, 0/20 candidates; `retries` 0 | Discovery additionally requires `phase_result == "PREPARED"`, which is `NOT_COMPLETED` |
| AC4 | `PASS` | Session state is recorded as `session_reused: null` / `not_tested` and `context_alias: null`. Nothing claims authentication succeeded; nothing was automatically repaired or retried | Conservative and accurate |
| AC5 | `PASS` | Zero live candidates; the typed contract was validated hostilely instead (R7). No inferred generic price, promotion, availability, loyalty status, or shelf stock appears anywhere | Absence is evidenced as absence, not as zero |
| AC6 | `PASS` | Batch/total/continuation/second-page all recorded as not observed; estimate `unknown`; `pagination` = `{second_page_observed: false, advanced_without_duplication: null}` | No full catalogue downloaded |
| AC7 | `PASS` | Manifest ↔ result ↔ research ↔ summary ↔ status reconcile on 22 dispatched, 102 blocked (31 nonessential + 3 third-party + 1 unexpected POST + 67 post-stop), 12 blocked POSTs, peak 13, 0/0/0, robots 472 B / `C6375A5F…`, stop reason, retries 0, EUR 0.00, Edge `152.0.4191.66`, Playwright `1.62.0`, Python `3.13.13`. Endpoint-class breakdown matches the research table exactly (robots doc 1, catalogue doc 1, catalogue XHR 3, static script 7, stylesheet 5, static other 1, static XHR 2, first-party-other XHR 1, first-party-other other 1 = 22) | No prohibited data retained or printed |
| AC8 | `PASS` | All five fixed definitions applied independently before rereading the implementation conclusion; exactly one is defensible (see reconciliation) | Technical reachability is nowhere represented as permission |
| AC9 | `PASS` | The isolated `.local/esselunga-step-00-07-01-tooling/.venv` contains exactly `playwright-1.62.0` plus the three normal transitive packages `greenlet-3.5.5`, `pyee-13.0.1`, `typing_extensions-4.16.0`. `playwright_version()` hard-fails on anything but `1.62.0`. No `.local-browsers` directory exists in the step environment; the pre-existing `%LOCALAPPDATA%\ms-playwright` cache is dated 2026-09-07, two days before this step (`A-007`). The adapter launches only `executable_path` from `installed_edge_path()`, restricted to the two real Edge locations. Direct cost EUR 0.00 | No browser download, global change, proxy, CAPTCHA tool, account, or terms acceptance |
| AC10 | `PASS` | `git status --short --untracked-files=all` lists only modified `IMPLEMENTATION_PLAN.md` / `IMPLEMENTATION_STATUS.md`, the preserved untracked Step 0.6 files, the frozen Step 0.7 prompt pair and next-chat prompt, and the five authorized Step 0.7 paths. `IMPLEMENTATION_PLAN.md` was last written 15:55 local — before the 16:35 UTC live run and the 18:35 local evidence — corroborating the summary's claim that its Step 0.7 rows are prompt-preparation work, and the audit prompt's AC10 expressly contemplates current plan/status work. No Step 0.2, `00-07-02`, full-catalogue, Chrome, successor, or fix artifact exists. Nothing staged; `HEAD` still `539f445` | Status was `AUDIT_PENDING` and named the independent audit next |

### Carried Step 0.6 findings

| Finding | Status for Step 0.7 | Independent evidence |
|---|---|---|
| A-011 — throttling/protection must not fall through to `NOT_FEASIBLE` | **Closed for the live path**, with a latent residue | `http_401`, `http_403`, `http_429`, `challenge_or_access_denial`, `robots_disallow`, `protected_or_abnormal_redirect`, `unexpected_top_level_host`, and `abnormal_response_rate` are all in `PROTECTION_STOPS`. Driving 15 distinct stop reasons through `classify_source_result` in the discover phase produced **0/15** `NOT_FEASIBLE` outcomes. See `A-001` for the residual prepare-phase fallback |
| A-012 — validate roots unconditionally, including injected adapters | **Closed** | `execute_phase` calls `validate_runtime_paths` before `adapter.run` on every path. An injected fake adapter with a non-exact evidence root was rejected; `adapter_ran=False`, `dir_created=False` |
| A-013 — a proper-prefix agent group must not be ignored for a permissive wildcard | **Closed** | With `User-agent: *` `Allow: /` plus `User-agent: FoodManager` `Disallow: /commerce/`, the restrictive proper-prefix group wins and the catalogue path is disallowed. With an exact-token `Allow` against a wildcard `Disallow: /`, the specific group wins. Longest-path matching with `Allow` winning ties is implemented and tested |

## Findings

No blocking and no major finding. Every item below is bounded and none affects the safety, privacy, cost, boundary compliance, honesty, or reproducibility of this cycle's evidence or its classification.

| Finding ID | Severity | Description | Required action |
|---|---|---|---|
| A-001 | `MINOR` | `classify_source_result` contains a prepare-phase fallback: when `stop_reason` is not in `PROTECTION_STOPS`, `if ledger.phase == "prepare": return "NOT_FEASIBLE"`. Driving a prepare ledger with this run's actual stop reason through the function directly returns `NOT_FEASIBLE` — the exact shape A-011 warned against. It is inert here: `phase_manifest` computes a source result only for the discover phase, the prepare manifest correctly records `source_result: null`, and the recorded `BLOCKED_BY_PROTECTION` was selected conservatively by the implementer rather than emitted by this function. Verified dead: the only two call sites are the discover-guarded manifest line and the offline replay | Carry forward. Before any successor cycle reuses this classifier, make a mandatory non-`PROTECTION_STOPS` stop in either phase resolve to a context/protection outcome rather than the strongest negative value. Do not repair it in this cycle |
| A-002 | `MINOR` | The prepare-phase POST allowlist admits path classes `{authentication, service_context, catalogue, first_party_other}` under operator control but excludes `catalogue_listing`, while the discover-phase allowlist includes it. Confirmed by audit fake: a `catalogue_listing` POST during prepare is refused and stops the run **whether or not** operator control is active, whereas a broader `catalogue` POST would be admitted. This asymmetry is what ended the run — the official page's own listing XHR fell into the one first-party catalogue class the prepare phase does not admit. The behaviour is fail-closed and strictly stricter than the frozen prompt requires, so it violates no requirement | Carry forward as a design question for a future frozen prompt pair, not a code fix. Any change is an operator/prompt-level decision; POST controls must not be weakened merely to make the page render |
| A-003 | `NOTE` | The live evidence was produced by the immediately preceding source/test revisions (`4D4AC924…`/`4D73DB1C…`), not the handed-off final revisions (`998CF38C…`/`6DE65108…`). The implementation disclosed this in both the summary and the research report and made no second live invocation. The pre-live revision is not retained anywhere, so the exact bytes that produced the manifest cannot be verified by this audit. The disclosed change is corroborated by the evidence itself: the absence of the later polling-boundary stop check is precisely what explains 67 post-stop suppressions spread over the ~39 s between the stop at `16:35:56.708Z` and the last blocked attempt at `16:36:35.838Z`. Dispatched counts are unaffected, because post-stop suppression is absolute | None for this cycle. A successor cycle should hash and retain the exact executed revision before any live invocation |
| A-004 | `NOTE` | `peak_passive_request_concurrency: 13` cannot be recomputed from the manifest: request records carry `started_at` but no completion timestamp, and completion is tracked only in memory. The mechanism was verified in code (`active_requests` incremented at authorisation, decremented in `finish_request`, `peak_concurrency` a running maximum) and is exercised by a suite test, and 13 is plausible for parallel subresource loading | None. A successor cycle could record per-request completion times so the peak is independently derivable |
| A-005 | `NOTE` | `BLOCKED_BY_PROTECTION` is the correct fixed-vocabulary value, but the word "protection" here denotes the **harness's own** fail-closed control, not a demonstrated Esselunga protection response. All 22 dispatched responses were HTTP 200; there was no 401/403/429, no CAPTCHA or challenge marker, no explicit denial, and no redirect of any kind. The research report and summary describe the mechanism accurately and make no retailer-blocking claim | None. Recorded so the classification is never later cited as evidence that Esselunga blocked the client |
| A-006 | `NOTE` | The operator-supplied 18,131-byte / `FEF9AF40…830A` sales-conditions text lives outside the repository and the frozen prompt records no path, so its bytes could not be independently verified. No fetch or reattachment was attempted. Cross-artifact consistency of the byte count and hash was verified across the implementation prompt, next-chat prompt, research report, and summary | None. A successor prompt could record a stable local path so the hash check is auditable |
| A-007 | `NOTE` | A pre-existing Playwright browser cache (`chromium-1234`, `chromium_headless_shell-1234`, `ffmpeg-1011`, `winldd-1007`) exists at `%LOCALAPPDATA%\ms-playwright`, all directories dated 2026-09-07 22:34–22:35 — two days before Step 0.7. It is unrelated to this step: the step tooling environment has no `.local-browsers`, and the adapter launches installed Edge by `executable_path`, confirmed by the manifest's `Microsoft Edge 152.0.4191.66` | None. Recorded so the cache is not later mistaken for a Step 0.7 browser download |
| A-008 | `NOTE` | Robots rules are not evaluated for requests made while `operator_control` is true. This is defensible — robots governs automated access, and the run's automated navigation (robots itself, then the catalogue entry) was robots-checked before the handoff — but it is an undocumented policy detail rather than an explicit, tested decision | None. Consider stating the policy explicitly in a successor prompt |
| A-009 | `NOTE` | The operator's post-run report that the page produced errors and login could not be completed is **contextual testimony recorded after the fact**, not evidence in the sanitized manifest and not a verified cause. The retained evidence is consistent with a harness-side explanation — 102 pre-dispatch refusals, including 31 nonessential resources, 3 third-party scripts, and 12 first-party catalogue-listing POST attempts, would plausibly leave the application non-functional — but causation is **not established** and cannot be established without a new, separately authorized cycle. Nothing in the artifacts relabels the stop, and this audit does not either | None in this cycle. Any diagnosis belongs to a future frozen cycle and must use privacy-safe metadata and operator-visible browser behaviour only |

## Verification performed

| Check | Mode | Result |
|---|---|---|
| Recompute 10 required SHA-256 values + byte counts | Offline, read-only | 10/10 exact match |
| Recompute 6 Step 0.6 artifact hashes vs. its audit report | Offline, read-only | 6/6 exact match; unchanged |
| Prior `.local/` evidence root timestamps | Offline, read-only | 2026-09-07 / 2026-09-08; untouched |
| Cross-cycle robots hash comparison (0.6 evidence vs. 0.7 manifest) | Offline, read-only | Identical `C6375A5F…`, 472 B |
| `& $stepPython --version` / Playwright import | Isolated tooling env | Python `3.13.13`; Playwright `1.62.0` |
| `-m compileall -q experiments tests` | Offline | Pass, no output |
| `-m unittest discover … -v` under outer denial harness | Offline + denial | **`Ran 55 tests … OK`**; violations `[]` |
| `--help` | Offline | Three exclusive modes and bounded flags |
| `--offline` replay under outer denial harness | Offline + denial | `network_requests: 0`, `browser_launches: 0`, 3 requests / 2 actions / 2 pages / 20 candidates; estimate `0 + ceil(25/10)×1 = 3` reproduces; violations `[]` |
| Audit-authored hostile suite (12 checks, outside tracked source) | Offline | **12/12 pass** — gate, one-use state, 7 path roots, injected adapter, 201/251/451 ceilings, post-stop suppression, A-011 (15 reasons), A-013, POST allowlist, 11 hostile candidate records, estimate `unknown`, descriptor sanitisation |
| Manifest reconciliation (22 requests, 102 blocks, timeline) | Offline | Ordinals 1–22 contiguous, all GET/200/HTTPS/first-party, no redirect field; robots ordinal 1 with no earlier blocked attempt; 34 blocks before the trigger, 1 trigger, 67 after; **0** dispatched after the stop |
| Full manifest string enumeration (privacy) | Offline | 175 distinct strings, all class labels/timestamps/versions/hashes/query names; 9 bare query names, zero values |
| Forbidden-API static scan (12 pattern families) | Offline | **0 hits** in the source; test-file hits are the suite's own absence assertions and synthetic hostile fixtures (`user@example.test`, `Bearer abcdefghijklmnop`) |
| Secret/personal-data scan (8 pattern families) over source, tests, research, summary, all evidence | Offline | Clean; only 40+-char literals are SHA-256 hashes |
| Dependency inventory | Offline | `playwright-1.62.0` + `greenlet-3.5.5`, `pyee-13.0.1`, `typing_extensions-4.16.0`; no `.local-browsers` |
| `git status --short --untracked-files=all`, `git log`, staged diff | Offline | Only authorized paths; `HEAD` `539f445`; nothing staged, committed, pushed, or published |
| Successor/fix/Chrome artifact search | Offline | None exists |
| Live gate presence in audit environment | Offline | `ABSENT` throughout; never set |

Two audit-harness authoring errors occurred and are disclosed: my first denial harness patched `socket` before importing `unittest.mock`, breaking `asyncio` import, and my first hostile suite assumed wrong signatures for `candidate_from_mapping`, `Candidate`, and `BatchObservation`, plus an over-strict expectation about which of the two request ceilings fires first at exactly 450. All four were harness defects, not implementation defects; after correction the suite reported 12/12. No implementation file was modified at any point.

## Source/result and scope reconciliation

I applied the five fixed definitions independently before rereading the implementation's conclusion.

- **`AUTHENTICATED_BATCH_CANDIDATE`** — excluded. No headless run occurred, no session reuse, zero candidates, no batch boundary, no pagination, no estimate.
- **`AUTHENTICATED_PARTIAL`** — excluded. It requires at least one valid scoped authenticated EUR price reproduced. Zero exist, and zero response bodies other than public robots were ever inspected.
- **`REAUTH_REQUIRED`** — excluded. It requires preparation to have established an authenticated catalogue state. It did not: `phase_result` is `NOT_COMPLETED`, `session_reused` is null, and discovery was never invoked.
- **`NOT_FEASIBLE`** — excluded. It requires authenticated headless normal navigation to have **completed without** a protection/context stop. No headless navigation ran at all, and a mandatory stop terminated the only invocation.
- **`BLOCKED_BY_PROTECTION`** — the only remaining and only defensible value. A mandatory, non-retryable protection-class stop (`unexpected_state_changing_behavior`, triggered by a first-party catalogue-listing POST refused before dispatch) prevented the required observation.

**`BLOCKED_BY_PROTECTION` is confirmed as the single defensible frozen classification.** Per `A-005`, the protection that fired was the harness's own control; no retailer-side denial was observed.

Independently stated:

- **Context demonstrated:** none. No online service/store context was established or retained; only a non-personal alias contract exists in code.
- **Fields observed:** none beyond public `robots.txt` (472 bytes, HTTP 200, text). Twenty-one further first-party responses were counted by status only; their bodies were never inspected.
- **Session persistence:** `not_tested`. Not claimed, not repaired, not retried.
- **Stop condition:** `unexpected_state_changing_behavior`, at request-attempt boundary, with zero retries in Edge and zero in Chrome.
- **Price/promotion/availability/identifier claims:** none made, and none would be justified.
- **Weekly full-catalogue request estimate:** `unknown`, correctly refused rather than extrapolated.
- **Rights and permission:** unresolved and out of scope. An existing account, accepted sales conditions, and a non-disallowing robots file establish no extraction, retention, display, redistribution, or commercial right. Italian Article 102-bis and EU Database Directive Articles 7–8 remain live risk context for any repeated or systematic extraction.

## Summary reconciliation

**No discrepancies.** Every material claim in the implementation summary and research report was checked against the source, tests, manifest, marker, result metadata, and worktree, and each reconciles exactly — including the counts (22/102/13/0/0/0), the endpoint-class breakdown, the stop reason, the zero-retry claim, the `unknown` estimate, the dependency set, the EUR 0.00 cost, and the A-011/A-012/A-013 carry-forward. The implementation disclosed rather than hid its offline iteration failures, its PowerShell/quoting errors, the missing `py` launcher, the pip-absence in the uv environment, the `git diff --check` warnings, and — most importantly — both the post-live source change (`A-003`) and its refusal of the operator's Chrome retry request.

Three claims deserve explicit endorsement because they were the easiest places to overstate and were not overstated: the summary does **not** claim successful authentication or session reuse, does **not** claim an observed price scope, does **not** claim batch or pagination support, and reports the weekly estimate as `unknown` rather than producing a number. The summary's own caveat that the stop "may reflect a conservative mismatch" is appropriately hedged; my `A-002` reaches the same conclusion from the code and grants it no more certainty.

## Security, cost, and external actions

| Item | Independent result |
|---|---|
| Credential / 2FA / cookie / token / header / body / address / customer scan | Zero findings across source, tests, research report, summary, and all three evidence files. No sensitive value is reproduced in this report |
| Browser profile | Existence confirmed once; never traversed, listed, read, hashed, copied, exported, or deleted. The operator's normal profile was never touched |
| Accounts created / terms accepted | None by agent or code, in implementation or audit |
| Live requests attributable to this step | 22 dispatched first-party HTTPS GETs, one invocation, zero retries. Audit itself: **0** |
| External mutations | Dedicated external browser profile created and retained. No account, profile, address, cart, order, checkout, payment, or loyalty mutation |
| External messages / contacts | None |
| Browser download / proxy / CAPTCHA / paid service | None |
| Git / publication state | `HEAD` `539f445`; nothing staged, committed, pushed, deployed, or published |
| Direct monetary cost | Implementation EUR 0.00; audit EUR 0.00 |

## Residual risks

Accepted by this `PASS`:

- **Mandatory Esselunga still has no reproduced price.** Step 0.1 closed `NOT_FEASIBLE`, Step 0.6 closed `BLOCKED_BY_CONTEXT`, and Step 0.7 now closes `BLOCKED_BY_PROTECTION`. Three surfaces, three negative results. This is an operator routing question, not a technical one.
- The cause of the operator's reported login-page failure is **unverified** (`A-009`). It must not be recorded anywhere as an established retailer-side block, a demonstrated harness bug, or a reason to assume a different browser would succeed.
- Findings `A-001` through `A-008` are carried forward; none is load-bearing for this cycle's result.
- Session reuse, authenticated price scope, batch shape, pagination, catalogue total, and the weekly request estimate all remain **unknown**. Nothing in this cycle narrows them.
- Weekly full-catalogue extraction remains technically unestimated and rights-sensitive. Account access and private internal use do not by themselves establish extraction, retention, display, redistribution, or commercial rights.
- Esselunga's location/store entry returned a CAPTCHA failure in an earlier cycle. It was correctly not re-probed here and must never be bypassed.
- Technical reachability establishes no permission, official support, stability, or completeness, and source behaviour may change at any time.

## Decision and workflow transition

- Audit verdict: `PASS`
- Green flag: `GRANTED` (workflow method and evidence only)
- Source result: `BLOCKED_BY_PROTECTION` — a non-qualifying technical result
- New status: Step 0.7 `COMPLETE`
- Successor gate: `NOT_PASSED`. `IMPLEMENTATION_PLAN.md` requires audit `PASS` **with** `AUTHENTICATED_BATCH_CANDIDATE` to qualify the Step 0.2 technical gate. Step 0.2 remains `GATED`.
- Next authorized action: an explicit operator routing decision for mandatory Esselunga. The operator has already stated the direction they want — see below.
- Follow-up artifacts created: `NONE`. No Step 0.2 pair, no fix pair, no full-catalogue successor, and no Chrome cycle was created or run during this audit.

### Operator request carried forward — a future Chrome-only repeat cycle

The operator has explicitly requested that the bounded experiment be repeated in **installed Chrome** in a new, separately authorized cycle after this audit. That request is recorded here and preserved intact. The requested follow-up planning action is **preparation of a new frozen implementation/audit prompt pair** — not a live retry, and not a resumption of `00-07-01`.

The `00-07-01` invocation allowance is permanently consumed. Its one-use preparation marker stands, its `phase_result` is `NOT_COMPLETED`, and both a second preparation and any discovery are now structurally impossible in this cycle. Nothing in this audit weakens the one-use/no-retry rule, and no `00-07-01` invocation was retried.

A future Chrome cycle, if validly prepared and authorized after this routing, must carry:

- a new cycle identity (`00-08-01` or the next correct ID) with its own frozen implementation/audit prompt pair created before work begins;
- separate sanitized evidence, tooling, and browser-profile paths, and fresh one-use invocation markers and request/action/page/candidate budgets;
- installed Chrome named explicitly, with no browser download and zero direct monetary cost;
- the same no-secrets, no-bypass, no-retry, operator-only-authentication, and evidence-minimization protections as this cycle;
- diagnosis of the login-page failure **only** through privacy-safe metadata and operator-visible browser behaviour;
- **no weakening of POST controls merely to make the page work.** Finding `A-002` identifies a real allowlist asymmetry, but resolving it is a deliberate, argued prompt-level decision that must preserve fail-closed behaviour on genuinely unexpected state-changing requests — it is not licence to admit arbitrary POSTs;
- an explicit expectation that the run may again stop, and that a stop is a valid result rather than a target for workaround.

Creating that pair requires the operator's authorization and a `READY` workflow state; it is not authorized by this audit report alone.

## Addenda

None.
