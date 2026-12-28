# Food Manager — Detailed Implementation Plan

Status: executable roadmap  
Last updated: 2026-09-09  
Current authorization: [IMPLEMENTATION_STATUS.md](IMPLEMENTATION_STATUS.md) controls; Steps 0.1 and 0.6 are closed, and the operator has authorized Step 0.7 as the active authenticated Esselunga discovery step

## Document role and authority

This document converts the strategic phases in [PLAN.md](PLAN.md) into small, auditable implementation steps. It does not replace [OBJECTIVE.md](OBJECTIVE.md), [PLAN.md](PLAN.md), or [GROCERY_DATA_FEASIBILITY.md](GROCERY_DATA_FEASIBILITY.md).

When the documents differ:

1. the user's latest explicit scope decision controls;
2. `OBJECTIVE.md` controls product intent and exclusions;
3. `PLAN.md` controls strategic phase goals;
4. this document controls implementation sequence and step gates;
5. [IMPLEMENTATION_STATUS.md](IMPLEMENTATION_STATUS.md) controls the one action currently authorized;
6. the active frozen prompt controls the exact implementation boundary for that cycle.

The 2026-09-04 retailer decision supersedes the older first-experiment ordering in the feasibility report:

- MVP target: **Esselunga, Carrefour, Unes, and Pam** online prices;
- minimum trimmed MVP, only if needed: **Esselunga, Carrefour, and Unes**;
- Esselunga is mandatory and is investigated first;
- Lidl and all other retailers are Wave 2;
- prices may be generic online or area/service scoped; physical-store pricing is not required;
- stock and assortment are best-effort, not guaranteed real time;
- direct monetary cost must remain EUR 0 unless the user explicitly changes that constraint.

The user's 2026-09-06 production-rights decision supersedes only the timing of the older Phase 0 rights gate in `PLAN.md`: production-rights approval is deferred until public release or commercialization. Private, internal technical research, ingestion, and product work may proceed after their technical, source-policy, quality, privacy, and audit gates without treating production rights as already approved. This deferral is not evidence of permission, official support, or access, display, retention, redistribution, or commercial-reuse rights. Before any public release, public distribution of retailer-derived data, or commercialization, a defensible source-specific rights path for the intended use must be documented and independently audited.

## MVP release definition

The first complete product is a locally runnable, single-user or small private-pilot web application that can:

- ingest online listings from Esselunga, Carrefour, and Unes, with Pam included when its Phase 1 connector passes the same gate;
- show product name, brand, package, source retailer, current observed online price, unit price when available, promotion details when available, scope, source link, and observation time;
- preserve price history as append-only observations;
- normalize packaged products conservatively and use GTIN when available without requiring it;
- search and browse products;
- save/follow products;
- create and edit shopping lists;
- estimate list cost per retailer using fresh observations and show missing/stale values explicitly;
- run ingestion manually and on a local schedule;
- degrade honestly when a connector fails instead of showing stale data as current;
- remain private/non-commercial and use no paid services.

The MVP is not complete merely because four parsers return JSON once. It must include repeatable ingestion, a database, product/listing separation, a usable interface, tests, source provenance, failure visibility, and a documented local operating procedure.

The Phase 3.8 release is a **private MVP release**, not a public launch. It may pass while production-rights approval is deferred, but the application and retailer-derived data must remain within the private project. The separate public-release and commercialization gate below remains binding.

## Technical baseline

The default implementation is a modular monolith. A future prompt may change a choice only through an explicit, audited architecture decision.

### Application stack

- Python 3.12 or newer supported version, with dependencies and virtual environment managed by `uv`.
- Django on a currently supported release for ORM, migrations, authentication, administration, forms, server-rendered pages, and management commands.
- PostgreSQL as the application database. SQLite may be used only for isolated tests that do not claim PostgreSQL parity.
- Django templates plus minimal locally served JavaScript/CSS. No separate SPA or Node toolchain until user research requires one.
- `httpx` or an equivalently maintained HTTP client for approved connectors.
- `pytest`, `pytest-django`, Ruff, and a practical Python type checker selected and locked in the foundation step.
- Browser end-to-end tests only after the core user workflows exist. Browser automation is not a default retailer-acquisition mechanism.

### Runtime shape

