---
artifact: implementation_prompt
framework_version: "1.0"
workflow: "WORKFLOW.md"
step_id: "0.6"
step_name: "Esselunga displayable-detail follow-up experiment"
cycle: "initial"
status: "READY"
created_on: "2026-09-08"
implementation_summary: "docs/summary/00-06-01-esselunga-displayable-detail-follow-up.md"
audit_prompt: "docs/audit/00-06-01-esselunga-displayable-detail-follow-up-audit.md"
---

# Implementation prompt — Step 0.6: Esselunga displayable-detail follow-up experiment

## Mission and decision context

Run one new, bounded, reproducible, read-only experiment against the unrequested GET product-detail pattern observed in the Step 0.1 application bundle:

```text
GET /commerce/resources/displayable/detail/code/<product-code>
```

The operator selected decision `A` on 2026-09-08. This is a **new Phase 0 step**, not a reopening of Step 0.1 and not a fix cycle. Step 0.1 remains `COMPLETE` with independent audit verdict `PASS` and source result `NOT_FEASIBLE`.

The purpose is to resolve the one material open question left by the audited evidence: whether a handful of retained sitemap product codes produce a current, reproducible price on this public-looking, but undocumented and unsupported, GET path. The experiment must not claim that the route is an official API, permitted for systematic reuse, stable, complete, commercially reusable, or a proof that Esselunga has no public prices. “No public price was observed on the surface actually sampled” and “no public price exists” are different conclusions; the report must preserve that distinction.

## Required reading

Read completely before changing anything:

1. `AGENTS.md`
2. `WORKFLOW.md`
3. `IMPLEMENTATION_PLAN.md`
4. `IMPLEMENTATION_STATUS.md`
5. this implementation prompt
6. `docs/audit/00-06-01-esselunga-displayable-detail-follow-up-audit.md`
7. `docs/audit/00-01-02-esselunga-online-data-spike-fix-01-audit-report.md`
8. `docs/summary/00-01-02-esselunga-online-data-spike-fix-01.md`
9. `docs/research/00-01-esselunga-online-data-spike.md`, including the dated `2026-09-08` correction
10. `OBJECTIVE.md`, `PLAN.md`, and `GROCERY_DATA_FEASIBILITY.md`, especially Esselunga source/access/location rules
11. `experiments/esselunga/README.md`, `experiments/esselunga/probe.py`, `tests/test_esselunga_spike.py`, `.gitignore`, and the retained Step 0.1 evidence metadata needed to select the five codes

Do not edit any prior prompts, finalized summaries, audit reports, research evidence, or `.local/esselunga-step-00-01-01/` and `.local/esselunga-step-00-01-02/` evidence.

## Preconditions

- Step 0.1 must remain `COMPLETE` with green flag and source result `NOT_FEASIBLE`.
- `IMPLEMENTATION_STATUS.md` must say Step 0.6 is `READY` and link this prompt and its paired audit prompt.
- Confirm both new prompt files exist and record their SHA-256 hashes before changing workflow state or making substantive implementation changes.
- Inspect the complete worktree and preserve unrelated user and prior-cycle changes.
- Confirm the new evidence root `.local/esselunga-step-00-06-01/` is separate from both prior evidence roots. It is covered by the existing `.local/` gitignore rule; do not copy or alter prior raw evidence.
- A locally available, version-checked Python 3.12+ interpreter is required. Do not install packages, create an account, accept terms, or provide billing information. If bare `python` is a Microsoft Store alias or otherwise not the required interpreter, use and record an explicit local interpreter path instead.
- Run all offline verification before the single gated live invocation. If the offline suite, prompt hash check, robots policy, or evidence-root check fails, do not run live.

## Authorized scope

Create an isolated follow-up experiment, not production connector code. The authorized implementation paths are:

```text
experiments/esselunga/displayable_detail_followup.py
tests/test_esselunga_displayable_detail_followup.py
docs/research/00-06-01-esselunga-displayable-detail-follow-up.md
docs/summary/00-06-01-esselunga-displayable-detail-follow-up.md
IMPLEMENTATION_STATUS.md                # current snapshot only
```

The existing Step 0.1 probe, tests, README, research report, summaries, audit reports, prompts, fixtures, and local evidence are inputs and must remain unchanged. A new helper may reuse behavior by importing or reading prior source, but it must not silently change the Step 0.1 implementation or its evidence. No dependency is authorized; use the Python standard library.

The live invocation may contact only the Esselunga-owned host `https://spesaonline.esselunga.it/`, and only these sanitized paths:

