---
artifact: implementation_summary
framework_version: "1.0"
workflow: "WORKFLOW.md"
step_id: "0.6"
step_name: "Esselunga displayable-detail follow-up experiment"
cycle: "initial"
implementation_prompt: "docs/prompt/00-06-01-esselunga-displayable-detail-follow-up.md"
audit_prompt: "docs/audit/00-06-01-esselunga-displayable-detail-follow-up-audit.md"
status: "READY_FOR_AUDIT"
completed_on: "2026-09-08"
code_reference: "539f445ae771337300a1f9c89765d741068a8a82 + uncommitted Step 0.6 worktree"
source_result: "BLOCKED_BY_CONTEXT"
direct_cost_eur: "0"
---

# Implementation summary — Step 0.6: Esselunga displayable-detail follow-up experiment

## Outcome

The isolated follow-up experiment is implemented and ready for independent audit. The implementation source-result claim is **`BLOCKED_BY_CONTEXT`**.

The only gated live invocation made 2 of 10 authorized sequential GET requests. `robots.txt` was request 1 and did not disallow the fixed detail path. Request 2 targeted retained code `101004` and returned HTTP 401 `application/json`; the probe stopped immediately with `http_401`, made no retry, and did not request the four remaining codes. No valid product candidate or current price was observed, and no price scope was established.

The classification is based on the fixed definition's current-context-stop branch. It does not prove that a price exists behind authentication/context, that no public Esselunga price exists, or that the route is official, supported, permitted, stable, complete, or commercially reusable. Step 0.1 remains `COMPLETE` with audit `PASS` and `NOT_FEASIBLE`; Step 0.2 remains `GATED`. Independent Step 0.6 audit is pending; this implementation grants no green flag.

## Scope delivered

- Added an isolated standard-library probe with deterministic `--offline` replay and exactly gated `--live` mode.
- Enforced the Esselunga online host, GET only, no query/fragment, robots first, five fixed ordered codes, direct attempts at most once, maximum 10 total requests including redirects, concurrency 1, minimum two-second request-start interval, no retries, and every frozen stop condition.
- Validated both prior retained manifest hashes and their first-five code order before output or transport construction.
- Added a typed fail-closed candidate contract requiring path-bound stable identity, non-empty name, positive `Decimal` price, explicit EUR, UTC time, `unknown_online` scope, and field provenance. Missing optional fields remain null and availability is never inferred from reachability.
- Added a machine-readable manifest/result plus raw-body evidence under the new gitignored `.local/esselunga-step-00-06-01/` root.
- Closed A-008 with a documented/tested case-insensitive exact-product-token-only robots policy; every proper prefix, including `food`, falls back to wildcard.
- Carried A-009 explicitly: no bundle extraction occurred and no route-literal/extracted-token count is published.
- Added 39 offline tests covering parser, evidence, policy, gate, budget, pacing, redirects, all mandatory stops, replay, and reconciliation.
- Performed the single authorized live invocation, post-live offline checks, evidence reconciliation, privacy/security scans, research report, summary, and workflow handoff.

No requested item was intentionally omitted. Codes `101007`, `101008`, `101009`, and `101010` were not requested because HTTP 401 is an immediate mandatory stop, not because scope was reduced. No Step 0.1 artifact, prior local evidence, Step 0.2/successor/fix artifact, production connector, retailer/application work, dependency, or audit report was changed or created.

## Requirement evidence