- One web application process.
- Ingestion as idempotent Django management commands from the same codebase.
- Local OS scheduling initially; no Celery/Redis unless measured concurrency or retry isolation requires it.
- Local filesystem evidence storage under a gitignored directory, subject to source policy; PostgreSQL stores normalized records and evidence metadata.
- Console/file notification delivery in the zero-cost MVP. External email, SMS, or push providers require a later explicit decision.

### Explicitly unnecessary infrastructure

No microservices, Kafka, Kubernetes, service mesh, data warehouse, vector database, Elasticsearch, paid cloud service, hosted monitoring service, proxy network, CAPTCHA-solving service, or residential IP service is authorized for the MVP.

## Core domain boundaries

The following boundaries must exist in code even while deployed together:

- **source policy:** what a connector may request, at what rate, with which location/authentication context, and what may be retained;
- **ingestion:** schedules, bounded requests, retries, run state, evidence, parsing, and health;
- **catalog:** canonical products, identifiers, brands, categories, packages, label versions, and assets;
- **commerce:** retailers, source listings, sales channels, areas/locations, prices, offers, and availability observations;
- **matching:** exact identifier joins, normalized candidates, confidence, review, merge/split history;
- **users:** authentication, preferences required by current features, saved/followed products, lists, and notification settings;
- **web:** read/use cases and presentation; it must not call retailer websites during a user request.

Connectors produce source records. They do not write arbitrary catalog tables or contain UI logic. The web layer reads the local database and never depends synchronously on retailer availability.

## Non-negotiable data contracts

1. A price belongs to a retailer listing, channel/scope, currency, source, and observation time—not directly to the global product.
2. “Current” is derived from the newest valid observation under a freshness policy; it is not a mutable historical fact.
3. Online availability is not physical shelf stock.
4. Promotion price, reference price, conditions, and validity dates are separate nullable values.
5. GTIN is validated, nullable, and stored as an identifier; the internal product UUID remains primary.
6. Different package sizes and multipacks are different trade items.
7. An unresolved retailer listing remains usable and must not be force-matched.
8. Every normalized field retains source/provenance and observation or validity time where applicable.
9. Money uses fixed precision or integer minor units, never binary floating point.
10. Parser/schema failures fail closed and cannot silently turn missing values into zero, available, or not promoted.

## Step lifecycle

Every numbered step follows [WORKFLOW.md](WORKFLOW.md). An implementation step may begin only when its implementation prompt and paired audit prompt exist and `IMPLEMENTATION_STATUS.md` says `READY`. Implementation ends at `AUDIT_PENDING`; only an independent audit report with `PASS` grants the green flag.

The filenames use `PP-SS-CC`, where `PP` is phase, `SS` is step, and `CC` is cycle. The first cycle for Step 1.4 is therefore `01-04-01`; a first correction is `01-04-02-...-fix-01`.

## Phase 0 — Source feasibility closure

This phase closes the remaining technical uncertainty without building production connectors. Live checks are deliberately bounded, read-only, and free. They are public by default; Step 0.7 is the sole current operator-authorized exception for a manually established customer session and dedicated persistent browser profile. A successful audit validates the experiment, not the source's legal fitness for a private full-catalogue job or a public commercial product.

The operator's 2026-09-08 decision `A` authorized Step 0.6 after Step 0.1. Both steps are now closed: Step 0.1 is `COMPLETE` with source result `NOT_FEASIBLE`, and Step 0.6 is `COMPLETE` with source result `BLOCKED_BY_CONTEXT` and audit `PASS`.

The operator's 2026-09-09 decision `B` authorizes Step 0.7 as a new, bounded authenticated-browser discovery experiment. This is a narrow exception to the default public-only/customer-session policy: the operator owns the existing account, previously accepted the sales conditions, performs login/2FA and service/store selection manually, and permits one subsequent headless run using a dedicated persistent browser profile outside the repository. The exception does not authorize automated authentication or account management, cookie/token export or replay, access-control bypass, a full-catalogue download, scheduled ingestion, public use, or commercial use. Step 0.7 must be audited before Step 0.2 can proceed; only its frozen prompt defines the exact exception and budgets.