1. `GET /robots.txt`, as request 1;
2. up to five direct product-detail paths, using the exact retained sitemap codes `101004`, `101007`, `101008`, `101009`, and `101010`, in that order:
   `GET /commerce/resources/displayable/detail/code/<code>`.

Do not fetch a new sitemap, landing page, bundle, FAQ, search resource, product-set resource, or any other path. Follow only same-host ordinary redirects when the redirect destination is permitted and the remaining request budget allows it; every redirect hop counts against the total ceiling. The run must use no query string or fragment.

## Requirements and deliverables

| ID | Requirement | Evidence expected |
|---|---|---|
| R1 | Implement an isolated follow-up probe with explicit offline/replay and manually gated live modes. The exact gate is `FOOD_MANAGER_RUN_LIVE_ESSELUNGA=1`; live mode must use one sequential invocation with a hard ceiling of 10 total HTTP requests, and the five detail codes must be attempted at most once each. | New probe, offline tests, and manifest proving gate/budget behavior |
| R2 | Fetch and evaluate `robots.txt` first in the live invocation and honor the rules captured in that invocation. Stop immediately, without retry or identity change, on robots disallow, 401, 403, 429, CAPTCHA/challenge, protected/login/checkout redirect, abnormal redirect, unexpected host, abnormal response, transport error, or exhausted request budget. | Request ledger, robots body hash/rules summary, stop-condition tests, and zero disallowed live requests |
| R3 | Request only the five specified detail paths after robots permits them, using GET only, no POST, no query/fragment, no account, address, postcode, store selection, session bootstrap, or protected flow. Record the actual response class and whether it contains a structured product/price mapping. | New local evidence root and report with exact requested classes, code order, request counts, and termination condition |
| R4 | Parse any returned structured mapping into a typed, fail-closed candidate contract. Require stable source identity, non-empty name, UTC observation time, explicit scope, positive decimal current price, EUR currency, and field provenance. Preserve missing fields as null/unknown and never turn absence or invalid input into price zero or availability. | Parser/contract tests covering valid, missing, malformed, locale, zero, negative, non-finite, duplicate, and scope/provenance cases |
| R5 | Produce a machine-readable manifest in `.local/esselunga-step-00-06-01/` with request number, UTC timestamps, method, sanitized URL/path class, status, content type, byte count, redirect class, cache/replay status, payload SHA-256, parser version, per-request stop reason, `requests_used`, `requests_authorized`, and the actual termination condition. | Local manifest/result and tracked report hashes/counts; no raw response is tracked |
| R6 | Keep the default test and replay paths deterministic and network-free. Use only synthetic/minimized fixtures or the new local evidence metadata; do not commit raw retailer bodies or a catalog. | Socket-denied test run, replay result, fixture/provenance checks, and tracked-file inspection |
| R7 | Write the new research report with exact method, environment/interpreter, prompt hashes, code-selection basis, robots decisions, request budget/use, response observations, parsed field counts, scope interpretation, failures/retries/warnings, maintenance risks, direct cost, external actions, and exactly one source-result classification from the fixed vocabulary. | `docs/research/00-06-01-esselunga-displayable-detail-follow-up.md` with evidence links and no unsupported claims |
| R8 | Carry forward audit finding A-008 explicitly. The new robots matcher must not silently inherit the minimum-prefix defect: implement case-insensitive exact-token or unguarded proper-prefix matching with longest-match precedence and wildcard fallback, or state a deliberate threshold as a policy and test/document its consequences. Generic collision tokens such as `food` must not suppress the wildcard group accidentally. | Offline hostile robots tests and explicit report/prompt policy statement |
| R9 | Carry forward audit finding A-009 explicitly. If the implementation or report counts route literals or other extracted tokens, state the exact extraction expression and whether counts are raw, unique, or otherwise normalized. Prefer not to perform bundle extraction in this step; do not publish an unstated literal count. | Tests/report or an explicit statement that no bundle extraction was performed |
| R10 | Use exactly one of `CONNECTOR_CANDIDATE`, `PARTIAL_PUBLIC_ONLY`, `BLOCKED_BY_CONTEXT`, or `NOT_FEASIBLE`, selected conservatively from the observed responses. Report whether a price was observed on the sampled surface, and separately state that the experiment cannot establish that no public price exists. | Classification decision table in the research report, summary, and status claim |

## Source-result definitions

- `CONNECTOR_CANDIDATE`: at least 10 distinct product/listing candidates with valid current EUR prices in one coherent public online scope, with bounded reproducible discovery/pagination and no protected/disallowed dependency.
- `PARTIAL_PUBLIC_ONLY`: at least one valid reproducible public Esselunga online price, but material coverage, discovery, pagination, field, or area limits remain.
- `BLOCKED_BY_CONTEXT`: useful current prices are shown to require a prohibited/protected location or session context, or a current context stop occurs.
- `NOT_FEASIBLE`: the permitted public responses sampled in this bounded experiment contain no reproducible current product price suitable even for a narrow connector.

