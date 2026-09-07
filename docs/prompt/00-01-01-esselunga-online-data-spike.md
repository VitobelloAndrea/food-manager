---
artifact: implementation_prompt
framework_version: "1.0"
workflow: "WORKFLOW.md"
step_id: "0.1"
step_name: "Esselunga public online-data feasibility spike"
cycle: "initial"
status: "READY"
created_on: "2026-09-04"
implementation_summary: "docs/summary/00-01-01-esselunga-online-data-spike.md"
audit_prompt: "docs/audit/00-01-01-esselunga-online-data-spike-audit.md"
---

# Implementation prompt — Step 0.1: Esselunga public online-data feasibility spike

## Mission and decision context

Build and execute a bounded, reproducible, read-only technical spike that determines whether Esselunga public online pages or permitted structured web responses expose enough product and price information for a zero-cost personal-project connector.

Esselunga is mandatory for the intended MVP and has the highest known access risk. Earlier research found a public store directory, an Angular shopping application, structured internal resources, and successful public postcode/street bootstrap calls, but the store-entry flow returned a CAPTCHA-validation failure and the online-shopping robots file restricts several search/state routes. This step must resolve what can be obtained **without** bypassing those boundaries.

This step evaluates technical feasibility and observed scope. It does not prove official API support, legal permission, stable future access, physical-store pricing, complete assortment, real-time availability, or fitness for commercialization. A well-supported negative result is a valid implementation outcome.

## Required reading

Read completely before making changes:

1. `AGENTS.md`
2. `WORKFLOW.md`
3. `IMPLEMENTATION_STATUS.md`
4. `IMPLEMENTATION_PLAN.md`
5. this implementation prompt
6. `docs/audit/00-01-01-esselunga-online-data-spike-audit.md`
7. `OBJECTIVE.md`
8. `PLAN.md`
9. `GROCERY_DATA_FEASIBILITY.md`, especially the executive verdict, Esselunga findings, scraping rules, location semantics, legal risks, and first-experiment sections

## Preconditions

- This is the first workflow cycle; no predecessor audit is required.
- `IMPLEMENTATION_STATUS.md` must say Step 0.1 is `READY` and link this prompt and its paired audit prompt.
- Confirm both artifact files exist and record their SHA-256 hashes before changing workflow state.
- Inspect the entire worktree and list pre-existing files/directories. Preserve all unrelated user changes.
- The repository may not be under Git. Record the result of `git status`; do not initialize Git or create a commit.
- Python must be locally available. Do not install a paid tool, create an account, accept new retailer terms, or provide billing information.
- Before substantive work, set the status snapshot to `IN_PROGRESS` and record the frozen prompt hashes.

## Authorized scope

Create an isolated research spike, not production application code. The authorized implementation paths are:

```text
.gitignore                              # only entries needed for local spike evidence/cache
experiments/esselunga/
tests/test_esselunga_spike.py
docs/research/00-01-esselunga-online-data-spike.md
docs/summary/00-01-01-esselunga-online-data-spike.md
IMPLEMENTATION_STATUS.md                # current snapshot only
```

The spike may use Python standard-library modules. If an external open-source dependency is genuinely necessary, first document why the standard library is insufficient and add the smallest reproducible dependency declaration; do not scaffold Django or the future application. A dependency must not send telemetry, require an account, or incur cost.

The live probe may access only public Esselunga-owned HTTP(S) resources reached from:

- `https://www.esselunga.it/`
- `https://spesaonline.esselunga.it/`

It may retrieve the relevant `robots.txt`, public landing/bootstrap pages, public store-directory resource, static frontend assets needed to identify response contracts, and public product/detail/category resources that are not disallowed or protected. Follow ordinary redirects within those hosts. Do not use search engines, third-party scraper APIs, retailer mobile applications, customer accounts, or checkout/cart flows as data sources for the probe.

## Requirements and deliverables