| Step | Objective | Principal outputs | Gate |
|---|---|---|---|
| **0.1 Esselunga online-data spike** | Determine whether useful online listing/price data can be retrieved reproducibly without accounts or bypassing controls, and classify its actual area scope | Bounded probe, offline fixtures/tests, field/scope evidence, feasibility verdict | Mandatory first step. The experiment must be sound; if no acceptable public online-price path exists, product planning stops for an operator decision because Esselunga is mandatory |
| **0.6 Esselunga displayable-detail follow-up** | Test the unrequested GET `/commerce/resources/displayable/detail/code/<code>` pattern against a handful of retained sitemap codes under a fresh, bounded, public GET-only experiment | New isolated probe, offline tests, new local evidence root, field/scope report, feasibility classification | `COMPLETE`; audit `PASS`, source result `BLOCKED_BY_CONTEXT`; the negative result required the operator decision now recorded for Step 0.7 |
| **0.7 Esselunga authenticated web-catalogue discovery** | Determine whether an operator-established customer session can be reused headlessly and whether normal web UI navigation exposes batch prices, pagination/catalogue totals, promotions, scope, and a defensible weekly full-catalogue request estimate | Isolated browser-mediated probe, offline fakes/tests, privacy-minimized evidence, session/batch/pagination/estimate report | Step 0.6 is `COMPLETE`; operator decision `B` is recorded; audit `PASS` plus source result `AUTHENTICATED_BATCH_CANDIDATE` is required to qualify the Esselunga technical gate. No full catalogue is authorized |
| **0.2 Carrefour online-data spike** | Validate GTIN-rich products, published online prices, promotion semantics, and optional area context | Bounded probe and report | Step 0.7 audit `PASS` with source result `AUTHENTICATED_BATCH_CANDIDATE`, or a later explicit operator routing decision; Carrefour's own public generic-online path and scope must still be established |
| **0.3 Unes online-data spike** | Validate CAP/store/service context, catalog pagination, price/unit price, promotion, and label fields | Bounded probe and report | Context can be reproduced without account automation or protected-flow bypass |
| **0.4 Pam online-data spike** | Validate postcode/service-scoped catalog and prices in one covered area | Bounded probe and report | Source is viable or explicitly deferred under the allowed three-retailer fallback |
| **0.5 Source synthesis and connector ADR** | Compare results, freeze source policies, choose exact private-project access patterns and field contracts | Decision record, source-policy files/specification, Phase 1 prompt pair | Esselunga + Carrefour + Unes accepted; Pam accepted or explicitly deferred by operator; no paid or prohibited dependency. Under the 2026-09-06 decision, production-rights approval is not required for private/internal progression but remains mandatory before public release or commercialization |

### Phase 0 validation gate

- Each live run has a hard request ceiling, sequential access, a declared User-Agent, cache/replay support, and stop-on-401/403/429/CAPTCHA behavior.
- Step 0.7 is the sole current browser exception: scripted UI actions remain sequential and paced, while unavoidable browser-managed passive subresource concurrency is counted, capped, and reported exactly under its frozen prompt.
- The evidence distinguishes public online, area/service, unknown, and protected contexts.
- At least name, retailer ID or stable URL, current price, currency, source, and observation time are available for the mandatory connector candidates, or the project is explicitly re-scoped.
- No source result is described as permission, official API support, physical shelf price, or real-time stock.
- Total monetary spend is EUR 0.
- For private/internal progression to Phase 1, production-rights approval is explicitly deferred under the user's 2026-09-06 decision. Evidence and retailer-derived data remain private and subject to every source/access/retention constraint.
- Before public release, public distribution of retailer-derived data, or commercialization, each published source requires a documented and independently audited access/display/retention/redistribution rights path for the intended use.

## Phase 1 — Data-ingestion prototype

### 1.1 Repository and quality foundation

Create the Python/Django project, `uv` configuration and lock, formatting/lint/type/test commands, environment configuration, secret-handling rules, gitignore entries, local PostgreSQL instructions, and a minimal CI-compatible offline test command. This step does not add a retailer connector.

Gate: a clean checkout can be configured without credentials, the application starts, migrations/tests/static checks pass, and no paid/cloud resource is provisioned.

### 1.2 Domain schema and migrations

Implement retailer, seller, sales channel, area/location, product, identifier, brand, category, package, source listing, commercial observation, promotion fields, source record, ingestion run, and evidence metadata. Add database constraints for currency/money, identifiers, idempotency, observation time, and uniqueness.