| Requirement | Implementation status | Evidence |
|---|---|---|
| R1 | Implemented | [Probe](../../experiments/esselunga/displayable_detail_followup.py) has mutually exclusive offline/live modes, exact gate, maximum 10, and one direct loop over `FIXED_CODES`; existing evidence refuses a second actual invocation. Tests prove refusal, bounds, and code order. |
| R2 | Implemented and live-evidenced | Live ledger request 1 is robots. Offline fakes stop without retry on disallow, 401/403/429, all challenge markers, protected/out-of-host/abnormal redirects, abnormal/empty/malformed/oversized responses, transport failure, and budget. Live stopped on request 2 HTTP 401. |
| R3 | Implemented and live-evidenced | Only GET `/robots.txt` and GET detail code `101004` were sent. No query, fragment, POST, account, address, postcode, store selection, session bootstrap, or protected flow was used. Four remaining codes were skipped after the mandatory stop. |
| R4 | Implemented; no live candidate | Candidate/parser tests cover complete structured details, missing/malformed/locale/zero/negative/float/non-finite values, explicit currency, scope, UTC, provenance, identity mismatch, duplicate identity, and availability. The live 401 was stopped before parsing; absence remained absence. |
| R5 | Implemented and reconciled | [Manifest](../../.local/esselunga-step-00-06-01/manifest.json) has two ordered rows with every required request field, response class, exact stop, used/authorized values, parser/policy versions, retained-code basis, and robots summary. Two bodies reconcile with zero byte/hash/file mismatches. |
| R6 | Implemented | Default replay is embedded minimized synthetic data; it makes 0 requests. The full suite and replay pass under an outer socket-construction/connection/DNS denial harness. No raw body is tracked. |
| R7 | Implemented | [Research report](../research/00-06-01-esselunga-displayable-detail-follow-up.md) records environment, hashes, selection basis, robots policy, exact live ledger, fields/scope, tests, failures, warnings, classification, risk, cost, and external actions. |
| R8 | Implemented | `RobotsRules` uses explicit case-insensitive exact-token-only selection with wildcard fallback and longest path-rule precedence. Proper-prefix and generic collision hostile cases are asserted; the manifest records the policy. |
| R9 | Implemented | The probe did not read/extract the application bundle. Report and summary state that no route-literal or extracted-token count was produced; no unstated extraction count exists. |
| R10 | Implemented | Result, report, summary, and status use exactly `BLOCKED_BY_CONTEXT`; all distinguish zero observed prices from proof that no public price exists. |

## Acceptance-criterion evidence

| Criterion | Implementation status | Evidence |
|---|---|---|
| AC1 | Pass in implementation verification | Outer denial harness: 39 tests successful, socket creation 0, connection 0, DNS 0; replay requests 0; ungated output absent. |
| AC2 | Pass in implementation verification | Exact gate; request 11 blocked; robots first; direct codes ordered/unique; concurrency 1; two-second fake/live pacing; redirect hops counted; all stop fakes suppress later transport. Actual invocation used 2/10 and stopped on 401. |
| AC3 | Pass in implementation verification | Manifest/result/report/summary agree on two GET rows, UTC window, paths, code, 200/401, content classes, hashes, live cache state, 2/10, and `http_401`. Sensitive scan returned zero matches. |
| AC4 | Pass for contract; no live candidate | Hostile parser tests enforce stable identity, non-empty name, positive Decimal EUR, UTC, explicit scope, and provenance. No live value was accepted or converted to zero/availability. |
| AC5 | Implementation claim made conservatively | `BLOCKED_BY_CONTEXT` follows current HTTP 401; artifacts explicitly state the narrower evidence and absence limitation. Independent classification remains for audit. |
| AC6 | Pass in implementation verification | Thirty-nine tests assert ordinary structured, shell/empty/malformed, price/scope/provenance/duplicate, robots/gate/request 11/interval/redirect, 401/403/429/challenge/abnormal/transport/budget/post-stop cases. |
| AC7 | Pass in implementation verification | A-008 exact-token policy and consequences are documented/tested. A-009 is satisfied by no bundle extraction and no extracted literal count. |
| AC8 | Pass in implementation verification | No prohibited method, account, credential, service, bypass, context input, mutation, publication, deployment, Git action, or cost occurred. |
| AC9 | Implemented for handoff | Only authorized Step 0.6 source/test/research/summary and current status changed. Status is `AUDIT_PENDING`; Step 0.1 is preserved; Step 0.2 stays gated; no successor/fix/audit-report artifact exists. |

## Files changed

### Step 0.6 implementation

- [displayable_detail_followup.py](../../experiments/esselunga/displayable_detail_followup.py) — isolated probe, parser/contract, robots/policy guards, evidence writer, replay, and CLI; SHA-256 `BA0EACDC6DEFE03C7F7F81A6B87D08B284F1F4B47FC9243B1152343D4791BB0A`.
- [test_esselunga_displayable_detail_followup.py](../../tests/test_esselunga_displayable_detail_followup.py) — 39 network-denied unit/integration tests; SHA-256 `7D2ECABB99F1B6EAE0BFB7C3A1786472A014074DC54CE025C0D001E0C0E8CA23`.
- [Research report](../research/00-06-01-esselunga-displayable-detail-follow-up.md) — source-method/result evidence; SHA-256 `30E71F99BD082807E95944CFC5BFF2DA9CC75848FDC64EF2EE0AA5B6547FB7C5`.
- This implementation summary.
- `IMPLEMENTATION_STATUS.md` — current Step 0.6 state/result/links/next-action fields only.