| ID | Requirement | Evidence expected |
|---|---|---|
| R1 | Implement a small documented probe with explicit `--offline`/replay and manually gated `--live` modes. Live mode must be impossible without `FOOD_MANAGER_RUN_LIVE_ESSELUNGA=1`, sequential, and hard-limited to at most 25 HTTP requests for the entire invocation. | `experiments/esselunga/` source/README plus offline tests proving gate and budget enforcement |
| R2 | Fetch and evaluate the applicable robots files before other live discovery. Refuse paths disallowed for the probe user agent. Stop the entire live run on 401, 403, 429, CAPTCHA/challenge content, or a redirect to login/checkout/protected state. No retries are allowed after a stop response. | Request ledger, policy result, tests for disallow and all stop conditions |
| R3 | Attempt the minimum public flow needed to identify an online catalog/price path. Where accessible, parse up to 20 distinct product/listing candidates with source URL, retailer identifier or stable source key, name, brand, package text, current price, currency, unit price, reference/promotion price, promotion dates/text, explicit online availability, image URL, ingredients/nutrition presence, and raw scope indicators. Missing fields remain null/unknown. | Local gitignored live output, minimized replay fixture, parser tests, research report field matrix |
| R4 | Represent each parsed candidate in a typed/validated spike contract containing `source`, `source_url`, `retailer_product_id`, `observed_at_utc`, `scope_type`, `scope_reference`, `current_price`, `currency`, and field-presence/provenance information. Use decimal-safe price parsing and reject missing/non-positive/malformed current prices rather than converting them to zero. | Contract implementation and unit tests for valid/missing/malformed/locale price cases |
| R5 | Produce a machine-readable request/evidence manifest recording UTC time, ordered request number, method, sanitized URL/path class, status, content type, byte count, redirect class, cache/replay status, payload SHA-256, parser version, and stop reason. Do not record cookies, tokens, exact street/address input, or response bodies in the tracked report. | Local manifest plus summarized tracked evidence; secret/privacy tests or inspection |
| R6 | Make the default test suite and replay path deterministic and network-free. Use synthetic or strictly minimized fixtures sufficient to cover ordinary product, promotion, unavailable, missing field, schema drift, duplicate, pagination, robots, budget, and challenge cases. Do not commit a full retailer response/catalog. | `tests/test_esselunga_spike.py`, fixtures, successful socket/network-denied test run |
| R7 | Write `docs/research/00-01-esselunga-online-data-spike.md` with exact method, environment, prompt hashes, request budget/use, endpoints by class, robots decisions, response observations, parsed-field counts, sample records minimized to necessary fields, price/scope interpretation, failed attempts, maintenance risks, and one source-result classification from the fixed vocabulary below. | Completed research report with evidence links/hashes and no unsupported claims |
| R8 | The source-result classification must be reproducible and use exactly one value: `CONNECTOR_CANDIDATE`, `PARTIAL_PUBLIC_ONLY`, `BLOCKED_BY_CONTEXT`, or `NOT_FEASIBLE`. Apply the definitions below without upgrading weak evidence. | Report decision table and summary classification agree |
| R9 | Create the implementation summary from the repository template, move current status to `AUDIT_PENDING`, report exact direct cost/accounts/external actions, and stop without implementing another retailer or application foundation. | Summary/status links and correct workflow state |

### Source-result definitions

- `CONNECTOR_CANDIDATE`: at least 10 distinct product/listing candidates with valid current EUR prices are reproducibly parsed from one coherent public online scope; stable discovery/pagination for a bounded subset is demonstrated; no protected or disallowed path is necessary.
- `PARTIAL_PUBLIC_ONLY`: at least one valid public Esselunga online price is reproducibly parsed, but coverage, discovery, pagination, field completeness, or area context is materially limited. The result could support a narrow/best-effort connector, not a complete source.
- `BLOCKED_BY_CONTEXT`: public bootstrap or product metadata is reachable, but useful current prices require a location/session/protected path that the source rules prohibit or that returns a stop condition.
- `NOT_FEASIBLE`: the permitted public surface provides no reproducible current product price suitable even for a narrow connector.