Gate: migration round trip and model tests prove product/listing/observation separation, append-only price history, nullable GTIN, multipack distinction, and fail-closed invalid data.

### 1.3 Connector contract and ingestion runtime

Implement the connector protocol, typed source records, policy-enforced HTTP client, cache/replay, request budget, rate limiting, retry rules, stop conditions, parser versions, idempotent run orchestration, evidence hashes, and health metrics. Build a fake connector for deterministic tests.

Gate: offline tests cover success, pagination, duplicate pages, timeouts, 401/403/429, CAPTCHA marker, schema drift, retry exhaustion, partial run, replay, and idempotent rerun without contacting the network.

### 1.4 Esselunga production connector

Convert the accepted Phase 0 access pattern into a connector. Ingest only the source-policy-approved online context and fields. A Step 0.7 result may establish technical feasibility for a private authenticated context but does not itself authorize full-catalogue execution or production use; those require the Step 0.5 source-policy decision and any intervening explicit operator gate. Preserve an explicit scope such as `online_generic`, `online_service_area`, `authenticated_online`, or `unknown_online`; never infer a physical store.

Gate: offline fixtures pass, one manually authorized live smoke run remains within source policy, records load idempotently, sampled prices match the source, and a challenge stops the run rather than invoking a workaround.

### 1.5 Carrefour production connector

Ingest public online products, GTIN when exposed, package, current/reference/unit prices, promotions, online orderability, label fields, and explicit generic/area context. Do not represent the online price as physical-store price.

Gate: sampled GTIN, prices, packages, and promotions reconcile; the connector handles no-address and area-context states distinctly.

### 1.6 Unes production connector

Ingest the approved service-area context with selected service/store identifiers where returned. Treat Algolia or other internal search resources as unsupported interfaces subject to policy and change monitoring.

Gate: reproducible context assignment, deterministic pagination, sampled accuracy, idempotency, and safe expiration of session/context.

### 1.7 Pam production connector

Ingest one covered postcode/service area, preserving the URL/session scope. If the source fails the Phase 0 gate, this step remains conditional and may be deferred only through an operator-recorded scope change.

Gate: same source accuracy and failure requirements as other connectors; coverage limitations are visible.

### 1.8 Multi-source stability run

Run the accepted connectors once daily for 14 days, extending toward 28 days only if source behavior remains acceptable. Measure run success, changed observations, field completeness, request efficiency, schema drift, price/promotion accuracy, freshness, and maintenance time.

Gate:

- mandatory three connectors meet at least 95% scheduled-run success;
- less than 5% parser/data-contract failures;
- manually sampled current-price accuracy is at least 98%;
- every price has retailer, online scope, source, and observation time;
- no unbounded retry, access-control bypass, paid call, credential exposure, or hidden source failure;
- Pam passes or is formally deferred under the trimmed-MVP decision.

## Phase 2 — Product normalization

### 2.1 Text, unit, quantity, and packaging normalization

Normalize Unicode, brand/name tokens, decimal separators, mass/volume/count units, multipacks, and unit-price bases without changing source text. Produce canonical parse results and explicit parse failures.

Gate: curated tests cover Italian formats, `6 × 125 g`, decimal commas, liters/milliliters, per-piece, variable weight, ambiguous counts, and contradictory pack text.

### 2.2 Identifier model and Open Food Facts adapter

Validate GTIN checksums/forms, query or bulk-read Open Food Facts within its published policy, cache results, preserve its separate provenance/license layer, and never make OFF availability/price authoritative.

Gate: valid/missing/conflicting GTIN cases and offline replay pass; attribution/source metadata is retained; no retailer value is silently overwritten.

### 2.3 Conservative cross-retailer matcher

Implement exact validated-GTIN joins, then candidate generation from brand/name/category/package and high-precision scoring. Hard-reject size, count, or unit contradictions. Store algorithm version, confidence, and reason.

Gate: high-confidence auto-matches achieve at least 98% precision and under 1% false merges on a reviewed dataset; ambiguous records remain separate.

### 2.4 Product family/equivalence and review workflow

Separate exact identity from substitutability, add product families/variants, and provide an admin review queue with merge, reject, and split audit history.

Gate: no review destroys source listings/history; all decisions are reversible/auditable; different packs are never exact matches solely because names are similar.

