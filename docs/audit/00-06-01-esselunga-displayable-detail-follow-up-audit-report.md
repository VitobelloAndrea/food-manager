---
artifact: audit_report
framework_version: "1.0"
workflow: "WORKFLOW.md"
step_id: "0.6"
step_name: "Esselunga displayable-detail follow-up experiment"
cycle: "initial"
audit_prompt: "docs/audit/00-06-01-esselunga-displayable-detail-follow-up-audit.md"
implementation_prompt: "docs/prompt/00-06-01-esselunga-displayable-detail-follow-up.md"
implementation_summary: "docs/summary/00-06-01-esselunga-displayable-detail-follow-up.md"
audited_on: "2026-09-09"
verdict: "PASS"
source_result: "BLOCKED_BY_CONTEXT"
auditor_code_reference: "539f445ae771337300a1f9c89765d741068a8a82 + uncommitted Step 0.6 worktree"
direct_cost_eur: "0"
---

# Audit report — Step 0.6: Esselunga displayable-detail follow-up experiment

## Verdict

**`PASS`.** Every requirement `R1`–`R10` and acceptance criterion `AC1`–`AC9` is independently supported. The frozen prompt pair reproduces byte-exactly and was committed before the implementation files existed; the default suite and replay run with zero network under an audit-owned socket/DNS denial harness; the single live invocation is fully reconstructible from retained local evidence with zero hash, byte, count, or ordering mismatch; and the safety guards hold against audit-authored hostile inputs that are not in the tracked test suite. No blocking or major finding remains.

The independent source-result classification is **`BLOCKED_BY_CONTEXT`**, matching the implementation claim. This is a negative source result. Per `WORKFLOW.md` and the audit prompt, `PASS` is the workflow green flag only; it does not upgrade the source classification, and it does not open Step 0.2.

## Scope and inputs audited

| Input | Identity verified by this audit |
|---|---|
| [Implementation prompt](../prompt/00-06-01-esselunga-displayable-detail-follow-up.md) | 20,334 B, SHA-256 `374EEDB60C40A8CB4B06C9A2C9E640084662FC033D03A61FF12C8D5E166F1D0E` |
| [Paired audit prompt](00-06-01-esselunga-displayable-detail-follow-up-audit.md) | 14,116 B, SHA-256 `F190A0A281F27080437EE5F45916DE31B99047B11E2E87F198D1BDBAB81C0AB2` |
| [Implementation summary](../summary/00-06-01-esselunga-displayable-detail-follow-up.md) | SHA-256 `31595F7A6FA77D0C934EEAA322A032D2EB42FBFAB727236FAACB7535FFE30EB0` |
| [Research report](../research/00-06-01-esselunga-displayable-detail-follow-up.md) | 15,659 B, SHA-256 `30E71F99BD082807E95944CFC5BFF2DA9CC75848FDC64EF2EE0AA5B6547FB7C5` |
| [Probe](../../experiments/esselunga/displayable_detail_followup.py) | 52,567 B, SHA-256 `BA0EACDC6DEFE03C7F7F81A6B87D08B284F1F4B47FC9243B1152343D4791BB0A` |
| [Tests](../../tests/test_esselunga_displayable_detail_followup.py) | 38,186 B, SHA-256 `7D2ECABB99F1B6EAE0BFB7C3A1786472A014074DC54CE025C0D001E0C0E8CA23` |
| Live evidence | `.local/esselunga-step-00-06-01/`: `manifest.json` (3,554 B), `result.json` (1,921 B), `responses/01-robots.body` (472 B), `responses/02-displayable_detail.body` (310 B) |
| Prior evidence (read-only) | `.local/esselunga-step-00-01-01/manifest.json` `C708A122…5D91D3`; `.local/esselunga-step-00-01-02/manifest.json` `FF96D132…C8B3B4` — both unchanged |

Governing documents read completely: `AGENTS.md`, `WORKFLOW.md`, `IMPLEMENTATION_PLAN.md`, `IMPLEMENTATION_STATUS.md`, both Step 0.6 prompts, the Step 0.6 summary and research report, and the `.gitignore`. `OBJECTIVE.md`, `PLAN.md`, `GROCERY_DATA_FEASIBILITY.md`, and the Step 0.1 audited artifacts were consulted for the Esselunga source/access/location rules, the A-008/A-009 carry-forward text, and prior-evidence integrity comparison only.

**Prompt-pair freeze evidence.** Both prompts are tracked in commit `539f445`; the four Step 0.6 implementation artifacts are still untracked. Re-hashing the prompts *as stored in that commit* reproduces the two recorded values exactly, so the pair demonstrably predates implementation and was not edited during it.