### Local gitignored evidence

- `.local/esselunga-step-00-06-01/manifest.json`, `result.json`, and two raw bodies. Exact hashes are below.
- `.local/esselunga-step-00-01-01/` and `.local/esselunga-step-00-01-02/` were read only; their retained manifest hashes and code order remain unchanged.

There were no unrelated worktree changes at implementation start. No existing tracked source or prior cycle artifact was edited. Nothing is staged or committed.

## Design and contract decisions

- The actual output root must resolve exactly to `.local/esselunga-step-00-06-01/` and be absent/empty. Retained-evidence validation happens before writer or transport construction. Existing evidence locks out a second actual invocation.
- `sanitize_url` rejects rather than strips query/fragment, credentials, foreign hosts, non-HTTPS schemes, and nonstandard ports. Initial requests are exact fixed paths.
- Same-host redirect hops are separately logged and budgeted. Only the same code's permitted detail shape (or robots shape for robots) may be followed; protected, foreign, query-bearing, missing, code-changing, repeated, and otherwise abnormal targets stop.
- User-agent group selection uses exact product token only. This deliberate A-008 policy avoids guessing which partial token a source intended and prevents generic `food` from overriding wildcard policy.
- A path code can supply stable source identity when a response omits its own identifier; an exposed response identifier must match the requested code. Name, current price, and currency must come explicitly from a structured mapping.
- Currency symbols/case normalize to EUR, but missing currency is rejected. Prices accept integer, `Decimal`, and validated decimal strings, never binary float; zero, negative, malformed, and non-finite values fail closed.
- Every accepted live candidate would be labeled `unknown_online` because no address, postcode, store, or session context is authorized. That does not imply generic national or physical-store scope.
- Any 401/403 or protected/challenge response with zero public prices takes the fixed `BLOCKED_BY_CONTEXT` branch. A positive public price would take `PARTIAL_PUBLIC_ONLY`; five fixed codes cannot satisfy the 10-record `CONNECTOR_CANDIDATE` threshold.
- Raw bodies are local evidence only. Manifest/report surfaces only sanitized URLs, classifications, times, sizes, and hashes.

## Verification evidence

| Command/check | Mode | Result | Exact output/evidence summary |
|---|---|---|---|
| `Get-FileHash` on frozen prompt pair | Offline/read-only | Pass | Implementation `374EEDB60…F1D0E`; audit `F190A0A2…C0AB2`; exact matches before state change, pre-live, and post-live. |
| `& 'C:\Users\andrea.vitobello\miniconda3\python.exe' --version` | Offline | Pass | `Python 3.13.13`. |
| `& $python -m compileall -q experiments tests` | Offline | Pass | Final exit 0, no output. |
| `& $python -m unittest discover -s tests -p 'test_esselunga_displayable_detail_followup.py' -v` | Offline/socket-denied | Pass after corrections | Final `Ran 39 tests`, `OK`; pre-live and post-live passed after the disclosed test fixes. |
| `& $python experiments/esselunga/displayable_detail_followup.py --help` | Offline | Pass | Exit 0; exclusive offline/live modes, exact gate, 1–10 ceiling, and output root shown. |
| `& $python experiments/esselunga/displayable_detail_followup.py --offline` | Offline | Pass | 2 accepted synthetic candidates, 2 rejections, 3 samples, 0 requests, parser `0.1.0`. |
| Outer socket/DNS denial harness | Offline | Pass after quoting correction | Final post-live run: 39 successful, socket creation 0, connection 0, DNS 0, replay requests 0, ungated exit 2/root absent. |
| Direct and instrumented ungated checks | Safety | Expected refusal | Exact gate missing: exit 2, no retained evidence read, transport construction, HTTP request, or output creation. |
| Retained code-evidence validation | Offline/read-only | Pass | Both prior manifest hashes match; both yield fixed first five `101004,101007,101008,101009,101010`. Invalid/missing evidence fake stops before output/transport. |
| Single exact live command from prompt | Live/read-only | Safe mandatory stop | Exit 0; one invocation; 2 GETs; robots first; detail `101004` returned 401; no retry; `BLOCKED_BY_CONTEXT`; gate removed. |
| Manifest/body/result reconciliation | Offline/local | Pass | 2 rows / 2 bodies; 0 request-number, byte, hash, or file mismatches; methods GET; statuses 200/401; interval 2.025885 s; termination `http_401`. |
| Sensitive/prohibited-content scan | Offline/read-only | Pass | Zero credential assignment, sensitive header value, private-key marker, exact-address, high-entropy token assignment, forbidden context input, paid/proxy/CAPTCHA/browser dependency, or tracked raw-body findings. |
| Prior-evidence integrity | Offline/read-only | Pass | Both prior manifest/result and all prior response hashes remain the recorded values; no prior file was added, removed, or modified. |
| Link/placeholder/artifact checks | Offline/read-only | Pass | No unresolved template placeholder or broken relative artifact link; paired prompt paths match; no Step 0.6 audit report, Step 0.2 pair, or fix/successor pair. |
| `git status --short --untracked-files=all` / cached diff / HEAD | Offline/read-only | Recorded | Only five authorized Step 0.6/current-status paths; nothing staged; HEAD `539f445ae771337300a1f9c89765d741068a8a82`. |
| `git diff --check` | Offline/read-only | Warning recorded | Markdown trailing-double-space hard breaks in changed status header lines plus LF-to-CRLF future-normalization warning; no conversion performed. |