### 2.5 Normalization quality run

Normalize the multi-source stability dataset, measure GTIN availability, package parse rate, match precision/recall, unmatched usefulness, label completeness, and correction workload.

Gate: precision thresholds pass and the manual workload is acceptable for the private MVP. Low recall is acceptable; false merges are not.

## Phase 3 — Grocery browsing and tracking MVP

### 3.1 Catalog query layer and read API

Implement local database queries for search, categories, product detail, retailer listings, newest valid observations, price history, freshness, and source links. Add pagination and query limits.

Gate: deterministic API/query tests prove no request-time retailer calls, no location-scope mixing, stable pagination, and correct stale/missing behavior.

### 3.2 Accounts, privacy baseline, and area preferences

Implement local authentication, session security, minimal profile data, coarse preferred area/service contexts, export, and account deletion. Do not collect nutrition or precise household address unless a current feature requires it.

Gate: authorization tests prevent cross-user access; secrets and sensitive fields stay out of logs; deletion/export behavior passes.

### 3.3 Product browsing web interface

Build accessible responsive pages for retailer/area selection, search, categories, product cards, offer conditions, freshness, source attribution, and price history.

Gate: the UI never presents an unscoped price, online availability as shelf stock, or a stale value without warning; keyboard/mobile smoke tests pass.

### 3.4 Saved and followed products

Add idempotent save/follow actions, per-user lists, desired-price thresholds, and watch state. A follow does not imply a delivery channel yet.

Gate: authorization, duplicates, deletes, and stale/unavailable product states pass.

### 3.5 Shopping lists and cost estimates

Support list CRUD, quantities, optional preferred retailer, grouping by retailer, and current observed-cost estimates. Show missing products, unmatched packages, stale observations, and scope differences rather than inventing a complete total.

Gate: money/quantity calculations pass curated cases; different package sizes and areas cannot be silently compared as identical.

### 3.6 Local alerts

Implement deterministic alert evaluation for new promotions, price thresholds, meaningful price change, and return-to-online-availability. Deliver to an in-app or local console/file inbox; deduplicate by event and observation.

Gate: no alert storm on rerun/schema error; source outage cannot produce false discount or restock alerts; no paid notification provider.

### 3.7 Administration and operations

Provide connector/run status, freshness, failures, field completeness, match review, user-reported data errors, manual run controls, and documented backup/restore.

Gate: an operator can identify which source is stale, disable a connector, review evidence, rerun safely, and restore a local backup.

### 3.8 Private MVP release audit

Run the complete offline suite, approved live smoke tests, database migration/restore, accessibility/security checks, and user journeys. Document installation, configuration, operation, limitations, and data-source caveats.

Release gate:

- Esselunga, Carrefour, and Unes are operational under their accepted online scopes;
- Pam is operational or explicitly removed under the user's allowed trim decision;
- browsing, saving/following, price history, lists, estimates, local alerts, admin, and recovery work end to end;
- critical correctness/security findings are closed;
- direct spend remains EUR 0;
- the application is labeled private/non-commercial and does not claim official retailer affiliation.

Passing this private-MVP gate does not satisfy or waive the public/commercial production-rights gate.

### Public release and commercialization gate

This gate is separate from the private implementation sequence and applies whenever the project would leave private/internal use. Do not publicly release the application with retailer-derived data, publicly distribute that data, monetize the service, sell access, or otherwise commercialize it until all of the following are true:

- every included retailer/source has a documented production path covering the intended access, display, retention/history, attribution/assets, redistribution, and commercial use;
- the applicable source terms, technical controls, privacy obligations, and geographic/channel scope have been reviewed for that use;
- an independent audit confirms the rights evidence and public-facing claims; and
- the release still satisfies all technical, source-quality, security, privacy, and EUR 0-or-explicitly-authorized-cost gates.

Technical reachability, a robots `Allow`, private/non-commercial operation, or a successful connector audit does not satisfy this gate. Failure to pass it blocks public release and commercialization but does not retroactively invalidate correctly governed private research or private product work.

## Phase 4 — Nutrition profile

This phase starts only after the grocery MVP release audit passes.