**Audit boundary.** This audit made **zero** HTTP requests, used no account, credential, cookie, token, address, postcode, store selection, or external service, and repaired no defect. Audit-only scripts were written outside the repository, under the session scratchpad.

## Requirement and acceptance results

| ID | Result | Independent evidence | Notes |
|---|---|---|---|
| R1 | `PASS` | Read `main`/`run_live`/`ProbeSession`; audit fakes: ungated CLI `--live` exits `2` with no output root created; `ensure_live_gate` refused all of `0`, empty, `true`, `TRUE`, `2`, `01`, `" 1"`, `"1 "`, `yes` and accepted only `1`; `ProbeSession(..., 11)` raises `ValidationError`; `--offline` replay is mutually exclusive and network-free | Ceiling is structural (`1 <= max_requests <= 10`); `run_live` iterates `FIXED_CODES` once |
| R2 | `PASS` | Manifest request 1 is `GET /robots.txt`; a detail fetch with `self.robots is None` stops as `robots_not_loaded` before transport; audit fakes produced immediate no-retry stops for robots disallow (1 request sent, no detail transport), 401/403/429, challenge marker, protected/out-of-host/query/code-change/self-loop/missing-location/http-downgrade/nonstandard-port redirects, transport error, and budget exhaustion | Every hostile case sent exactly the expected number of requests and none after the stop |
| R3 | `PASS` | Manifest ledger holds exactly two rows: `GET /robots.txt` then `GET /commerce/resources/displayable/detail/code/101004`, both `spesaonline.esselunga.it`, both `request_origin: direct`, no query or fragment; `sanitize_url` rejected http, foreign host, port 8443, userinfo, query, and fragment in audit checks | No POST path exists in the module; no account/address/postcode/store/session input is accepted anywhere |
| R4 | `PASS` | Audit-authored parser inputs: float, `True`, `None`, `0`, `-3,00`, `NaN`, `Infinity`, missing currency, `USD`, blank name, identity mismatch, and missing price were **all** rejected; a valid mapping yields `Decimal("1.50")`, `EUR`, `unknown_online`, `online_available=None`, and complete provenance; duplicate identity accepted once and rejected once; integer `1` for `availability` stays `None` | Nothing degrades to price zero or to an availability assertion |
| R5 | `PASS` | Recomputed all four local SHA-256 values and byte counts — exact match to manifest, result, report, and summary; manifest carries request number, UTC, method, sanitized URL, path class, product code, origin, status, content type, bytes, redirect class, `cache_replay_status`, payload hash, parser version, response class, per-request stop reason, `requests_used` 2, `requests_authorized` 10, and `termination_condition` `http_401` | No header, cookie, or token field exists in `RequestRecord` |
| R6 | `PASS` | Audit denial harness (blocking `socket.socket`, `socket.create_connection`, `socket.getaddrinfo`, `socket.gethostbyname`): 39 tests, 0 failures, 0 errors, **0** socket-construction, connection, and DNS attempts; replay reports `network_requests: 0`; `git status --untracked-files=all` shows no tracked raw body and `.local/` is gitignored | Tests contain no string from either captured retailer body |
| R7 | `PASS` | Reconstructed the report against source and evidence: interpreter, hashes, code basis, robots decision, ledger, counts, failures, warnings, cost, and external actions all reproduce | Report repeatedly and correctly separates reachability from permission, support, stability, completeness, stock, and reuse rights |
| R8 | `PASS` | Audit robots cases: `User-agent: food` + wildcard → wildcard selected and path allowed; `FOODMANAGERPERSONALRESEARCH` exact token honored case-insensitively; `foodmanager`, `foodmanagerpersonal`, `foodmanagerpersonalresearc` each fall back to wildcard; longest-match allow and longest-match disallow both resolve correctly; empty `Disallow`, `/*/detail/*`, and `/commerce$` behave correctly | Deliberate policy option of R8 is taken, documented in code, manifest, and report, and tested. See finding `A-013` |
| R9 | `PASS` | `grep -Ei 'bundle\|\.js\b\|route_literal\|literal_count\|findall\|extract'` over the probe and tests returns **no** match; no count appears in report or summary | The "no bundle extraction, no published count" claim is verified, not merely asserted |
| R10 | `PASS` | Independently applied all four definitions before rereading the conclusion (see reconciliation below); `classify_source_result` verified at 10/1/0-with-stop/0-without-stop | Report, summary, result, and status all state exactly `BLOCKED_BY_CONTEXT` and all state the absence limitation |
| AC1 | `PASS` | Denial harness above: 39/39 pass, replay 0 requests, ungated live refused, all denial counters `0` | |
| AC2 | `PASS` | Audit fakes: robots is request 1; the five codes are requested once each in exact order; a redirect scenario where every code hops once consumed exactly 10 requests and terminated as `request_budget_exhausted` — redirect hops **do** count against the ceiling; instrumented pacing recorded 5 sleeps, each ≥ 2.0 s; injected transport never saw an eleventh request | |
| AC3 | `PASS` | Manifest ↔ result ↔ report ↔ summary reconcile on 2 rows, code `101004`, `2026-09-08T20:36:16.925822Z` / `…18.951707Z`, GET, both sanitized paths, 200 `text/plain` 472 B and 401 `application/json` 310 B, both payload hashes, `live` cache state, 2/10, and `http_401`. Recomputed adjacent interval = **2.025885 s**, matching the reported figure | No sensitive value present |
| AC4 | `PASS` | Contract validated hostilely (R4). Zero live candidates existed to validate; the 401 was stopped pre-parse, so `mappings_examined`, candidates, and rejections are all `0` | Correctly evidenced as absence, not as zero |
| AC5 | `PASS` | Independent classification `BLOCKED_BY_CONTEXT`; artifacts explicitly separate "no price observed on the sampled surface" from "no public price exists" | |
| AC6 | `PASS` | 39 assertions map to the required ordinary, shell/empty/malformed, price/scope/provenance/duplicate, robots/gate/request-11/interval/redirect, 401/403/429/challenge/abnormal/transport/budget/post-stop cases; audit added ~72 further hostile checks outside tracked source, of which 71 passed | The single audit-only divergence is finding `A-011` |
| AC7 | `PASS` | A-008 closed by documented/tested policy (R8); A-009 closed by verified absence of any extraction (R9) | |
| AC8 | `PASS` | Scans found no credential, cookie, token, header value, private-key marker, exact address, or customer datum in the new source, tests, report, summary, or local evidence; imports are Python standard library only; no `requests`/`httpx`/`selenium`/`playwright`/proxy/CAPTCHA/paid SDK; no POST; nothing staged, committed, pushed, published, or deployed; direct cost EUR 0 | |
| AC9 | `PASS` | `git status --short --untracked-files=all` lists only `IMPLEMENTATION_STATUS.md` (modified) plus the four new Step 0.6 paths; the status diff touches current-snapshot fields only; Step 0.1 remains `COMPLETE`; `docs/prompt/` and `docs/audit/` contain no Step 0.2, successor, or fix artifact | Implementation correctly stopped at `AUDIT_PENDING` and granted itself no flag |