If evidence falls between classifications, choose the more conservative value and explain the exact boundary. A robots `Allow`, a reachable route, or a client literal is not permission, official support, stability, completeness, or a reuse right.

## Non-goals

Not authorized:

- reopening or fixing Step 0.1, editing any frozen prior artifact, or modifying either prior `.local/` evidence root;
- a new sitemap, bundle, landing, search, product-set, facet, auth, cart, account, checkout, store-selection, postcode, address, or session-context request;
- POST, PUT, DELETE, browser automation, mobile-app reverse engineering, private API discovery, proxy rotation, CAPTCHA solving, WAF evasion, token fabrication, identity/IP evasion, or user-agent rotation;
- a full catalog crawl, more than the five specified product codes, price-history ingestion, production connector, application foundation, database, API, UI, normalization, matching, or any other retailer;
- physical-store/shelf prices, exact stock, delivery availability, loyalty pricing, commercial rights, or legal conclusions;
- account creation/login, credentials, cookies, tokens, precise addresses, customer data, terms acceptance, publication, deployment, commit, push, or repository initialization;
- creating Step 0.2 or any other successor/fix prompt during implementation.

## Constraints and invariants

- Direct monetary cost is exactly EUR 0.
- Use the honest fixed User-Agent beginning `FoodManagerPersonalResearch/0.1`.
- One manually gated live invocation only; concurrency is 1; minimum request-start interval is 2 seconds unless the server requires longer.
- The total request ceiling is 10, including robots, detail requests, and safe same-host redirect hops. No retry after any stop condition.
- Robots is fetched first and honored as captured at that time. Do not infer permission from a non-disallow.
- Transport only sanitized scheme/host/path URLs. No query or fragment is sent or retained in the manifest.
- The five codes are fixed and ordered; no code is requested twice. A missing retained code or invalid local evidence stops the run before live access.
- Raw responses, manifests, and results remain under the new gitignored `.local/esselunga-step-00-06-01/` root. Do not track raw bodies.
- Do not record request/response headers, cookies, CSRF values, session IDs, tokens, exact addresses, or customer data.
- An internal client route is undocumented and unsupported unless Esselunga publishes documentation. A successful response still does not prove permission or production fitness.
- Every price retains retailer, source URL, observation time, currency, scope, and provenance. Availability is not shelf stock.

## Network, external-action, and cost budget

| Item | Authorized limit |
|---|---|
| Default tests/replay | Zero network; run with socket/DNS access denied |
| Implementation live probe | One manually gated invocation; maximum 10 HTTP requests total; Esselunga-owned host only |
| Live endpoint classes | `GET /robots.txt`, then at most five specified `GET /commerce/resources/displayable/detail/code/<code>` paths and permitted same-host redirect hops |
| Methods | GET only in this experiment; no POST/PUT/DELETE |
| Concurrency/interval | 1 / at least 2 seconds between request starts |
| Accounts/credentials/address/postcode/store selection | None |
| External writes/mutations | None |
| Third-party services/dependencies | None |
| Direct monetary cost | EUR 0 |

Mandatory stop conditions are robots disallow, 401, 403, 429, CAPTCHA/challenge, protected or out-of-host redirect, abnormal redirect/response, transport error, unexpected request fan-out, missing/invalid code evidence, or exhausted request budget. Record the exact stop condition even when no price was observed.

## Acceptance criteria