| Step | Deliverable | Gate |
|---|---|---|
| 4.1 Privacy and nutrition safety specification | Field-by-field purpose/lawful-basis/retention design, non-medical boundaries, professional-review questions | Privacy/safety audit approves collecting the proposed data |
| 4.2 Nutrition label model and reconciliation | Versioned per-100 g/ml/serving facts, unit conversions, source precedence, uncertainty | Curated calculations reconcile and generic data never overrides exact labels silently |
| 4.3 User targets and preferences | Minimal profile, calorie/macro targets with assumptions/overrides, diets/exclusions | Authorization, export/delete, unsafe-input and disclaimer tests pass |
| 4.4 List nutrition summaries | Aggregate purchased quantities with missing-data indicators | Results reconcile and are explicitly estimates, not medical advice |

## Phase 5 — Meal planning

| Step | Deliverable | Gate |
|---|---|---|
| 5.1 Meal/ingredient structured model | Meals, portions, ingredient quantities, pantry, preparation time, constraints | Unit/yield and hard-exclusion tests pass |
| 5.2 Deterministic planning engine | Rules/optimization before generative text; calories/macros/budget/time/preferences | Curated cases satisfy hard constraints or return an explicit infeasible result |
| 5.3 Grocery and package optimizer | Map ingredients to listings, package rounding, leftovers, missing-price uncertainty | Cost totals reconcile; substitutions never masquerade as exact identity |
| 5.4 Editable weekly planner UI | Generate, explain, edit, regenerate, and update the shopping list | Pilot users can correct plans and understand every uncertainty |
| 5.5 Safety and usefulness audit | Allergy/exclusion adversarial tests and time-saving pilot | No critical safety finding; demonstrated value over manual planning |

## Phase 6 — Recipes

| Step | Deliverable | Gate |
|---|---|---|
| 6.1 Recipe content/licensing decision | Choose authored, open/licensed, template, or generated content; record image/text rights | Reuse and attribution model approved |
| 6.2 Structured recipe engine | Ingredients, steps, time, equipment, portions, allergens, nutrition, raw/cooked basis | Curated recipes reproduce and nutrition reconciles |
| 6.3 Substitution engine | Function-, allergy-, diet-, availability-, package-, and price-aware alternatives | Unsafe/incompatible substitutions fail closed |
| 6.4 Recipe/plan/list integration | Round-trip edits between recipe, meal plan, pantry, and shopping list | No quantity duplication or lost constraint |

## Phase 7 — Wave 2 and optional training work

Wave 2 begins with a separate prioritization audit, not automatically after recipes.

- **7.1 Lidl public offers connector:** offers/flyers only unless a supported broader source exists; preserve selected-store/national/member scope.
- **7.2 Other retailer discovery:** Eurospin, MD, Penny, Crai, Bennet, Iper/La grande i, Selex/Famila/A&O, then fragmented Coop/Conad/Despar only with a defensible access pattern.
- **7.3 External notifications or deployment:** consider only if a free/local solution no longer satisfies actual usage; any monetary spend requires explicit user approval.
- **7.4 Training discovery:** user research, privacy/safety scope, and current Garmin/Strava developer-access review.
- **7.5 Training implementation:** separate domain and permissions only after discovery passes.
- **7.6 Automated purchasing:** experimental and gated on retailer-supported checkout/cart APIs; never consumer-account browser automation.

## Dependency sequence

```text
0.1 Esselunga spike
  -> 0.6 Esselunga displayable-detail follow-up
  -> 0.7 Esselunga authenticated web-catalogue discovery
  -> 0.2 Carrefour -> 0.3 Unes -> 0.4 Pam -> 0.5 connector decision
  -> 1.1 foundation -> 1.2 schema -> 1.3 ingestion runtime
  -> 1.4 Esselunga -> 1.5 Carrefour -> 1.6 Unes -> 1.7 Pam
  -> 1.8 stability gate
  -> 2.1 normalization -> 2.2 Open Food Facts -> 2.3 matching
  -> 2.4 review -> 2.5 quality gate
  -> 3.1 query layer -> 3.2 accounts -> 3.3 browse
  -> 3.4 follows -> 3.5 lists -> 3.6 alerts -> 3.7 operations
  -> 3.8 private MVP release audit
  -> Phases 4–6 only after demonstrated grocery value
  -> Phase 7 items by separate decision
```

Steps are sequential by default. Parallel work requires explicit prompt boundaries and cannot share a mutable schema or source connector without a declared integration owner.