## Findings

| Finding ID | Severity | Description | Required action |
|---|---|---|---|
| A-011 | `MINOR` | `run_live` treats only `http_401`, `http_403`, the challenge markers, and `protected_redirect` as a context stop. `http_429` is absent, so a rate-limit termination with zero candidates would emit `NOT_FEASIBLE` — asserting that permitted public responses contain no reproducible price when in fact no product response was ever examined. Audit fake confirmed: injected 429 stopped correctly at 2 requests with `termination_condition: http_429`, but classified `NOT_FEASIBLE`. Latent only; the actual run stopped on 401, which maps correctly | Carry forward. Before Steps 0.2–0.4 reuse this classifier, give a throttling/abnormal termination its own explicit handling rather than letting it fall through to the strongest negative value |
| A-012 | `NOTE` | `run_live` calls `validate_live_output_root` only when `transport is None`. The CLI always passes `None`, so the real live path is guarded and the second-invocation lockout is genuine (verified: the existing root is refused with "live evidence already exists"). The exact-root and lockout guards are, however, bypassable by any future caller that injects a transport | Observation. If this module is reused, validate the output root unconditionally |
| A-013 | `NOTE` | The A-008 replacement policy is correct against the concern the prompt raised (generic `food` cannot suppress the wildcard group — verified). Its converse consequence is that a robots group written as a proper prefix of the product token, e.g. `User-agent: FoodManager`, would be ignored in favour of a possibly more permissive `*` group. This is the deliberate documented threshold R8 permits, and it is inert against the captured `robots.txt`, which contains a single wildcard group | Accepted residual risk. Re-examine before Steps 0.2–0.4 against those retailers' actual robots files |
| A-014 | `NOTE` | The captured `robots.txt` does not disallow the sampled detail path for the selected `*` group — independently reproduced, including that the same file still disallows `*/account/*` and `*/ordini/*`. The artifacts correctly refuse to read this as permission | None. Recorded so the non-disallow is never later cited as authorization |