The exact single live command was:

```powershell
$env:FOOD_MANAGER_RUN_LIVE_ESSELUNGA = '1'
try {
    & $python experiments/esselunga/displayable_detail_followup.py --live --max-requests 10 --output-root .local/esselunga-step-00-06-01
} finally {
    Remove-Item Env:FOOD_MANAGER_RUN_LIVE_ESSELUNGA -ErrorAction SilentlyContinue
}
```

It was executed once only and will not be rerun by implementation.

### Frozen, tracked, and local evidence hashes

| File | Bytes | SHA-256 |
|---|---:|---|
| Implementation prompt | 20,334 | `374EEDB60C40A8CB4B06C9A2C9E640084662FC033D03A61FF12C8D5E166F1D0E` |
| Audit prompt | 14,116 | `F190A0A281F27080437EE5F45916DE31B99047B11E2E87F198D1BDBAB81C0AB2` |
| Probe | 52,567 | `BA0EACDC6DEFE03C7F7F81A6B87D08B284F1F4B47FC9243B1152343D4791BB0A` |
| Tests | 38,186 | `7D2ECABB99F1B6EAE0BFB7C3A1786472A014074DC54CE025C0D001E0C0E8CA23` |
| Research report | 15,659 | `30E71F99BD082807E95944CFC5BFF2DA9CC75848FDC64EF2EE0AA5B6547FB7C5` |
| Manifest | 3,554 | `1CF8F4D327F13126B38BACEAAEDA747C67C400E5E2F1BD82CA9160BE36028C45` |
| Result | 1,921 | `B54652EFE3B10D44359C35EE915644799329521282AA08B0EB123B49420F7AF5` |
| Robots body | 472 | `C6375A5F34890301E26532A907FF3C7EBC04D3A944B6C6ACF31714636AF89643` |
| Detail 401 body | 310 | `BD212794646A26D8EDB8CE35DB5296EFF56211EC9C98C7483C2D2CFFF39993E5` |

## Live requests and source evidence

| Field | Value |
|---|---|
| Live run performed | Yes; exactly one implementation invocation |
| Manual gate used | Exact `FOOD_MANAGER_RUN_LIVE_ESSELUNGA=1`, removed in `finally` |
| UTC start/end | `2026-09-08T20:36:16.925695Z` / `2026-09-08T20:36:19.025766Z` |
| Total HTTP requests | **2 used / 10 authorized**; sequential GET only; no retry |
| Hosts and endpoint classes | `spesaonline.esselunga.it`: 1 robots, 1 displayable detail for code `101004` |
| Location/service context | None; no account, address, postcode, store, session bootstrap, or service context |
| Status/content types | 200 `text/plain` (472 B), then 401 `application/json` (310 B) |
| Cache/replay behavior | Both live rows record `live`; synthetic replay remains separate and uses 0 requests |
| Stop condition encountered | `http_401` on request 2; immediate no-retry termination |
| Raw retention | Four files under gitignored `.local/esselunga-step-00-06-01/`; no raw body tracked |