If evidence falls between classifications, select the more conservative one and explain why.

## Non-goals

Not authorized:

- Django/application scaffolding, database models, migrations, API, web UI, authentication, shopping lists, alerts, normalization, matching, or Open Food Facts;
- Carrefour, Unes, Pam, Lidl, or any other retailer;
- a full Esselunga catalog crawl or price-history job;
- physical-store prices, exact shelf stock, ordering, basket/cart, checkout, loyalty/Fidaty, or personalized promotions;
- account creation/login, customer credentials, address harvesting, or exact personal address persistence;
- CAPTCHA solving, WAF evasion, token fabrication, proxy rotation, user-agent rotation, browser fingerprinting, residential IPs, or mobile-app reverse engineering;
- requesting a robots-disallowed path for the probe;
- copying community scraper code or using Pepesto, Parse.bot, Apify, Anakin, or another extraction service;
- legal conclusions, public data publication, deployment, contact with Esselunga, or monetization work;
- commits, pushes, or repository initialization.

## Constraints and invariants

- Direct cost remains EUR 0. Do not start any trial that needs billing details.
- Use an honest fixed User-Agent beginning `FoodManagerPersonalResearch/0.1`.
- Live requests are sequential with at least two seconds between requests unless the server explicitly requires a longer interval. Do not add random evasion behavior.
- Use at most one manually invoked live probe during implementation, with no more than 25 total requests. Debug parsers against cached/replay/synthetic content.
- Fetch robots before any other path except unavoidable redirect/bootstrap mechanics; record which rules are applied.
- Stop on denial/challenge and do not retry or switch identity/IP/tool.
- Do not send a real person's exact address. A postcode or non-sensitive public location may be used only if the permitted ordinary flow requires it and does not enter a protected/disallowed route; record only coarse area and a hash/non-identifying label.
- Raw live responses and request manifests remain under `.local/` and are excluded by `.gitignore`. The tracked report includes only hashes, counts, schema/field descriptions, and a minimal factual sample.
- Do not log request/response headers that could contain cookies, CSRF values, session IDs, or tokens.
- Do not claim a product is available unless an explicit source field says so; label it online availability.
- Do not infer area/store scope. Use `online_generic`, `online_area`, `unknown_online`, or `not_applicable` based only on evidence.
- A reachable internal JSON route remains undocumented/unsupported unless Esselunga publishes developer documentation.
- A negative result must not be worked around by widening scope.

## Network, external-action, and cost budget

| Item | Authorized limit |
|---|---|
| Default tests | Zero network; run successfully with socket access denied |
| Implementation live probe | One manually gated invocation; maximum 25 HTTP requests total; Esselunga-owned hosts only |
| Concurrency | 1 |
| Minimum interval | 2 seconds, or longer if instructed |
| Accounts/credentials | None |
| Exact addresses/customer data | None |
| External writes/mutations | None; HTTP GET/HEAD only unless an ordinary public bootstrap strictly requires a non-mutating POST and robots/policy permit it. Document any POST before use |
| Third-party services | None |
| Direct monetary cost | EUR 0 |

Mandatory stop conditions: 401, 403, 429, CAPTCHA/challenge marker, protected/login/checkout redirect, robots disallow, explicit automated-access denial, unexpected request fan-out, or exhausted request budget.

## Acceptance criteria