No blocking or major finding. Everything above is bounded and none of it affects the safety, honesty, or reproducibility of this cycle's evidence or its classification.

## Verification performed

Interpreter: `C:\Users\andrea.vitobello\miniconda3\python.exe`, Python `3.13.13` — the exact interpreter recorded by the implementation.

| Check | Result |
|---|---|
| `sha256sum` on both frozen prompts | Exact match to recorded values, and to the same files as stored in commit `539f445` |
| `sha256sum` on probe, tests, research report | Exact match to the three values published in the summary |
| `python -m compileall -q experiments tests` | Exit 0, no output |
| `python … --help` | Exit 0; mutually exclusive `--offline`/`--live`, gate named, `1-10` ceiling, required output root |
| `python … --offline` | 2 accepted, 2 rejected, 3 samples, `network_requests: 0`, parser `esselunga-displayable-detail-followup/0.1.0` — matches the summary exactly |
| Audit socket/DNS denial harness (full suite + replay + ungated gate) | `Ran 39 tests … OK`; 0 failures, 0 errors; socket-construction 0, `create_connection` 0, DNS 0; replay requests 0; ungated live refused |
| Audit hostile suite (72 checks, audit-authored, outside tracked source) | 71 pass, 1 divergence → finding `A-011` |
| Audit redirect-budget scenario | 10 requests, `request_budget_exhausted`, each code attempted once directly, hops counted against the ceiling |
| Recompute all four local evidence hashes and byte counts | Zero mismatch against manifest, result, report, and summary |
| Recompute both prior Step 0.1 manifest hashes | Unchanged; prior roots last written `2026-09-08 10:08` local, well before the Step 0.6 window |
| Evidence-root timestamps | All Step 0.6 files written `22:36:16`–`22:36:19` local (`20:36:16`–`20:36:19Z`), a single ~3 s window consistent with exactly one invocation; only three `.local/` roots exist |
| `git status --short --untracked-files=all`, `git diff -U0 -- IMPLEMENTATION_STATUS.md`, `git ls-files`, `git show HEAD:…` | Only the five authorized paths; nothing staged; no prior artifact modified |
| Credential / customer-data / dependency / raw-body scans | Zero findings across new source, tests, report, summary, and local evidence |
| Link and placeholder checks | All ten relative links in the report and summary resolve; no `{{PLACEHOLDER}}`, `TODO`, `TBD` |

Warnings observed and accepted: Git emits the documented "LF will be replaced by CRLF" notice for `IMPLEMENTATION_STATUS.md`. No line-ending conversion was performed by this audit.

Nothing failed to reproduce. The live invocation itself was **not** rerun — the implementation's one-invocation allowance was already spent, and the audit prompt forbids it.

## Source/result and scope reconciliation

**Independent source-result classification: `BLOCKED_BY_CONTEXT`.**

Applied before rereading the implementation conclusion:

- `CONNECTOR_CANDIDATE` — requires ≥ 10 valid EUR-price records in one coherent public online scope plus bounded discovery/pagination. Zero prices; the experiment has no discovery or pagination by design. **Not met.**
- `PARTIAL_PUBLIC_ONLY` — requires ≥ 1 reproducible valid public online price. Zero prices. **Not met.**
- `NOT_FEASIBLE` — requires that the *permitted public responses sampled* contained no reproducible current price. Only one detail response was obtained and it was an HTTP 401 access denial, not a public product response with no price in it. Selecting this value would assert more than the evidence supports. **Not selected.**
- `BLOCKED_BY_CONTEXT` — satisfied by the definition's explicit "or a current context stop occurs" branch: the first and only detail request returned HTTP 401 and triggered the mandatory stop. **Selected.**

I inspected the retained 401 body's structure without reproducing its contents: it is a small JSON error object whose keys concern error identity, redirect targets, and a checkout step, and it contains no price-bearing field. This is consistent with an access/context denial and corroborates the classification. It does **not** show what context would be required, that a price exists behind it, or that such context could be obtained within project policy.

- **Public/generic/area/service context demonstrated:** none. `scope_types_observed` is empty. No address, postcode, store, or session context was supplied, and none is authorized.
- **Fields actually observed:** none. `mappings_examined`, accepted candidates, and rejections are all `0`. The 401 was stopped before the parser.
- **Stop conditions encountered:** one — `http_401` on request 2, immediate, no retry, four remaining codes correctly skipped.
- **Justification of claims:** no price, promotion, availability, identifier, coverage, freshness, stability, or official-support claim is made anywhere in the Step 0.6 artifacts. The robots non-disallow is explicitly and repeatedly stated not to be permission. The route is described as undocumented and unsupported throughout. All of this is accurate.