| ID | Criterion |
|---|---|
| AC1 | The complete default test and replay paths make zero network connections and pass with outbound socket/DNS entry points blocked. |
| AC2 | Live mode refuses without the exact gate, cannot exceed 10 total requests, uses one concurrency/minimum interval, fetches robots first, requests no more than the five fixed codes once each, and stops without retry on every declared stop condition. |
| AC3 | The new manifest, research report, and summary reconcile exactly on request count, code order, timestamps, methods, sanitized paths, status/content classes, payload hashes, cache state, `requests_used` versus `requests_authorized`, and termination condition; no sensitive value is present. |
| AC4 | Every accepted candidate has stable identity, non-empty name, positive Decimal EUR price, UTC time, explicit online scope, and provenance; invalid or missing values are rejected and never converted to zero. |
| AC5 | The source-result classification is exactly one fixed vocabulary value, independently defensible, and explicitly distinguishes an unobserved price from proof that no public price exists. |
| AC6 | Offline tests cover ordinary structured detail, shell/empty/malformed responses, valid and invalid prices, scope/provenance, duplicate identity, robots first/disallow/matching, gate, request 11, interval, redirects, 401/403/429, CAPTCHA, abnormal response, transport failure, and budget termination. |
| AC7 | A-008 is either closed by unguarded proper-prefix matching or explicitly bounded by a documented/tested policy; A-009 has an exact extraction expression whenever any literal count is reported. |
| AC8 | No account, credential, paid/free-trial service, proxy, CAPTCHA solver, browser automation, app reverse engineering, POST, address/postcode/store selection, external mutation, publication, deployment, repository initialization, commit, push, or prior-artifact edit occurred; direct cost is exactly EUR 0. |
| AC9 | Only the authorized new-step paths and current status changed; the implementation summary exists, status is `AUDIT_PENDING`, the paired audit prompt is linked, prior Step 0.1 remains `COMPLETE`, and no Step 0.2/successor/fix artifact was created by implementation. |

## Mandatory verification

Use a version-checked local Python 3.12+ interpreter and record its exact path. On this Windows workspace, a valid interpreter path may be:

```powershell
$python = 'C:\Users\andrea.vitobello\miniconda3\python.exe'
if (-not (Test-Path -LiteralPath $python -PathType Leaf)) { throw 'Use another locally available, version-checked Python 3.12+ interpreter and record its path.' }
& $python --version
& $python -m compileall -q experiments tests
& $python -m unittest discover -s tests -p 'test_esselunga_displayable_detail_followup.py' -v
& $python experiments/esselunga/displayable_detail_followup.py --help
& $python experiments/esselunga/displayable_detail_followup.py --offline
```

Before live access, also:

1. recompute SHA-256 for both new frozen prompts and record the values;
2. run the complete new test suite with socket creation, `socket.connect`, and DNS resolution blocked;
3. prove ungated live mode refuses before transport construction or output-root creation;
4. exercise request 11, robots disallow, 401/403/429, CAPTCHA/challenge, protected/out-of-host/abnormal redirects, malformed/oversized response, transport failure, and post-stop no-retry behavior with offline fakes;
5. verify the five exact retained codes and the new output root without changing prior evidence;
6. run the single live invocation only after all offline checks pass:

```powershell
$env:FOOD_MANAGER_RUN_LIVE_ESSELUNGA = '1'
try {
    & $python experiments/esselunga/displayable_detail_followup.py --live --max-requests 10 --output-root .local/esselunga-step-00-06-01
} finally {
    Remove-Item Env:FOOD_MANAGER_RUN_LIVE_ESSELUNGA -ErrorAction SilentlyContinue
}
```

7. never rerun live, even if the response is empty, negative, inconsistent, or interrupted; use cached/minimized evidence for all post-live work;
8. rerun the full offline suite after live access;
9. recompute hashes for all new tracked fixtures/reports, scan repository/new local evidence for credentials, cookies, tokens, exact addresses, headers, and raw bodies, and record counts without printing sensitive values;
10. run `git status --short --untracked-files=all`, `git diff --check`, and artifact/link/placeholder checks; preserve unrelated worktree changes;
11. report every warning, failed attempt, retry, skip, external request, stop condition, account/credential action, cost, and unresolved risk.

## Required handoff

1. Create `docs/summary/00-06-01-esselunga-displayable-detail-follow-up.md` from `docs/summary/IMPLEMENTATION_SUMMARY_TEMPLATE.md`.
2. Record exact evidence for R1–R10 and AC1–AC9, commands/results, prompt and fixture/evidence hashes, request counts, endpoint classes, source-result classification, scope interpretation, warnings, failures, unresolved risks, direct cost, external actions, and worktree state.
3. Update only current fields in `IMPLEMENTATION_STATUS.md`: set Step 0.6 to `AUDIT_PENDING`, link this prompt, its summary, and paired audit prompt, record the implementation source-result claim, preserve Step 0.1 `COMPLETE`, and name the independent audit as the next action.
4. Stop. Do not mark Step 0.6 complete, grant a green flag, perform the formal audit, write an audit report, create Step 0.2 or another successor/fix prompt, or implement any other source.

## Final response

Lead with the follow-up outcome and source-result classification. State explicitly that independent audit is pending. Link the new research report, summary, probe, tests, and local evidence metadata. Report exact offline/live verification, request count/termination, price scope actually observed, the distinction between no observed price and no public price existing, direct cost, account/credential/external actions, and Git state. Do not describe the route or source as approved, official, supported, stable, complete, or commercially reusable.