The production-rights gate is deliberately orthogonal to this private implementation sequence: it does not block private/internal phases after their own audited gates, but it blocks any public release, public retailer-data distribution, or commercialization until independently satisfied.

## Test strategy

### Offline tests required for every connector

- parser fixtures for ordinary, promotional, missing, unavailable, changed-schema, malformed, and pagination cases;
- no network access in the default test suite;
- deterministic timestamps through an injected clock;
- explicit money/unit parsing and locale cases;
- idempotent replay and duplicate observation behavior;
- 401/403/429/CAPTCHA and request-budget termination;
- fixture provenance and minimal retention; no credentials or customer data.

### Approved live checks

Live checks must be separately marked/gated, off by default, sequential, budget limited, and manually invoked. They stop on access controls and report exact request count, time, endpoints/categories, cache behavior, warnings, and cost. A live check cannot be required for ordinary development or CI. Step 0.7 alone permits counted browser-managed passive subresource concurrency while keeping every scripted UI action sequential; its stricter frozen limits control.

### Application tests

- model constraints and migrations against PostgreSQL before release;
- permissions and cross-user isolation;
- search/pagination/location-scope correctness;
- price freshness and history derivation;
- shopping-list money/package arithmetic;
- alert idempotency and false-event prevention;
- key responsive/accessible user journeys;
- backup/restore and connector-disable behavior.

## Zero-cost policy

“Zero cost” means no paid API, subscription, proxy, CAPTCHA solver, cloud resource, notification service, domain, app-store account, or trial requiring billing details. Open-source dependencies and locally owned compute are allowed. A free tier with a payment method, automatic conversion, or material lock-in is not automatically authorized.

Each implementation summary and audit report must state:

- direct monetary cost for the cycle;
- whether any account was created or terms accepted;
- every external request or mutation;
- credentials/secrets used, without recording their values;
- whether a future cost or quota risk was introduced.

## Security, privacy, and source-policy baseline

- No credentials in source, fixtures, logs, prompts, reports, or screenshots.
- No precise personal address in shared product/price observations.
- No automated retailer account creation, login, credential/2FA entry, terms acceptance, or account management. Step 0.7 alone may reuse an operator-established session through its dedicated external browser profile under its frozen privacy, request, and no-bypass limits.
- No bypass of CAPTCHA, WAF, robots restrictions, authentication, rate limits, or dynamic protection tokens.
- No rotating proxies or identity/IP evasion.
- Raw external payloads stay local and gitignored unless an audited source policy permits committing a minimal fixture.
- Fixtures should be synthetic or minimized/redacted where practical.
- Every source can be disabled independently.
- The application must show observation time, scope, staleness, and source attribution.
- The private project status reduces commercial exposure but does not erase Terms of Service, database, copyright, trademark, privacy, or access-control obligations.

## Estimate and decision points

For one developer working part time, the grocery-only private MVP is more realistically a multi-month project than a short scraper exercise:

| Milestone | Indicative focused effort | Primary uncertainty |
|---|---:|---|
| Phase 0 source closure | 2–4 weeks | Esselunga access and online scope |
| Phase 1 ingestion prototype | 6–10 weeks | Connector stability and context |
| Phase 2 normalization | 4–7 weeks | GTIN coverage and match precision |
| Phase 3 usable private MVP | 8–12 weeks | Product UX, data freshness, operational reliability |

These are planning ranges, not deadlines. After Steps 0.1, 0.5, 1.8, 2.5, and 3.8, update estimates from measured work. Do not hide connector maintenance inside feature estimates.

## Immediate next action

Follow [IMPLEMENTATION_STATUS.md](IMPLEMENTATION_STATUS.md) for the one currently authorized action. Steps 0.1 and 0.6 are closed. The operator has authorized Step 0.7 under its [implementation prompt](docs/prompt/00-07-01-esselunga-authenticated-web-catalogue-discovery.md) and [paired audit prompt](docs/audit/00-07-01-esselunga-authenticated-web-catalogue-discovery-audit.md); implementation may begin only when the status snapshot says `READY`. No full-catalogue run, scheduled ingestion, Step 0.2 implementation, application scaffold, database, other retailer connector, product matching, UI, or successor prompt is authorized beyond the active frozen prompt.