The distinction the prompt demanded is preserved: **no public price was observed on the surface actually sampled**, and that is **not** evidence that no public Esselunga price exists. The mandatory-Esselunga question remains open.

## Summary reconciliation

Each material claim in the implementation summary was checked against source, evidence, or an audit rerun. Every published hash, byte count, request count, timestamp, interval, status, content type, code order, test count, replay figure, and scan result reproduced exactly. The disclosed failures — the integer/boolean availability defect, the stale out-of-host redirect expectation, the shell-quoting `SyntaxError` in the first denial harness, and the state-dependent post-live root test — are consistent with the current code and tests, and the summary discloses rather than hides them.

**No discrepancies**, with one clarification: the summary's row `R2 | Implemented and live-evidenced` states that offline fakes stop on "401/403/429". That is accurate as to *stopping* — 429 does stop immediately and without retry, which I confirmed. It is only the downstream *classification* of a 429 that is imprecise, which is finding `A-011`, not a misstatement in the summary.

## Security, cost, and external actions

| Item | Independent result |
|---|---|
| Credential/secret/customer-data scan | Zero findings across the new probe, tests, research report, summary, and the local evidence root; no sensitive value reproduced in this report |
| Headers, cookies, tokens, addresses retained | None; `RequestRecord` has no header field and the manifest contains none |
| Accounts created, terms accepted | None |
| Paid, free-trial, proxy, CAPTCHA, or browser-automation services | None; imports are Python standard library only |
| Implementation live requests | Exactly **2 of 10** authorized GETs to `spesaonline.esselunga.it` in one invocation; robots first, then detail code `101004`; no retry, no rerun, no fan-out |
| Audit live requests | **0** |
| External writes, mutations, messages, contacts | None; no POST path exists in the module |
| Raw payload handling | Two bodies retained only under gitignored `.local/esselunga-step-00-06-01/`; nothing raw is tracked |
| Prior evidence | `.local/esselunga-step-00-01-01/` and `-00-01-02/` unchanged by hash and timestamp |
| Git state | Repository at `539f445`; nothing staged, committed, pushed, published, or deployed by implementation or by this audit |
| Direct monetary cost | **EUR 0** for implementation and for this audit |

## Residual risks

Accepted by this `PASS`:

- The successful-response contract for this route is still unknown. The parser is validated only against synthetic and audit-authored mappings; no live structured mapping ever reached it.
- `BLOCKED_BY_CONTEXT` names a current access stop. It does not identify the required context, prove a price exists behind it, or suggest that such context could be obtained within project policy. The historical location/store CAPTCHA boundary remains prohibited and was correctly not revisited.
- One code of five was reached. A 401 on `101004` is not proof that the other four, or other codes, behave identically.
- The route is an undocumented client implementation detail and may change or disappear without notice. Robots non-disallow and technical reachability establish no permission, official support, stability, retention, display, or commercial-reuse right; public/commercial rights remain deferred.
- Findings `A-011`, `A-012`, and `A-013` are carried forward as described; none is load-bearing for this cycle's result.
- **Mandatory Esselunga still has no reproduced price.** Steps 0.1 and 0.6 have both closed negatively on different surfaces. This is now an operator routing question, not a technical one.

## Decision and workflow transition

- Audit verdict: `PASS`
- Green flag: `GRANTED`
- Source result: `BLOCKED_BY_CONTEXT`
- New status: `COMPLETE`
- Successor gate: `NOT_PASSED` — `IMPLEMENTATION_PLAN.md` opens Step 0.2 only on "Step 0.6 audit `PASS` with a qualifying Esselunga result, or a later explicit operator routing decision". `BLOCKED_BY_CONTEXT` is not a qualifying result, so Step 0.2 remains `GATED`.
- Next authorized action: obtain a new explicit operator routing decision on mandatory Esselunga. No implementation, no further live probe, and no successor pair is authorized until then.
- Follow-up artifacts created: `NONE`. No Step 0.2 pair, no fix pair, and no other successor artifact was created by this audit, as required for a negative source result.

Esselunga must not be silently dropped. The operator now chooses among, for example: authorizing another bounded public-surface experiment on a different Esselunga surface; accepting the three-retailer fallback path explicitly; or re-sequencing to Step 0.2 with Esselunga left open. That choice is outside this audit's authority.

## Addenda

None.