| ID | Criterion |
|---|---|
| AC1 | The default verification and replay paths make zero network requests and pass while outbound sockets are blocked or monkeypatched to fail. |
| AC2 | Live execution cannot start without the exact environment gate, cannot exceed 25 requests, uses concurrency one/minimum interval, reads robots first, and stops without retry on every declared stop condition. |
| AC3 | The research report and manifest reconcile exactly on request count, timestamps, status/content-type classes, payload hashes, cache state, stop condition, and paths requested; no secret/session/personal-address value is present. |
| AC4 | Every accepted price candidate has a distinct stable source key/URL, non-empty name, positive decimal current price, EUR currency, UTC observation time, explicit online scope classification, and field provenance. Missing/invalid prices are rejected, not stored as zero. |
| AC5 | The chosen source-result classification follows the fixed definition and is supported by direct evidence. Audit success does not require a positive classification. |
| AC6 | Offline tests cover ordinary, promotion, unavailable, missing/malformed price, locale decimal, duplicate, pagination, schema drift, robots disallow, budget exhaustion, redirect, 401/403/429, and CAPTCHA cases. |
| AC7 | No account, credential, paid/free-trial service, proxy, CAPTCHA solver, app reverse engineering, public deployment, external mutation, Git initialization, or commit occurred; direct cost is exactly EUR 0. |
| AC8 | Only authorized paths changed, implementation summary exists, status is `AUDIT_PENDING`, the audit prompt is linked, and no successor/fix prompt or other retailer/application implementation was created. |

## Mandatory verification

Run and record exact output for the available interpreter command; prefer `python` on this Windows workspace:

```powershell
python --version
python -m compileall -q experiments tests
python -m unittest discover -s tests -p "test_esselunga_spike.py" -v
python experiments/esselunga/probe.py --help
python experiments/esselunga/probe.py --offline
```

Prove the default commands are offline by blocking or monkeypatching socket connection creation during the full unit-test/replay run. Also:

1. Compute SHA-256 for the frozen implementation/audit prompts before implementation and for every minimized tracked fixture/evidence file after implementation.
2. Demonstrate that live mode without `FOOD_MANAGER_RUN_LIVE_ESSELUNGA=1` refuses before network access.
3. Demonstrate request 26 is impossible with `--max-requests 25` using an offline fake transport.
4. Demonstrate robots-disallowed paths and 401/403/429/CAPTCHA/protected redirects stop without retry using offline fakes.
5. Run the one allowed live invocation only after the offline tests pass:

```powershell
$env:FOOD_MANAGER_RUN_LIVE_ESSELUNGA = '1'
python experiments/esselunga/probe.py --live --max-requests 25 --output-root .local/esselunga-step-00-01-01
Remove-Item Env:FOOD_MANAGER_RUN_LIVE_ESSELUNGA
```

If live execution is unsafe, inconsistent with current robots/terms, or encounters a stop condition, stop and classify from the available evidence. Do not rerun live.

6. Re-run the complete offline suite after live execution using only cached/minimized replay evidence.
7. Scan tracked files for credential-like assignments, cookies/tokens, exact addresses, and accidental raw payloads; record the command and count.
8. Run `git status` and record the expected “not a git repository” result if unchanged. Do not initialize Git.
9. Report every warning, skip, failed attempt, dependency addition, and network request.

## Required handoff

1. Create `docs/summary/00-01-01-esselunga-online-data-spike.md` from `docs/summary/IMPLEMENTATION_SUMMARY_TEMPLATE.md`.
2. Record evidence for R1–R9 and AC1–AC8, exact commands/results, prompt and fixture hashes, request ledger totals, source-result classification, scope interpretation, warnings, failures, unresolved risks, direct cost, external actions, and worktree state.
3. Update `IMPLEMENTATION_STATUS.md` only as a current snapshot: set Step 0.1 to `AUDIT_PENDING`, link the prompt, summary, and paired audit prompt, record the source result as an implementation claim, and make independent audit the next authorized action.
4. Stop. Do not mark Step 0.1 complete, issue a green flag, perform the formal audit, write the audit report, create Step 0.2 artifacts, or implement any successor.

## Final response

Lead with the technical spike outcome and its source-result classification. State that independent audit is pending. Link the research report, implementation summary, probe, and tests. Report exact offline/live verification, HTTP request count, any stop condition, price scope demonstrated, direct cost, account/credential/external actions, and Git/commit state. Do not describe the source as approved, official, complete, stable, or commercially reusable.