The complete two-row request ledger and field/scope matrix are in the [research report](../research/00-06-01-esselunga-displayable-detail-follow-up.md). No price was observed on the sampled surface. That is not proof that no public price exists.

## Deviations and failed attempts

- No frozen scope, source, method, host, code, budget, access, privacy, or cost rule was changed.
- The first 38-test run found the integer-versus-boolean availability defect. It was fixed before live access; no invalid availability now passes.
- A later offline run failed one test whose expected out-of-host redirect label had not been updated after the implementation gained the more precise `redirect_outside_allowed_host` reason. The test expectation was corrected.
- The first outer denial harness suffered command-line quote removal and exited with a Python `SyntaxError` before importing the tests. It made no request or repository/evidence write. Encoding the same harness for transport to the interpreter produced the authoritative pass.
- The first post-live suite failed one test because it asserted that the now-valid live evidence root was empty. The test was made state-independent with a temporary expected root and explicit existing-evidence refusal; the full post-live suite and outer harness then passed.
- The live HTTP 401 is the actual source stop. It was not retried, bypassed, or turned into a parser result. Four fixed codes were skipped as required.
- No mandatory check remained skipped. No live rerun, hidden request, challenge, redirect, account action, credential use, external mutation, or cost occurred.
- `git diff --check` and Git status emit the documented Markdown hard-break/LF-to-CRLF warnings; no normalization was performed.

## Unresolved risks and limitations

- Source/access: only one detail code was reached before a current 401 stop. The successful detail schema and whether any valid price could be returned remain unknown.
- Classification: `BLOCKED_BY_CONTEXT` does not identify the required context or prove a price behind it. Audit must independently apply all four definitions.
- Engineering: structured mapping behavior is supported by synthetic tests only; no live mapping reached the parser.
- Scope/data quality: no generic/area/service/store price scope, discovery, pagination, coverage, freshness, availability, promotion, or stability was established.
- Policy/rights: robots non-disallow and technical reachability grant no permission, official status, retention/display right, or commercial reuse right. Public/commercial rights remain deferred.
- Privacy/security: no personal or customer context was used. Any future context experiment would require a new frozen authorization and must not cross the historical CAPTCHA boundary.
- Future cost/quota: none introduced. Direct spend remains EUR 0; further external work is not authorized by this handoff.

## Security, cost, and external actions

| Item | Result |
|---|---|
| Credential/secret scan | Zero matches for credential assignments, sensitive header values, private-key markers, exact street addresses, and high-entropy token assignments across the Step 0.6 tracked/local scopes; no sensitive values printed |
| Accounts created or terms accepted | None |
| Credentials/cookies/customer data used | None; no token, address, postcode, store, or session input supplied or retained |
| Paid/free-trial services | None; no billing details, provider account, proxy, or CAPTCHA service |
| Dependencies | Python standard library only; no installation or declaration change |
| Direct monetary cost | EUR 0 |
| External requests | Exactly 2 GETs to `spesaonline.esselunga.it` in the single gated invocation; 0 other requests |
| External writes/mutations/messages | None; no POST, retailer state change/contact, account action, or third-party message |
| Git initialization/commit/push/deploy | None; existing repository only; nothing staged, committed, pushed, published, or deployed |

## Audit handoff

- Audit prompt: `docs/audit/00-06-01-esselunga-displayable-detail-follow-up-audit.md`
- Current workflow state: `AUDIT_PENDING`
- Source-result implementation claim: `BLOCKED_BY_CONTEXT`
- Claims requiring particular scrutiny: prompt hashes; retained-code manifest hashes/order; exact-token-only A-008 policy; no bundle extraction/A-009 count; gate/root lockout; robots-first order; two-row body/hash reconciliation; 2.025885-second interval; immediate 401 no-retry stop; zero candidates/scope; classification boundary; privacy scan; prior evidence integrity; authorized worktree boundary.
- Local evidence: `.local/esselunga-step-00-06-01/`.
- Expected next action: independent Step 0.6 audit only; no successor implementation is authorized.

The independent auditor must choose workflow verdict and source result separately, make zero live requests, and treat this summary as claims rather than proof. This implementation does not mark Step 0.6 complete or grant a green flag.

## Addenda

None.
